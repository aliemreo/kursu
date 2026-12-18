import { beforeEach, describe, expect, it } from 'vitest';
import { ApiError } from '../lib/errors';
import { tokenStorage } from '../lib/tokenStorage';
import { newUuid } from '../lib/uuid';
import { mockApi, mockResetLink, mockVerificationLink } from './mockApi';
import { DEMO_USER } from './mockData';

async function loginDemo() {
  const result = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
  tokenStorage.set(result.access_token);
  return result;
}

/** A new verified player with no games, logged in. */
async function loginNewPlayer() {
  const id = newUuid().slice(0, 8);
  const account = { email: `oyuncu-${id}@kursu.test`, password: newUuid() };
  await mockApi.register({ ...account, username: `oyuncu_${id}` });
  const link = mockVerificationLink(account.email);
  await mockApi.verifyEmail(new URLSearchParams(link?.split('?')[1]).get('token') ?? '');
  const result = await mockApi.login(account);
  tokenStorage.set(result.access_token);
}

const turn = (text: string) => ({ text, client_turn_id: newUuid() });

describe('mockApi (contract v0.3 game flow)', () => {
  beforeEach(() => tokenStorage.clear());

  it('plays a full one-session game as the "for" side', async () => {
    await loginDemo();
    const game = await mockApi.createGame({ session_count: 1 });
    expect(game.sessions[0].status).toBe('choosing_side');

    const session = await mockApi.chooseSide(game.id, 1, 'for');
    expect(session.status).toBe('awaiting_player');

    let last = session;
    for (let round = 0; round < session.max_rounds; round += 1) {
      const result = await mockApi.submitTurn(game.id, 1, turn(`Argüman ${round} `.repeat(20)));
      last = result.session;
      // "for" speaks first, so the opponent answers every turn, closing words included.
      expect(result.opponent_turn).not.toBeNull();
    }
    expect(last.status).toBe('awaiting_evaluation');

    const evaluation = await mockApi.evaluateSession(game.id, 1);
    expect(evaluation.game.status).toBe('finished');
    expect(evaluation.verdict.metric_changes).toHaveLength(game.metrics.length);
    // Contract 0.3.0 (ADR 0005): no draws, so every verdict names a winner and adopts a side.
    expect(['player', 'opponent']).toContain(evaluation.verdict.qualitative.winner);
    expect(['for', 'against']).toContain(evaluation.verdict.adopted_side);

    // Evaluating again returns the same verdict without applying it twice.
    const again = await mockApi.evaluateSession(game.id, 1);
    expect(again.verdict).toEqual(evaluation.verdict);

    const results = await mockApi.getResults(game.id);
    expect(results.final_score).toBe(evaluation.game.final_score);
  });

  it('lets the opponent open when the player chooses "against"', async () => {
    await loginDemo();
    const game = await mockApi.createGame({ session_count: 1 });
    const session = await mockApi.chooseSide(game.id, 1, 'against');
    expect(session.status).toBe('awaiting_opponent');

    await expect(mockApi.submitTurn(game.id, 1, turn('Erken söz'))).rejects.toMatchObject({
      code: 'NOT_YOUR_TURN',
    });
    const { session: after } = await mockApi.requestOpponentTurn(game.id, 1);
    expect(after.status).toBe('awaiting_player');

    // The player speaks last; that turn closes the session without an opponent reply.
    for (let round = 0; round < after.max_rounds; round += 1) {
      const result = await mockApi.submitTurn(game.id, 1, turn(`Yanıt ${round}`));
      expect(result.opponent_turn === null).toBe(round === after.max_rounds - 1);
    }
  });

  it('does not store a resent turn twice', async () => {
    await loginDemo();
    const game = await mockApi.createGame({ session_count: 1 });
    await mockApi.chooseSide(game.id, 1, 'for');

    const payload = turn('Aynı argüman');
    const first = await mockApi.submitTurn(game.id, 1, payload);
    const second = await mockApi.submitTurn(game.id, 1, payload);
    expect(second.player_turn.id).toBe(first.player_turn.id);
    expect(second.session.turns).toHaveLength(first.session.turns.length);
  });

  it('defers the opponent reply and streams it word by word (contract 0.4.0)', async () => {
    await loginDemo();
    const game = await mockApi.createGame({ session_count: 1 });
    await mockApi.chooseSide(game.id, 1, 'for');

    const sent = await mockApi.submitTurn(game.id, 1, {
      ...turn('Ücretsiz ulaşım devamı artırır.'),
      opponent_reply: 'deferred',
    });
    expect(sent.opponent_turn).toBeNull();
    expect(sent.session.status).toBe('awaiting_opponent');

    const seen: string[] = [];
    const result = await mockApi.streamOpponentTurn(game.id, 1, (text) => seen.push(text));

    expect(seen.length).toBeGreaterThan(1);
    expect(seen.every((text, i) => i === 0 || text.startsWith(seen[i - 1]))).toBe(true);
    expect(seen[seen.length - 1]).toBe(result.opponent_turn.text);
    expect(result.session.status).toBe('awaiting_player');
  });

  it('rejects a session count outside /game-config', async () => {
    await loginDemo();
    const config = await mockApi.getGameConfig();
    await expect(
      mockApi.createGame({ session_count: config.max_sessions + 1 }),
    ).rejects.toMatchObject({ code: 'INVALID_SESSION_COUNT' });
  });

  it('starts a game with the chosen topics in their order (contract 0.8.0)', async () => {
    await loginDemo();
    const topics = await mockApi.listTopics();
    const chosen = [topics[2].id, topics[0].id];

    const game = await mockApi.createGame({ session_count: 2, topic_ids: chosen });

    expect(game.sessions.map((s) => s.topic.id)).toEqual(chosen);
  });

  it('rejects a topic list that does not give one different topic per session', async () => {
    await loginDemo();
    const [a, b] = (await mockApi.listTopics()).map((t) => t.id);

    for (const topic_ids of [['yok', a], [a, a], [a], [a, b, 'x']]) {
      await expect(mockApi.createGame({ session_count: 2, topic_ids })).rejects.toMatchObject({
        code: 'INVALID_TOPICS',
      });
    }
  });

  it('brings a topic again only after every topic has been played', async () => {
    await loginNewPlayer();
    const topics = await mockApi.listTopics();

    const seen = new Set<string>();
    for (let i = 0; i < topics.length; i += 1) {
      const game = await mockApi.createGame({ session_count: 1 });
      await mockApi.chooseSide(game.id, 1, 'for');
      seen.add(game.sessions[0].topic.id);
    }

    expect(seen.size).toBe(topics.length);
  });

  it('invalidates every token on logout', async () => {
    const { access_token } = await loginDemo();
    const other = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
    await mockApi.logout();

    for (const token of [access_token, other.access_token]) {
      tokenStorage.set(token);
      await expect(mockApi.me()).rejects.toBeInstanceOf(ApiError);
    }
  });
});

