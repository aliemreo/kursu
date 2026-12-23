import { fireEvent, render, screen, within } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { api } from '../../services';
import type { Game, GameSummary } from '../../types/api';
import { DashboardPage } from './DashboardPage';

vi.mock('../auth/AuthContext', () => ({
  useAuth: () => ({ user: { username: 'oyuncu' } }),
  // The first-run tour asks for the user; it is off in tests (onboardingStorage).
  useCurrentUser: () => ({ username: 'oyuncu' }),
}));

function summary(id: string, status: 'active' | 'finished', name: string | null = null): GameSummary {
  return {
    id,
    name,
    status,
    session_count: 2,
    completed_sessions: status === 'finished' ? 2 : 1,
    current_session: 2,
    final_score: status === 'finished' ? 61.5 : null,
    created_at: `2026-12-1${id}T10:00:00Z`,
    finished_at: null,
  };
}

// Newest first, as the API lists them: game 3 is active, 2 is named and finished, 1 finished.
const GAMES = [summary('3', 'active'), summary('2', 'finished', 'İlk zafer'), summary('1', 'finished')];

async function renderPage() {
  vi.spyOn(api, 'listGames').mockResolvedValue(GAMES.map((g) => ({ ...g })));
  render(
    <MemoryRouter>
      <DashboardPage />
    </MemoryRouter>,
  );
  return screen.findByRole('region', { name: 'Tamamlanan oyunlar' });
}

const card = (name: string) => screen.getByRole('heading', { name, level: 3 }).closest('li')!;

describe('DashboardPage game list', () => {
  afterEach(() => vi.restoreAllMocks());

  it('shows the name of a named game and the number of the others', async () => {
    await renderPage();

    expect(screen.getByRole('heading', { name: 'İlk zafer', level: 3 })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Oyun I', level: 3 })).toBeInTheDocument();
    // The unfinished game is listed too, so it can be renamed or deleted.
    const active = screen.getByRole('region', { name: 'Devam eden oyunlar' });
    expect(within(active).getByRole('heading', { name: 'Oyun III', level: 3 })).toBeInTheDocument();
  });

  it('names the topic of the unfinished game on its card', async () => {
    const topic = (title: string) => ({ topic: { title } });
    vi.spyOn(api, 'getGame').mockResolvedValue({
      ...summary('3', 'active'),
      sessions: [topic('Okul yemeği'), topic('Yenilenebilir enerji')],
    } as unknown as Game);
    await renderPage();

    expect(await screen.findByText('II. oturum sizi bekliyor: Yenilenebilir enerji')).toBeInTheDocument();
    expect(api.getGame).toHaveBeenCalledWith('3');
  });

  it('keeps the card without a topic when the game cannot be loaded', async () => {
    vi.spyOn(api, 'getGame').mockRejectedValue(new ApiError(503, 'SERVER_BUSY', 'meşgul'));
    await renderPage();

    expect(screen.getByText('II. oturum sizi bekliyor')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Kaldığınız yerden devam edin' })).toBeInTheDocument();
  });

  it('renames a finished game', async () => {
    const rename = vi
      .spyOn(api, 'renameGame')
      .mockResolvedValue(summary('1', 'finished', 'Vergi turu'));
    await renderPage();

    fireEvent.click(within(card('Oyun I')).getByRole('button', { name: /Adını değiştir/ }));
    fireEvent.change(screen.getByLabelText('Oyun I için yeni ad'), {
      target: { value: '  Vergi turu ' },
    });
    fireEvent.click(screen.getByRole('button', { name: 'Kaydet' }));

    expect(await screen.findByRole('heading', { name: 'Vergi turu', level: 3 })).toBeInTheDocument();
    expect(rename).toHaveBeenCalledWith('1', 'Vergi turu');
  });

  it('sends null to remove a name', async () => {
    const rename = vi.spyOn(api, 'renameGame').mockResolvedValue(summary('2', 'finished'));
    await renderPage();

    fireEvent.click(within(card('İlk zafer')).getByRole('button', { name: /Adını değiştir/ }));
    fireEvent.change(screen.getByLabelText('İlk zafer için yeni ad'), { target: { value: ' ' } });
    fireEvent.click(screen.getByRole('button', { name: 'Kaydet' }));

    expect(await screen.findByRole('heading', { name: 'Oyun II', level: 3 })).toBeInTheDocument();
    expect(rename).toHaveBeenCalledWith('2', null);
  });

  it('offers deleting only for unfinished games', async () => {
    await renderPage();

    expect(within(card('Oyun I')).queryByRole('button', { name: /^Sil/ })).not.toBeInTheDocument();
    const active = screen.getByRole('region', { name: 'Devam eden oyunlar' });
    expect(within(active).getByRole('button', { name: /^Sil/ })).toBeInTheDocument();
  });

  it('deletes an unfinished game after asking', async () => {
    const remove = vi.spyOn(api, 'deleteGame').mockResolvedValue();
    await renderPage();
    const active = screen.getByRole('region', { name: 'Devam eden oyunlar' });

    fireEvent.click(within(active).getByRole('button', { name: /^Sil/ }));
    expect(remove).not.toHaveBeenCalled();
    fireEvent.click(screen.getByRole('button', { name: 'Oyunu sil' }));

    await screen.findByRole('link', { name: 'Yeni oyun başlat' });
    expect(remove).toHaveBeenCalledWith('3');
    expect(screen.queryByRole('region', { name: 'Devam eden oyunlar' })).not.toBeInTheDocument();
  });

  it('keeps the game when the deletion fails', async () => {
    vi.spyOn(api, 'deleteGame').mockRejectedValue(
      new ApiError(409, 'GAME_FINISHED', ERROR_MESSAGES.GAME_FINISHED),
    );
    await renderPage();
    const active = screen.getByRole('region', { name: 'Devam eden oyunlar' });

    fireEvent.click(within(active).getByRole('button', { name: /^Sil/ }));
    fireEvent.click(screen.getByRole('button', { name: 'Oyunu sil' }));

    expect(await screen.findByText(ERROR_MESSAGES.GAME_FINISHED)).toBeInTheDocument();
    expect(within(active).getByRole('heading', { name: 'Oyun III', level: 3 })).toBeInTheDocument();
  });
});

describe('DashboardPage how to play', () => {
  afterEach(() => vi.restoreAllMocks());

  const guide = () => screen.getByText('Nasıl oynanır?').closest('details')!;

  it('opens the five steps for a player without games', async () => {
    vi.spyOn(api, 'listGames').mockResolvedValue([]);
    render(
      <MemoryRouter>
        <DashboardPage />
      </MemoryRouter>,
    );
    await screen.findByText('Kürsü sizi bekliyor');

    expect(guide()).toHaveAttribute('open');
    expect(within(guide()).getAllByRole('listitem')).toHaveLength(5);
    // The score weights come from the same constant as the results page.
    expect(within(guide()).getByText(/ülke %70, münazara performansı %30/)).toBeInTheDocument();
  });

  it('stays folded for a player who has played', async () => {
    await renderPage();

    expect(guide()).not.toHaveAttribute('open');
  });
});
