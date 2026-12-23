import { render, screen, within } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import App from '../../App';
import { mockApi } from '../../mocks/mockApi';
import { AuthProvider } from '../auth/AuthContext';
import { CHAMBER_SIZE, ChamberSeats } from './ChamberSeats';
import { titleFor } from './LeaderboardPage';

function openSignedOut(path: string) {
  window.localStorage.clear();
  render(
    <MemoryRouter initialEntries={[path]}>
      <AuthProvider>
        <App />
      </AuthProvider>
    </MemoryRouter>,
  );
}

describe('Sıralama', () => {
  afterEach(() => vi.restoreAllMocks());

  it('is open to a visitor, with only names and scores (UC-08)', async () => {
    vi.spyOn(mockApi, 'getLeaderboard').mockResolvedValue({
      entries: [{ rank: 1, username: 'elif', best_score: 62.5 }],
      me: null,
    });
    openSignedOut('/leaderboard');

    const row = await screen.findByRole('row', { name: /elif/ });
    expect(row).toHaveTextContent('62.5');
    expect(row).not.toHaveAttribute('aria-current');
    const header = screen.getByRole('banner');
    expect(within(header).getByRole('link', { name: 'Sıralama' })).toBeInTheDocument();
    expect(within(header).getByRole('link', { name: 'Giriş yap' })).toBeInTheDocument();
  });

  it('is linked from the login page', async () => {
    openSignedOut('/login');

    expect(await screen.findByRole('link', { name: 'sıralamaya göz atın' })).toHaveAttribute(
      'href',
      '/leaderboard',
    );
  });

  it('gives the Başkanlık Divanı titles in TBMM order', () => {
    expect(titleFor(1)).toBe('Meclis Başkanı');
    expect([2, 5].map(titleFor)).toEqual(['Başkanvekili', 'Başkanvekili']);
    expect([6, 8].map(titleFor)).toEqual(['İdare Amiri', 'İdare Amiri']);
    expect([9, 15].map(titleFor)).toEqual(['Kâtip Üye', 'Kâtip Üye']);
    expect(titleFor(16)).toBe('Milletvekili');
  });

  it('seats one player per chair and marks the signed-in player', () => {
    const entries = [
      { rank: 1, username: 'a', best_score: 80 },
      { rank: 2, username: 'me', best_score: 70 },
      { rank: 3, username: 'c', best_score: 60 },
    ];
    const { container } = render(<ChamberSeats entries={entries} me="me" />);
    expect(container.querySelectorAll('.chamber-seats__seat')).toHaveLength(CHAMBER_SIZE);
    expect(container.querySelectorAll('.is-taken')).toHaveLength(3);
    expect(container.querySelector('.is-me title')?.textContent).toBe('2. me · 70');
  });
});