describe('mockApi email verification (contract 0.7.0)', () => {
  beforeEach(() => tokenStorage.clear());

  it('lets a new account log in only after its verification link', async () => {
    const id = newUuid().slice(0, 8);
    const account = { email: `yeni-${id}@kursu.test`, password: newUuid() };
    const user = await mockApi.register({ ...account, username: `yeni_${id}` });
    expect(user).not.toHaveProperty('access_token');
    await expect(mockApi.login(account)).rejects.toMatchObject({
      status: 403,
      code: 'EMAIL_NOT_VERIFIED',
    });

    const link = mockVerificationLink(account.email);
    const token = new URLSearchParams(link?.split('?')[1]).get('token') ?? '';
    await mockApi.verifyEmail(token);
    await mockApi.verifyEmail(token); // verifying again succeeds, as in the backend

    const result = await mockApi.login(account);
    expect(result.user.email).toBe(account.email);
  });

  it('rejects an unknown verification token', async () => {
    await expect(mockApi.verifyEmail('mock-verify-yok')).rejects.toMatchObject({
      status: 400,
      code: 'INVALID_VERIFICATION_TOKEN',
    });
  });

  it('answers a resend request the same way for unknown and verified accounts', async () => {
    await expect(mockApi.resendVerification('kimse@kursu.test')).resolves.toBeUndefined();
    await expect(mockApi.resendVerification(DEMO_USER.email)).resolves.toBeUndefined();
    expect(mockVerificationLink(DEMO_USER.email)).toBeUndefined();
  });
});

describe('mockApi password reset (contract 0.9.0)', () => {
  beforeEach(() => tokenStorage.clear());

  async function newAccount() {
    const id = newUuid().slice(0, 8);
    const account = { email: `sifre-${id}@kursu.test`, password: newUuid() };
    await mockApi.register({ ...account, username: `sifre_${id}` });
    return account;
  }

  const tokenOf = (link: string | undefined) =>
    new URLSearchParams(link?.split('?')[1]).get('token') ?? '';

  it('sets a new password once with the link, and verifies the account', async () => {
    const account = await newAccount();
    await mockApi.forgotPassword(account.email.toUpperCase());
    const token = tokenOf(mockResetLink(account.email));
    const password = newUuid();

    await mockApi.resetPassword({ token, password });

    await expect(mockApi.login(account)).rejects.toMatchObject({ status: 401 });
    expect((await mockApi.login({ email: account.email, password })).user.email).toBe(
      account.email,
    );
    await expect(mockApi.resetPassword({ token, password: newUuid() })).rejects.toMatchObject({
      code: 'INVALID_RESET_TOKEN',
    });
  });

  it('answers the same for unknown accounts and sends at most one link a minute', async () => {
    const account = await newAccount();

    await expect(mockApi.forgotPassword('kimse@kursu.test')).resolves.toBeUndefined();
    expect(mockResetLink('kimse@kursu.test')).toBeUndefined();
    await mockApi.forgotPassword(account.email);
    const first = mockResetLink(account.email);
    await mockApi.forgotPassword(account.email);
    expect(mockResetLink(account.email)).toBe(first);
  });

  it('rejects an unknown token', async () => {
    await expect(
      mockApi.resetPassword({ token: 'mock-reset-yok', password: newUuid() }),
    ).rejects.toMatchObject({ status: 400, code: 'INVALID_RESET_TOKEN' });
  });
});

