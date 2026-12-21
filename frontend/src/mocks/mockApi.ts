import type {
  AnswerSentence,
  AuthResult,
  ParliamentSide,
  ResearchHit,
  ResearchSearchParams,
  CategoryChoice,
  Game,
  GameSummary,
  LeaderboardEntry,
  Metric,
  MetricChange,
  Session,
  Side,
  Speaker,
  Topic,
  Turn,
  User,
  Verdict,
  VictoryStrength,
  Winner,
} from '../types/api';
import type { KursuApi } from '../services/contracts';
import { ApiError, ERROR_MESSAGES, messageFor } from '../lib/errors';
import { tokenStorage } from '../lib/tokenStorage';
import { newUuid } from '../lib/uuid';
import { GAME_NAME_MAX_LENGTH, isValidNewPassword } from '../lib/validation';
import { DEBATE_PERFORMANCE, finalScore, isCountryMetric } from '../lib/score';
import {
  DEMO_USER,
  MAX_DELTA,
  MOCK_GAME_CONFIG,
  MOCK_METRICS,
  MOCK_TOPICS,
  OPPONENT_ARGUMENTS,
} from './mockData';
import { MOCK_RESEARCH_OVERVIEW } from './researchOverview';
import { mockAdminStats } from './mockAdmin';
import { PARLIAMENT_SIDE_LABELS, queryStems, speakerName, speechIdOf } from '../lib/research';

/*
 * MOCK API: Gerçek backend yokken arayüzün çalışmasını sağlar. contracts/openapi.yaml (v0.3)
 * içindeki oyun akışını taklit eder: taraf seçimi, sırayla konuşma, hakem değerlendirmesi.
 * - Veriler yalnızca bu tarayıcıda, localStorage içinde tutulur.
 * - Hakem kararları ve rakip argümanları sahte, deterministik kurallarla üretilir.
 * - Parola saklama da mock amaçlıdır; gerçek sistemde şifreler hashlenir.
 */

const LATENCY_MS = 300;
/** Mock rakip akışında iki kelime arası bekleme; testlerde beklenmez. */
const STREAM_PIECE_MS = import.meta.env.MODE === 'test' ? 0 : 40;
/** Gerçek arama 1-5 sn sürer; mock da iskeletin görünmesine yetecek kadar bekler. */
const RESEARCH_MS = import.meta.env.MODE === 'test' ? 0 : 900;
const STORAGE_KEY = 'kursu.mockState.v2';
const BASE_DELTA = [4, 3, 2];
/** Backend'deki PERFORMANCE_CHANGE'in aynısı: kayıp, galibiyetin kazandırdığından fazlasını götürür. */
const PERFORMANCE_CHANGE: Record<Winner, Record<VictoryStrength, number>> = {
  player: { narrow: 4, clear: 7, decisive: 10 },
  opponent: { narrow: -5, clear: -10, decisive: -15 },
};
const VICTORY_FACTOR: Record<VictoryStrength, number> = {
  narrow: 0.5,
  clear: 1,
  decisive: 1.5,
};

interface StoredUser {
  /** is_admin saklanmaz, döndürülürken hesaplanır (publicUser). */
  user: Omit<User, 'is_admin'>;
  password: string;
  tokenVersion: number;
  /** false: e-posta henüz doğrulanmadı. Eski kayıtlarda alan yoktur; onlar doğrulanmış sayılır. */
  verified?: boolean;
  /** Son doğrulama e-postasının zamanı (ms); backend gibi en fazla dakikada bir gönderilir. */
  verificationSentAt?: number;
  /** Son şifre yenileme e-postasının zamanı (ms); o da en fazla dakikada bir gönderilir. */
  resetSentAt?: number;
}

interface ClientTurn {
  sessionNo: number;
  playerTurnId: string;
  opponentTurnId: string | null;
}

interface StoredGame {
  ownerId: string;
  game: Game;
  verdicts: Record<number, Verdict>;
  clientTurns: Record<string, ClientTurn>;
}

interface MockState {
  users: StoredUser[];
  tokens: Record<string, { userId: string; version: number }>;
  games: Record<string, StoredGame>;
  /** Doğrulama bağlantılarındaki token'lar ve hesapları. */
  verificationTokens?: Record<string, string>;
  /** Şifre yenileme bağlantılarındaki token'lar; hesap ve gönderildiği andaki tokenVersion. */
  resetTokens?: Record<string, { userId: string; version: number }>;
}

function loadState(): MockState {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (raw) {
      return JSON.parse(raw) as MockState;
    }
  } catch {
    /* Bozuk veri varsa sıfırdan başlanır. */
  }
  return { users: [], tokens: {}, games: {} };
}

