import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { newUuid } from '../../lib/uuid';
import { tokenStorage } from '../../lib/tokenStorage';
import { mockApi } from '../../mocks/mockApi';
import { DEMO_USER } from '../../mocks/mockData';
import { ResultsPage } from './ResultsPage';

/** Plays every session of a new mock game to its verdict and returns the game id. */
async function finishedGame(sessions: number) {
  const game = await mockApi.createGame({ session_count: sessions });
  for (let no = 1; no <= sessions; no += 1) {
    const session = await mockApi.chooseSide(game.id, no, 'for');
    for (let round = 0; round < session.max_rounds; round += 1) {
      await mockApi.submitTurn(game.id, no, {
        text: `Oturum ${no}, tur ${round}: ulaşım gideri dar gelirli aileler için ağır bir yük.`,
        client_turn_id: newUuid(),
      });
    }
    await mockApi.evaluateSession(game.id, no);
  }
  return game.id;
}

describe('ResultsPage (#48)', () => {
  beforeEach(async () => {
    // The metric chart measures its box; jsdom has no ResizeObserver.
    vi.stubGlobal(
      'ResizeObserver',
      class {
        observe() {}
        unobserve() {}
        disconnect() {}
      },
    );
    tokenStorage.clear();
    window.localStorage.clear();
    const result = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
    tokenStorage.set(result.access_token);
  });

  afterEach(() => vi.unstubAllGlobals());

  it('shows the turns of every session, with the judge-quoted turns marked', async () => {
    const user = userEvent.setup();
    const gameId = await finishedGame(2);
    const game = await mockApi.getGame(gameId);
    render(
      <MemoryRouter initialEntries={[`/games/${gameId}/results`]}>
        <Routes>
          <Route path="/games/:gameId/results" element={<ResultsPage />} />
        </Routes>
      </MemoryRouter>,
    );

    const toggles = await screen.findAllByRole(
      'button',
      { name: /Konuşma metnini göster/ },
      { timeout: 5000 },
    );
    expect(toggles).toHaveLength(2);

    for (const [index, toggle] of toggles.entries()) {
      const turns = game.sessions[index].turns;
      expect(toggle).toHaveTextContent(`${turns.length} konuşma`);
      await user.click(toggle);
      expect(toggle).toHaveAttribute('aria-expanded', 'true');
      const list = document.getElementById(toggle.getAttribute('aria-controls') ?? '') as HTMLElement;
      const items = within(list).getAllByRole('listitem').filter((li) => li.classList.contains('turn'));
      expect(items).toHaveLength(turns.length);
      expect(within(list).getByText(turns[0].text)).toBeInTheDocument();
      expect(within(list).getByText(turns[turns.length - 1].text)).toBeInTheDocument();
      // The mock judge quotes the winner's turn; that turn carries the note.
      expect(within(list).getAllByText('Hakem bu konuşmadan alıntı yaptı')).toHaveLength(1);
    }
  });
});