describe('mockApi password change (contract 0.10.0)', () => {
  beforeEach(() => tokenStorage.clear());

  /** A new verified player, logged in on two devices; returns its password and both tokens. */
  async function newAccount() {
    const id = newUuid().slice(0, 8);
    const account = { email: `degis-${id}@kursu.test`, password: newUuid() };
    await mockApi.register({ ...account, username: `degis_${id}` });
    const link = mockVerificationLink(account.email);
    await mockApi.verifyEmail(new URLSearchParams(link?.split('?')[1]).get('token') ?? '');
    const other = (await mockApi.login(account)).access_token;
    const mine = (await mockApi.login(account)).access_token;
    tokenStorage.set(mine);
    return { ...account, mine, other };
  }

  it('changes the password, keeps this device logged in and logs out the others', async () => {
    const account = await newAccount();
    const password = newUuid();

    const result = await mockApi.changePassword({
      current_password: account.password,
      new_password: password,
    });

    expect(result.user.email).toBe(account.email);
    tokenStorage.set(result.access_token);
    expect((await mockApi.me()).email).toBe(account.email);
    for (const token of [account.mine, account.other]) {
      tokenStorage.set(token);
      await expect(mockApi.me()).rejects.toMatchObject({ status: 401 });
    }
    await expect(mockApi.login(account)).rejects.toMatchObject({ status: 401 });
    await expect(mockApi.login({ email: account.email, password })).resolves.toBeTruthy();
  });

  it('answers a wrong current password with 400, not 401', async () => {
    const account = await newAccount();

    await expect(
      mockApi.changePassword({ current_password: newUuid(), new_password: newUuid() }),
    ).rejects.toMatchObject({ status: 400, code: 'WRONG_PASSWORD' });
    expect((await mockApi.me()).email).toBe(account.email);
  });
});

describe('mockApi account management (contract 0.10.0)', () => {
  beforeEach(() => tokenStorage.clear());

  it('changes the username and refuses a taken one', async () => {
    await loginNewPlayer();
    const id = newUuid().slice(0, 8);

    const user = await mockApi.changeUsername(`Yeni_${id}`);

    expect(user.username).toBe(`yeni_${id}`);
    expect((await mockApi.me()).username).toBe(`yeni_${id}`);
    await expect(mockApi.changeUsername(DEMO_USER.username)).rejects.toMatchObject({
      status: 409,
      code: 'USERNAME_TAKEN',
    });
  });

  it('deletes the account with its games, and only with the password', async () => {
    const id = newUuid().slice(0, 8);
    const account = { email: `sil-${id}@kursu.test`, password: newUuid() };
    await mockApi.register({ ...account, username: `sil_${id}` });
    const link = mockVerificationLink(account.email);
    await mockApi.verifyEmail(new URLSearchParams(link?.split('?')[1]).get('token') ?? '');
    tokenStorage.set((await mockApi.login(account)).access_token);
    await mockApi.createGame({ session_count: 1 });

    await expect(mockApi.deleteAccount(newUuid())).rejects.toMatchObject({
      status: 400,
      code: 'WRONG_PASSWORD',
    });
    await mockApi.deleteAccount(account.password);

    await expect(mockApi.me()).rejects.toMatchObject({ status: 401 });
    await expect(mockApi.login(account)).rejects.toMatchObject({ status: 401 });
  });
});

describe('mockApi game names and deletion (contract 0.10.0)', () => {
  beforeEach(() => tokenStorage.clear());

  it('names a game and removes the name with an empty one', async () => {
    await loginNewPlayer();
    const game = await mockApi.createGame({ session_count: 1 });
    expect(game.name).toBeNull();

    expect((await mockApi.renameGame(game.id, '  Vergi turu ')).name).toBe('Vergi turu');
    expect((await mockApi.listGames())[0].name).toBe('Vergi turu');
    expect((await mockApi.renameGame(game.id, '')).name).toBeNull();
    await expect(mockApi.renameGame(game.id, 'a'.repeat(61))).rejects.toMatchObject({ status: 422 });
  });

  it('deletes an unfinished game', async () => {
    await loginNewPlayer();
    const game = await mockApi.createGame({ session_count: 1 });

    await mockApi.deleteGame(game.id);

    expect(await mockApi.listGames()).toEqual([]);
    await expect(mockApi.getGame(game.id)).rejects.toMatchObject({ code: 'GAME_NOT_FOUND' });
  });
});