function persist(): void {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch {
    /* Depolama dolu veya kapalıysa mock veriler yalnızca bellekte kalır. */
  }
}

const state: MockState = loadState();
state.verificationTokens ??= {};
state.resetTokens ??= {};
if (state.users.length === 0) {
  state.users.push({
    user: {
      id: newUuid(),
      email: DEMO_USER.email,
      username: DEMO_USER.username,
      created_at: new Date().toISOString(),
    },
    password: DEMO_USER.password,
    tokenVersion: 0,
  });
  persist();
}

const wait = () => new Promise<void>((resolve) => setTimeout(resolve, LATENCY_MS));
/** Mock modda demo hesabı yöneticidir; böylece yönetim paneli backend'siz de açılır. */
const isMockAdmin = (email: string) => email === DEMO_USER.email;
const publicUser = (user: Omit<User, 'is_admin'>): User => ({
  ...structuredClone(user),
  is_admin: isMockAdmin(user.email),
});
const nowIso = () => new Date().toISOString();
const clone = <T,>(value: T): T => structuredClone(value);
const clamp = (value: number, min: number, max: number) => Math.min(max, Math.max(min, value));
const round1 = (value: number) => Math.round(value * 10) / 10;
const opposite = (side: Side): Side => (side === 'for' ? 'against' : 'for');

function fail(status: number, code: keyof typeof ERROR_MESSAGES): never {
  throw new ApiError(status, code, ERROR_MESSAGES[code]);
}

function invalid(message: string): never {
  throw new ApiError(422, 'VALIDATION_ERROR', message);
}

function currentUser(): StoredUser {
  const token = tokenStorage.get();
  const entry = token ? state.tokens[token] : undefined;
  const stored = entry ? state.users.find((u) => u.user.id === entry.userId) : undefined;
  if (!entry || !stored || stored.tokenVersion !== entry.version) {
    fail(401, 'NOT_AUTHENTICATED');
  }
  return stored;
}

/** Oyun yalnızca sahibi tarafından görülebilir. Başkasının oyunu "bulunamadı" döner. */
function ownedGame(gameId: string): StoredGame {
  const { user } = currentUser();
  const entry = state.games[gameId];
  if (!entry || entry.ownerId !== user.id) {
    fail(404, 'GAME_NOT_FOUND');
  }
  return entry;
}

function sessionOf(entry: StoredGame, sessionNo: number): Session {
  const session = entry.game.sessions[sessionNo - 1];
  if (!session) fail(404, 'SESSION_NOT_FOUND');
  return session;
}

/**
 * Mock modda e-posta gönderilmez: doğrulama bağlantıları burada tutulur ve ekranda gösterilir
 * (gerçek backend'de MAIL_BACKEND=console bunları loga yazar).
 */
const verificationLinks: { email: string; link: string }[] = [];

/** Mock modda bir adrese gönderilen son doğrulama bağlantısı (uygulama içi yol). */
export function mockVerificationLink(email: string): string | undefined {
  const address = email.trim().toLowerCase();
  return verificationLinks.filter((entry) => entry.email === address).at(-1)?.link;
}

const RESEND_INTERVAL_MS = 60_000;

function sendVerification(stored: StoredUser): void {
  stored.verificationSentAt = Date.now();
  const token = `mock-verify-${newUuid()}`;
  state.verificationTokens![token] = stored.user.id;
  persist();
  verificationLinks.push({
    email: stored.user.email,
    link: `/verify-email?token=${encodeURIComponent(token)}`,
  });
}

const resetLinks: { email: string; link: string }[] = [];

/** Mock modda bir adrese gönderilen son şifre yenileme bağlantısı (uygulama içi yol). */
export function mockResetLink(email: string): string | undefined {
  const address = email.trim().toLowerCase();
  return resetLinks.filter((entry) => entry.email === address).at(-1)?.link;
}

function authResult(stored: StoredUser): AuthResult {
  const token = `mock-token-${newUuid()}`;
  state.tokens[token] = { userId: stored.user.id, version: stored.tokenVersion };
  persist();
  return { access_token: token, token_type: 'bearer', user: publicUser(stored.user) };
}

/** `for` tarafı her zaman önce konuşur; her taraf max_rounds kez konuşur. */
function advance(session: Session): void {
  const total = session.max_rounds * 2;
  session.rounds_played = session.turns.filter((t) => t.speaker === 'player').length;
  if (session.turns.length >= total) {
    session.status = 'awaiting_evaluation';
    session.next_speaker = null;
    return;
  }
  const sideToSpeak: Side = session.turns.length % 2 === 0 ? 'for' : 'against';
  const speaker: Speaker = sideToSpeak === session.player_side ? 'player' : 'opponent';
  session.next_speaker = speaker;
  session.status = speaker === 'player' ? 'awaiting_player' : 'awaiting_opponent';
}

