import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { tokenStorage } from '../../lib/tokenStorage';
import { mockApi } from '../../mocks/mockApi';
import { DEMO_USER, MOCK_GAME_CONFIG, MOCK_TOPICS } from '../../mocks/mockData';
import { api } from '../../services';
import type { Game } from '../../types/api';
import { TopicSelectPage } from './TopicSelectPage';

const [first, second, third] = MOCK_TOPICS;

function renderPage() {
  render(
    <MemoryRouter>
      <TopicSelectPage />
    </MemoryRouter>,
  );
}

function topicCard(title: string) {
  return screen.getByRole('button', { name: new RegExp(title) });
}

describe('TopicSelectPage', () => {
  let createGame: ReturnType<typeof vi.spyOn>;

  beforeEach(() => {
    vi.spyOn(api, 'getGameConfig').mockResolvedValue({ ...MOCK_GAME_CONFIG, max_sessions: 2 });
    vi.spyOn(api, 'listTopics').mockResolvedValue(MOCK_TOPICS);
    createGame = vi.spyOn(api, 'createGame').mockResolvedValue({ id: 'g1' } as Game);
  });

  afterEach(() => vi.restoreAllMocks());

  it('leaves the topics to the system by default', async () => {
    renderPage();

    fireEvent.click(await screen.findByRole('button', { name: '2 oturumlu oyunu başlat' }));

    await waitFor(() => expect(createGame).toHaveBeenCalledWith({ session_count: 2 }));
  });

  it('starts a game with the chosen topics in the order they were chosen', async () => {
    renderPage();
    fireEvent.click(await screen.findByRole('radio', { name: /Kendim seçeyim/ }));
    expect(screen.getByRole('button', { name: 'Konu seçin' })).toBeDisabled();

    fireEvent.click(topicCard(second.title));
    fireEvent.click(topicCard(first.title));

    expect(topicCard(second.title)).toHaveAttribute('aria-pressed', 'true');
    expect(topicCard(second.title)).toHaveTextContent('1. oturum');
    expect(topicCard(first.title)).toHaveTextContent('2. oturum');
    fireEvent.click(screen.getByRole('button', { name: '2 oturumlu oyunu başlat' }));

    await waitFor(() =>
      expect(createGame).toHaveBeenCalledWith({
        session_count: 2,
        topic_ids: [second.id, first.id],
      }),
    );
  });

  it('allows no more topics than sessions and lets a choice be undone', async () => {
    renderPage();
    fireEvent.click(await screen.findByRole('radio', { name: /Kendim seçeyim/ }));

    fireEvent.click(topicCard(first.title));
    fireEvent.click(topicCard(second.title));

    expect(topicCard(third.title)).toBeDisabled();
    fireEvent.click(topicCard(first.title));
    expect(topicCard(first.title)).toHaveAttribute('aria-pressed', 'false');
    expect(topicCard(third.title)).toBeEnabled();
    expect(screen.getByRole('button', { name: '1 oturumlu oyunu başlat' })).toBeEnabled();
  });
});

function renderWithRoutes() {
  return render(
    <MemoryRouter initialEntries={['/games/new']}>
      <Routes>
        <Route path="/games/new" element={<TopicSelectPage />} />
        <Route path="/games/:id" element={<p>Oyun ekranı</p>} />
      </Routes>
    </MemoryRouter>,
  );
}

describe('Yeni oyun: görünüm ve sahneye geçiş', () => {
  beforeEach(async () => {
    tokenStorage.clear();
    window.localStorage.clear();
    const result = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
    tokenStorage.set(result.access_token);
  });

  it('preselects the recommended count and updates the summary and the button', async () => {
    const user = userEvent.setup();
    renderWithRoutes();
    const three = await screen.findByRole('radio', { name: /3/ });
    expect(three).toHaveAttribute('aria-checked', 'true');
    expect(screen.getByText(/3 farklı konu/)).toBeInTheDocument();

    await user.click(screen.getByRole('radio', { name: '2' }));
    expect(screen.getByRole('radio', { name: '2' })).toHaveAttribute('aria-checked', 'true');
    expect(screen.getByText(/2 farklı konu/)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: '2 oturumlu oyunu başlat' })).toBeInTheDocument();
  });

  it('lists the agenda openly and reveals both positions of a topic', async () => {
    const user = userEvent.setup();
    renderWithRoutes();
    const [more] = await screen.findAllByRole('button', {
      name: 'Lehinde ve aleyhinde tezleri göster',
    });
    expect(more).toHaveAttribute('aria-expanded', 'false');
    await user.click(more);
    expect(more).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getAllByText('Lehinde')[0]).toBeVisible();
  });

  it('creates the game and goes to the stage', async () => {
    const user = userEvent.setup();
    renderWithRoutes();
    await user.click(await screen.findByRole('button', { name: /oturumlu oyunu başlat/ }));
    // Perde kapanır, ardından oyun ekranına geçilir.
    expect(await screen.findByRole('status')).toHaveTextContent('Gündem hazırlanıyor');
    expect(await screen.findByText('Oyun ekranı', {}, { timeout: 3000 })).toBeInTheDocument();
  });
});
