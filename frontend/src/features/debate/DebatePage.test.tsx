import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import App from '../../App';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { tokenStorage } from '../../lib/tokenStorage';
import { newUuid } from '../../lib/uuid';
import { mockApi } from '../../mocks/mockApi';
import { DEMO_USER } from '../../mocks/mockData';
import { AuthProvider } from '../auth/AuthContext';

function renderGame(gameId: string) {
  // The session intro is a cut-scene; these tests start after it.
  window.localStorage.setItem(`kursu.intro.${gameId}.1`, 'seen');
  return render(
    <MemoryRouter initialEntries={[`/games/${gameId}`]}>
      <AuthProvider>
        <App />
      </AuthProvider>
    </MemoryRouter>,
  );
}

const busy = () => new ApiError(503, 'SERVER_BUSY', ERROR_MESSAGES.SERVER_BUSY);

/** A busy answer (503 SERVER_BUSY, contract 0.11.0, ADR 0025) changes nothing, so the player only
 * sees the message and tries again; the game is not shown as failed. */
describe('DebatePage when the model is busy', () => {
  beforeEach(async () => {
    tokenStorage.clear();
    window.localStorage.clear();
    const result = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
    tokenStorage.set(result.access_token);
  });
  afterEach(() => vi.restoreAllMocks());

  it('shows the busy message for the opponent and asks again on request', async () => {
    const user = userEvent.setup();
    const game = await mockApi.createGame({ session_count: 1 });
    // "against": the opponent opens, so the page asks for its turn at once.
    await mockApi.chooseSide(game.id, 1, 'against');
    const stream = vi.spyOn(mockApi, 'streamOpponentTurn').mockRejectedValueOnce(busy());
    renderGame(game.id);

    expect(
      await screen.findByText(ERROR_MESSAGES.SERVER_BUSY, {}, { timeout: 4000 }),
    ).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: 'Rakip yanıtını tekrar iste' }));
    await waitFor(() => expect(stream).toHaveBeenCalledTimes(2));
    await waitFor(() =>
      expect(screen.queryByText(ERROR_MESSAGES.SERVER_BUSY)).not.toBeInTheDocument(),
    );
  });

  it('keeps the session waiting for the judge, not failed', async () => {
    const user = userEvent.setup();
    const game = await mockApi.createGame({ session_count: 1 });
    const session = await mockApi.chooseSide(game.id, 1, 'for');
    for (let round = 0; round < session.max_rounds; round += 1) {
      await mockApi.submitTurn(game.id, 1, {
        text: 'Erişim kolaylaşır ve dar gelirli aileler en çok kazanan kesim olur.',
        client_turn_id: newUuid(),
      });
    }
    const evaluate = vi.spyOn(mockApi, 'evaluateSession').mockRejectedValueOnce(busy());
    renderGame(game.id);

    const announce = await screen.findByRole('button', { name: 'Kararı açıkla' }, { timeout: 4000 });
    await user.click(announce);
    expect(await screen.findByText(ERROR_MESSAGES.SERVER_BUSY)).toBeInTheDocument();
    // Still "Kararı açıkla", not the "Tekrar dene" of a failed evaluation.
    expect(screen.getByRole('button', { name: 'Kararı açıkla' })).toBeEnabled();
    expect(evaluate).toHaveBeenCalledTimes(1);
  }, 20_000);
});