function makeTurn(speaker: Speaker, text: string): Turn {
  return { id: newUuid(), speaker, text, created_at: nowIso(), citations: [] };
}

function addOpponentTurn(session: Session): Turn {
  const ordinal = session.turns.filter((t) => t.speaker === 'opponent').length;
  const side = opposite(session.player_side as Side);
  const argument = OPPONENT_ARGUMENTS[ordinal % OPPONENT_ARGUMENTS.length];
  const turn = makeTurn('opponent', `${argument} Savunduğumuz tez: ${session.topic.positions[side]}`);
  session.turns.push(turn);
  advance(session);
  return turn;
}

/**
 * Mock hakem: karakter uzunluğuna dayalı deterministik bir değerlendirme üretir.
 * Backend'deki gibi beraberlik yoktur (ADR 0005): eşitlikte rakip dar farkla kazanır.
 */
function judge(session: Session, metrics: Metric[]): Verdict {
  const charsBy = (speaker: Speaker) =>
    session.turns
      .filter((t) => t.speaker === speaker)
      .reduce((total, t) => total + t.text.length, 0);

  const playerChars = charsBy('player');
  const opponentChars = charsBy('opponent');
  const margin = Math.abs(playerChars - opponentChars) / Math.max(playerChars + opponentChars, 1);

  const winner: Winner = playerChars > opponentChars ? 'player' : 'opponent';
  const victoryStrength: VictoryStrength =
    margin < 0.1 ? 'narrow' : margin < 0.25 ? 'clear' : 'decisive';
  const playerSide = session.player_side as Side;
  const adoptedSide: Side = winner === 'player' ? playerSide : opposite(playerSide);

  const winningTurn = session.turns.find((t) => t.speaker === (winner === 'opponent' ? 'opponent' : 'player'));
  const categories: CategoryChoice[] = [
    { category_id: 'main_benefit', choice_id: adoptedSide === 'for' ? 'public_services' : 'budget' },
    { category_id: 'main_cost', choice_id: adoptedSide === 'for' ? 'budget' : 'public_services' },
  ];

  const sign = winner === 'player' ? 1 : -1;
  const factor = VICTORY_FACTOR[victoryStrength];
  const deltas = metrics.filter(isCountryMetric).map((metric, index) => ({
    metric_id: metric.id,
    delta: clamp(Math.round(BASE_DELTA[index % BASE_DELTA.length] * sign * factor), -MAX_DELTA, MAX_DELTA),
    reason: 'Mock hakem: argüman uzunluğu ve tutarlılık.',
  }));

  const metricChanges: MetricChange[] = metrics.map((metric) => {
    const proposed = deltas.find((d) => d.metric_id === metric.id)?.delta ?? null;
    const change =
      metric.id === DEBATE_PERFORMANCE ? PERFORMANCE_CHANGE[winner][victoryStrength] : (proposed ?? 0);
    const after = clamp(metric.value + change, metric.min, metric.max);
    return {
      metric_id: metric.id,
      name: metric.name,
      before: metric.value,
      proposed_delta: proposed,
      applied_delta: round1(after - metric.value),
      after,
      capped: after - metric.value !== change,
    };
  });

  const narrative =
    winner === 'player'
      ? 'Savunmanız daha tutarlı, daha iyi kanıtlanmış ve karşı argümanlara daha doğrudan yanıt veren bir yapıya sahipti.'
      : 'Rakibin savunması daha tutarlı ve karşı argümanlara daha doğrudan yanıt veren bir yapıya sahipti.';

  return {
    session_no: session.session_no,
    result_kind: 'full',
    qualitative: {
      winner,
      victory_strength: victoryStrength,
      narrative: `${narrative} Bu değerlendirme yalnızca oyun içi bir sonuçtur. (Mock hakem kararı)`,
      categories,
      evidence: winningTurn
        ? [{ turn_id: winningTurn.id, quote: winningTurn.text.slice(0, 140).replace(/\s+\S*$/, '') }]
        : [],
    },
    quantitative: { metric_deltas: deltas },
    rejection_reason: null,
    adopted_side: adoptedSide,
    metric_changes: metricChanges,
    judge_model: 'mock-judge (prompt v0)',
  };
}

function toSummary(game: Game): GameSummary {
  return {
    id: game.id,
    name: game.name ?? null,
    status: game.status,
    session_count: game.session_count,
    completed_sessions: game.sessions.filter((s) => s.status === 'finished').length,
    current_session: game.current_session,
    final_score: game.final_score ?? null,
    created_at: game.created_at,
    finished_at: game.finished_at ?? null,
  };
}

function shuffled<T>(items: readonly T[]): T[] {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

/** Backend'deki gibi: oyuncunun en az oynadığı konular (tarafı seçilmiş oturumlar), rastgele sırayla. */
function leastPlayed(ownerId: string, count: number): Topic[] {
  const played = new Map<string, number>();
  for (const entry of Object.values(state.games)) {
    if (entry.ownerId !== ownerId) continue;
    for (const session of entry.game.sessions) {
      if (session.player_side === null) continue;
      played.set(session.topic.id, (played.get(session.topic.id) ?? 0) + 1);
    }
  }
  // Array.sort kararlıdır: aynı sayıda oynanan konular karışık sırada kalır.
  const ordered = shuffled(MOCK_TOPICS).sort(
    (a, b) => (played.get(a.id) ?? 0) - (played.get(b.id) ?? 0),
  );
  return shuffled(ordered.slice(0, count));
}

/** Tutanak bölümleri ayrı dosyada; yalnızca ilk aramada yüklenir. */
async function researchPassages(): Promise<ResearchHit[]> {
  const { RESEARCH_PASSAGES } = await import('./researchPassages');
  return RESEARCH_PASSAGES;
}

/** Arşivin kaba bir taklidi: içerik kelimesi örtüşmesi, filtreler, taraf başına k, konuşma başına bir bölüm. */
function searchPassages(passages: ResearchHit[], params: ResearchSearchParams): ResearchHit[] {
  const stems = queryStems(params.q);
  const fold = (text: string) => text.replace(/İ/g, 'i').replace(/I/g, 'ı').toLocaleLowerCase('tr');
  const score = (hit: ResearchHit) => {
    const words = new Set((fold(hit.passage).match(/[\p{L}\p{N}]+/gu) ?? []).map((w) => w.slice(0, 5)));
    return [...stems].filter((s) => words.has(s)).length;
  };
  const sides: ParliamentSide[] = params.side ? [params.side] : ['government', 'opposition'];
  const k = params.k ?? 5;
  const ranked = passages
    .filter((h) => !params.topic || h.topic === params.topic)
    .filter((h) => (!params.date_from || h.date >= params.date_from) && (!params.date_to || h.date <= params.date_to))
    .map((hit, index) => ({ hit, index, score: score(hit) }))
    .filter((r) => r.score > 0)
    .sort((a, b) => b.score - a.score || a.index - b.index);
  return sides.flatMap((side) => {
    const seen = new Set<string>();
    return ranked
      .filter((r) => r.hit.side === side && !seen.has(r.hit.speech_id) && seen.add(r.hit.speech_id))
      .slice(0, k)
      .map((r) => clone(r.hit));
  });
}

/**
 * backend/app/research/answer.py MockWriter'ın aynısı: her tarafın en iyi bölümü için, ilk
 * kelimelerini birebir alıntılayan bir cümle. Gerçek modelin yerini tutmaz; akışı gösterir.
 */
function mockAnswerSentences(sources: ResearchHit[]): AnswerSentence[] {
  const sentences: AnswerSentence[] = [];
  for (const side of ['government', 'opposition', 'other'] as ParliamentSide[]) {
    const index = sources.findIndex((h) => h.side === side);
    if (index < 0) continue;
    const hit = sources[index];
    const quote = hit.excerpt.trim().split(/(?<=[.!?…])\s/)[0].split(/\s+/).slice(0, 18).join(' ');
    const who = hit.speaker_name ? `${speakerName(hit)}, ${hit.speaker}` : hit.speaker;
    const prefix = sentences.length === 0 ? 'Bulunan konuşmalara göre ' : '';
    sentences.push({
      text: `${prefix}${who} (${PARLIAMENT_SIDE_LABELS[side]}) şunu söyledi: «${quote}»`,
      sources: [index + 1],
      problems: [],
    });
  }
  return sentences;
}

export const mockApi: KursuApi = {
  async health() {
    return { status: 'ok', version: 'mock', environment: 'mock', llm_provider: 'mock' };
  },

  async register(payload) {
    await wait();
    const email = payload.email.trim().toLowerCase();
    const username = payload.username.trim().toLowerCase();

    if (!/^[a-z0-9_.]{3,30}$/.test(username)) invalid(messageFor(422));
    if (!/^\S+@\S+\.\S+$/.test(email)) invalid(messageFor(422));
    if (!isValidNewPassword(payload.password)) invalid(messageFor(422));
    if (state.users.some((u) => u.user.email === email)) {
      throw new ApiError(409, 'REQUEST_FAILED', messageFor(409, undefined, 'Email already registered'));
    }
    if (state.users.some((u) => u.user.username === username)) {
      throw new ApiError(409, 'REQUEST_FAILED', messageFor(409, undefined, 'Username already taken'));
    }

    const stored: StoredUser = {
      user: { id: newUuid(), email, username, created_at: nowIso() },
      password: payload.password,
      tokenVersion: 0,
      verified: false,
    };
    state.users.push(stored);
    persist();
    sendVerification(stored);
    return publicUser(stored.user);
  },

  async verifyEmail(token) {
    await wait();
    const userId = state.verificationTokens![token];
    const stored = state.users.find((u) => u.user.id === userId);
    if (!stored) fail(400, 'INVALID_VERIFICATION_TOKEN');
    stored.verified = true;
    persist();
  },

  async resendVerification(email) {
    await wait();
    const stored = state.users.find((u) => u.user.email === email.trim().toLowerCase());
    // Backend gibi: yanıt her durumda aynıdır, yalnızca doğrulanmamış hesaba bağlantı gider.
    const due = Date.now() - (stored?.verificationSentAt ?? 0) >= RESEND_INTERVAL_MS;
    if (stored && stored.verified === false && due) sendVerification(stored);
  },

  async forgotPassword(email) {
    await wait();
    const stored = state.users.find((u) => u.user.email === email.trim().toLowerCase());
    // Backend gibi: yanıt her durumda aynıdır, bağlantı en fazla dakikada bir gönderilir.
    if (!stored || Date.now() - (stored.resetSentAt ?? 0) < RESEND_INTERVAL_MS) return;
    stored.resetSentAt = Date.now();
    const token = `mock-reset-${newUuid()}`;
    state.resetTokens![token] = { userId: stored.user.id, version: stored.tokenVersion };
    persist();
    resetLinks.push({
      email: stored.user.email,
      link: `/reset-password?token=${encodeURIComponent(token)}`,
    });
  },

  async resetPassword({ token, password }) {
    await wait();
    if (!isValidNewPassword(password)) invalid(messageFor(422));
    const claim = state.resetTokens![token];
    const stored = state.users.find((u) => u.user.id === claim?.userId);
    // Bağlantı bir kez çalışır: şifre değişince tokenVersion artar, eski bağlantı eşleşmez.
    if (!claim || !stored || stored.tokenVersion !== claim.version) fail(400, 'INVALID_RESET_TOKEN');
    stored.password = password;
    stored.tokenVersion += 1;
    stored.verified = true;
    persist();
  },

  async changePassword({ current_password, new_password }) {
    await wait();
    const stored = currentUser();
    if (!isValidNewPassword(new_password)) invalid(messageFor(422));
    // Backend gibi: 401 değil 400, böylece istemci oturumu kapanmış saymaz.
    if (stored.password !== current_password) fail(400, 'WRONG_PASSWORD');
    stored.password = new_password;
    // Diğer cihazlardaki token'lar geçersiz olur; bu cihaz yeni token alır.
    stored.tokenVersion += 1;
    return authResult(stored);
  },

  async changeUsername(username) {
    await wait();
    const stored = currentUser();
    const name = username.trim().toLowerCase();
    if (!/^[a-z0-9_.]{3,30}$/.test(name)) invalid(messageFor(422));
    if (state.users.some((u) => u.user.username === name && u !== stored)) {
      fail(409, 'USERNAME_TAKEN');
    }
    stored.user.username = name;
    persist();
    return publicUser(stored.user);
  },

  async deleteAccount(password) {
    await wait();
    const stored = currentUser();
    if (stored.password !== password) fail(400, 'WRONG_PASSWORD');
    const id = stored.user.id;
    // Backend gibi: hesap, oyunları (oturum, tur ve kararlarıyla) ve token'ları gider.
    for (const [gameId, entry] of Object.entries(state.games)) {
      if (entry.ownerId === id) delete state.games[gameId];
    }
    for (const [token, entry] of Object.entries(state.tokens)) {
      if (entry.userId === id) delete state.tokens[token];
    }
    state.users = state.users.filter((u) => u !== stored);
    persist();
  },

  async login(payload) {
    await wait();
    const email = payload.email.trim().toLowerCase();
    const stored = state.users.find((u) => u.user.email === email);
    if (!stored || stored.password !== payload.password) {
      throw new ApiError(401, 'REQUEST_FAILED', messageFor(401, undefined, 'Wrong email or password'));
    }
    if (stored.verified === false) fail(403, 'EMAIL_NOT_VERIFIED');
    return authResult(stored);
  },

  async logout() {
    await wait();
    const stored = currentUser();
    // Tüm cihazlardaki token'lar geçersiz olur.
    stored.tokenVersion += 1;
    persist();
  },

  async me() {
    await wait();
    return publicUser(currentUser().user);
  },

  async listTopics() {
    await wait();
    return clone(MOCK_TOPICS);
  },

  async getGameConfig() {
    await wait();
    return clone(MOCK_GAME_CONFIG);
  },

  async listGames() {
    await wait();
    const { user } = currentUser();
    return Object.values(state.games)
      .filter((entry) => entry.ownerId === user.id)
      .map((entry) => toSummary(entry.game))
      .sort((a, b) => b.created_at.localeCompare(a.created_at));
  },

  async createGame(payload) {
    await wait();
    const { user } = currentUser();
    const count = payload.session_count;
    const { min_sessions, max_sessions, rounds_per_session, catalog_version } = MOCK_GAME_CONFIG;

    if (!Number.isInteger(count) || count < min_sessions || count > max_sessions) {
      fail(422, 'INVALID_SESSION_COUNT');
    }
    const byId = new Map(MOCK_TOPICS.map((topic) => [topic.id, topic]));
    const chosen = payload.topic_ids;
    if (
      chosen != null &&
      (chosen.length !== count ||
        new Set(chosen).size !== chosen.length ||
        chosen.some((id) => !byId.has(id)))
    ) {
      fail(422, 'INVALID_TOPICS');
    }
    const topics = chosen != null ? chosen.map((id) => byId.get(id)!) : leastPlayed(user.id, count);

    const game: Game = {
      id: newUuid(),
      name: null,
      status: 'active',
      session_count: count,
      completed_sessions: 0,
      current_session: 1,
      final_score: null,
      created_at: nowIso(),
      finished_at: null,
      catalog_version,
      metrics: MOCK_METRICS.map((m) => ({ id: m.id, name: m.name, value: m.initial, min: m.min, max: m.max })),
      sessions: topics.map((topic, index) => ({
        session_no: index + 1,
        topic,
        player_side: null,
        status: index === 0 ? 'choosing_side' : 'pending',
        next_speaker: null,
        rounds_played: 0,
        max_rounds: rounds_per_session,
        turns: [],
        verdict_available: false,
        adopted_side: null,
      })),
    };

    state.games[game.id] = { ownerId: user.id, game, verdicts: {}, clientTurns: {} };
    persist();
    return clone(game);
  },

  async renameGame(gameId, name) {
    await wait();
    const entry = ownedGame(gameId);
    // Backend gibi: kenarlardaki boşluk silinir, boş ad kaldırır, en fazla 60 karakter.
    const trimmed = name?.trim() ?? '';
    if (trimmed.length > GAME_NAME_MAX_LENGTH) invalid(messageFor(422));
    entry.game.name = trimmed || null;
    persist();
    return toSummary(entry.game);
  },

  async deleteGame(gameId) {
    await wait();
    const entry = ownedGame(gameId);
    // Bitmiş oyunun skoru sıralamada; silinmez.
    if (entry.game.status === 'finished') fail(409, 'GAME_FINISHED');
    delete state.games[gameId];
    persist();
  },

  async getGame(gameId) {
    await wait();
    const { game } = ownedGame(gameId);
    return clone({ ...game, completed_sessions: toSummary(game).completed_sessions });
  },

  async chooseSide(gameId, sessionNo, side) {
    await wait();
    const entry = ownedGame(gameId);
    const session = sessionOf(entry, sessionNo);

    if (session.player_side !== null) fail(409, 'SIDE_ALREADY_CHOSEN');
    if (session.status !== 'choosing_side') fail(409, 'SESSION_NOT_ACTIVE');

    session.player_side = side;
    advance(session);
    persist();
    return clone(session);
  },

  async submitTurn(gameId, sessionNo, payload) {
    await wait();
    const entry = ownedGame(gameId);
    const session = sessionOf(entry, sessionNo);

    // Aynı client_turn_id ikinci bir tur oluşturmaz; kayıtlı tur geri döner.
    const earlier = entry.clientTurns[payload.client_turn_id];
    if (earlier && earlier.sessionNo === sessionNo) {
      const find = (id: string | null) => session.turns.find((t) => t.id === id) ?? null;
      return clone({
        player_turn: find(earlier.playerTurnId) as Turn,
        opponent_turn: find(earlier.opponentTurnId),
        session,
      });
    }

    if (entry.game.status === 'finished') fail(409, 'GAME_FINISHED');
    if (session.status === 'awaiting_opponent') fail(409, 'NOT_YOUR_TURN');
    if (session.status !== 'awaiting_player') fail(409, 'SESSION_NOT_ACTIVE');

    const text = payload.text.trim();
    if (text.length === 0 || text.length > MOCK_GAME_CONFIG.max_turn_length) {
      invalid(`Argümanınız 1 ile ${MOCK_GAME_CONFIG.max_turn_length} karakter arasında olmalıdır.`);
    }

    const playerTurn = makeTurn('player', text);
    session.turns.push(playerTurn);
    advance(session);
    // advance() durumu değiştirdiği için TypeScript'in önceki daraltması burada geçerli değil.
    const statusAfter = session.status as Session['status'];
    // 'deferred': rakip yanıtı bu istekte gelmez; istemci akış endpoint'inden ister.
    const repliesNow = statusAfter === 'awaiting_opponent' && payload.opponent_reply !== 'deferred';
    const opponentTurn = repliesNow ? addOpponentTurn(session) : null;

    entry.clientTurns[payload.client_turn_id] = {
      sessionNo,
      playerTurnId: playerTurn.id,
      opponentTurnId: opponentTurn?.id ?? null,
    };
    persist();
    return clone({ player_turn: playerTurn, opponent_turn: opponentTurn, session });
  },

  async requestOpponentTurn(gameId, sessionNo) {
    await wait();
    const entry = ownedGame(gameId);
    const session = sessionOf(entry, sessionNo);

    if (session.status === 'awaiting_player') fail(409, 'NOT_YOUR_TURN');
    if (session.status !== 'awaiting_opponent') fail(409, 'SESSION_NOT_ACTIVE');

    const opponentTurn = addOpponentTurn(session);
    persist();
    return clone({ opponent_turn: opponentTurn, session });
  },

  async streamOpponentTurn(gameId, sessionNo, onText) {
    await wait();
    const entry = ownedGame(gameId);
    const session = sessionOf(entry, sessionNo);

    if (session.status === 'awaiting_player') fail(409, 'NOT_YOUR_TURN');
    if (session.status !== 'awaiting_opponent') fail(409, 'SESSION_NOT_ACTIVE');

    const opponentTurn = addOpponentTurn(session);
    persist();
    // Gerçek akış gibi metin kelime kelime gelir.
    let shown = '';
    for (const piece of opponentTurn.text.match(/\S+\s*/g) ?? []) {
      await new Promise<void>((resolve) => setTimeout(resolve, STREAM_PIECE_MS));
      shown += piece;
      onText(shown);
    }
    return clone({ opponent_turn: opponentTurn, session });
  },

  async evaluateSession(gameId, sessionNo) {
    await wait();
    const entry = ownedGame(gameId);
    const { game } = entry;
    const session = sessionOf(entry, sessionNo);

    // İdempotent: karar zaten varsa yeniden uygulanmaz.
    const existing = entry.verdicts[sessionNo];
    if (existing) {
      return clone({ verdict: existing, game: toSummary(game) });
    }
    if (!['awaiting_evaluation', 'evaluation_failed', 'evaluated'].includes(session.status)) {
      fail(409, 'SESSION_NOT_ACTIVE');
    }

    const verdict = judge(session, game.metrics);
    entry.verdicts[sessionNo] = verdict;
    for (const change of verdict.metric_changes) {
      const metric = game.metrics.find((m) => m.id === change.metric_id);
      if (metric) metric.value = change.after;
    }
    session.status = 'finished';
    session.verdict_available = true;
    session.adopted_side = verdict.adopted_side;

    const next = game.sessions[sessionNo];
    if (next) {
      next.status = 'choosing_side';
      game.current_session = next.session_no;
    } else {
      game.status = 'finished';
      game.finished_at = nowIso();
      game.final_score = finalScore(game.metrics);
    }
    game.completed_sessions = toSummary(game).completed_sessions;

    persist();
    return clone({ verdict, game: toSummary(game) });
  },

  async getVerdict(gameId, sessionNo) {
    await wait();
    const entry = ownedGame(gameId);
    sessionOf(entry, sessionNo);
    const verdict = entry.verdicts[sessionNo];
    if (!verdict) fail(409, 'EVALUATION_NOT_READY');
    return clone(verdict);
  },

  async getResults(gameId) {
    await wait();
    const entry = ownedGame(gameId);
    const { game } = entry;
    if (game.status !== 'finished') fail(409, 'GAME_NOT_FINISHED');

    return clone({
      game_id: game.id,
      final_score: game.final_score ?? 0,
      final_metrics: game.metrics,
      finished_at: game.finished_at ?? nowIso(),
      sessions: game.sessions.map((s) => {
        const verdict = entry.verdicts[s.session_no];
        return {
          session_no: s.session_no,
          topic_title: s.topic.title,
          player_side: s.player_side as Side,
          winner: verdict.qualitative.winner,
          victory_strength: verdict.qualitative.victory_strength,
          result_kind: verdict.result_kind,
          adopted_side: verdict.adopted_side,
          metric_changes: verdict.metric_changes,
        };
      }),
    });
  },

  async getLeaderboard(limit = 20) {
    await wait();
    const best = new Map<string, number>();
    for (const entry of Object.values(state.games)) {
      const score = entry.game.final_score;
      if (entry.game.status !== 'finished' || score == null) continue;
      best.set(entry.ownerId, Math.max(best.get(entry.ownerId) ?? -Infinity, score));
    }

    const sorted = [...best.entries()].sort((a, b) => b[1] - a[1]);
    // Eşit skorlar aynı sırayı paylaşır (1, 1, 3, ...).
    const ranked = sorted.map(([userId, score]) => ({
      userId,
      entry: {
        rank: sorted.findIndex(([, s]) => s === score) + 1,
        username: state.users.find((u) => u.user.id === userId)?.user.username ?? '?',
        best_score: score,
      } satisfies LeaderboardEntry,
    }));

    let meId: string | null = null;
    try {
      meId = currentUser().user.id;
    } catch {
      /* Sıralama herkese açıktır; token yoksa `me` boş kalır. */
    }

    return {
      entries: ranked.slice(0, limit).map((r) => r.entry),
      me: ranked.find((r) => r.userId === meId)?.entry ?? null,
    };
  },
  async getResearchOverview() {
    await wait();
    return clone(MOCK_RESEARCH_OVERVIEW);
  },

  async searchResearch(params) {
    currentUser();
    const q = params.q.trim();
    if (q.length < 3 || q.length > 300) invalid(messageFor(422, undefined, [{ loc: ['query', 'q'] }]));
    if (params.date_from && params.date_to && params.date_to < params.date_from) {
      invalid(messageFor(422, undefined, [{ loc: ['query', 'date_to'] }]));
    }
    await new Promise((resolve) => setTimeout(resolve, RESEARCH_MS));
    return { query: q, results: searchPassages(await researchPassages(), { ...params, q }) };
  },

  async getResearchSpeech(speechId) {
    currentUser();
    await wait();
    const hit = (await researchPassages()).find((h) => h.speech_id === speechId);
    if (!hit) {
      // Oyunun seçtiği alıntılar (backend'deki MockResearch.speech gibi): isimsiz, yalnızca alıntı.
      const curated = MOCK_RESEARCH_OVERVIEW.game_topics.flatMap((t) =>
        t.excerpts.filter((e) => speechIdOf(e.speech_id) === speechId).map((e) => ({ t, e })),
      );
      if (curated.length === 0) fail(404, 'SPEECH_NOT_FOUND');
      const [{ t, e }] = curated;
      return {
        speech_id: speechId,
        date: e.date ?? '',
        speaker: e.speaker === 'Bakan' ? 'Bakan' : 'Milletvekili',
        speaker_name: null,
        party: null,
        // Overview tarafı (iktidar/muhalefet) taşımaz; bakan her zaman iktidardadır.
        side: e.speaker === 'Bakan' ? 'government' : 'other',
        topic: t.research_topic,
        paragraphs: curated.map(({ e: part }) => ({ id: part.speech_id, text: part.excerpt })),
      };
    }
    return {
      speech_id: hit.speech_id,
      date: hit.date,
      speaker: hit.speaker,
      speaker_name: hit.speaker_name,
      party: hit.party,
      side: hit.side,
      topic: hit.topic,
      paragraphs: [{ id: hit.para_ids.join(','), text: hit.passage }],
    };
  },
  async getAdminStats() {
    await wait();
    const { user } = currentUser();
    // Backend gibi: yönetici olmayan, bilinmeyen bir yol gibi 404 alır.
    if (!isMockAdmin(user.email)) throw new ApiError(404, 'REQUEST_FAILED', messageFor(404));
    return mockAdminStats({
      users: state.users.length,
      verified: state.users.filter((u) => u.verified !== false).length,
      games: Object.values(state.games).map((entry) => entry.game),
    });
  },
  async answerResearch(payload) {
    currentUser();
    const q = payload.q.trim();
    if (q.length < 3 || q.length > 300) invalid(messageFor(422, undefined, [{ loc: ['body', 'q'] }]));
    await new Promise((resolve) => setTimeout(resolve, RESEARCH_MS * 2));
    const sources = searchPassages(await researchPassages(), { ...payload, q, k: 8 });
    const sentences = mockAnswerSentences(sources);
    return {
      query: q,
      status: sentences.length > 0 ? 'answered' : 'refused',
      sentences,
      sources,
      problems: [],
      model: 'mock / answer prompt 1',
    };
  },
};
