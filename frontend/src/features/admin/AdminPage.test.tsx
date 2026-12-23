import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { mockAdminStats } from '../../mocks/mockAdmin';
import { api } from '../../services';
import AdminPage, { formatMs, p95Tone } from './AdminPage';

const auth = vi.hoisted(() => ({
  user: { id: 'u1', email: 'yonetici@kursu.test', username: 'yonetici', created_at: '', is_admin: true },
}));

vi.mock('../auth/AuthContext', () => ({
  useAuth: () => ({ user: auth.user }),
}));

function show() {
  render(
    <MemoryRouter>
      <AdminPage />
    </MemoryRouter>,
  );
}

describe('AdminPage', () => {
  afterEach(() => {
    vi.restoreAllMocks();
    auth.user = { ...auth.user, is_admin: true };
  });

  it('shows the players, the request times against NFR-11, the server and the page counts', async () => {
    const stats = mockAdminStats({ users: 4, verified: 3, games: [] });
    vi.spyOn(api, 'getAdminStats').mockResolvedValue(stats);
    vi.spyOn(api, 'listTopics').mockResolvedValue([]);
    show();

    const online = (await screen.findByText('Çevrimiçi')).closest('.admin-tile') as HTMLElement;
    expect(within(online).getByText(String(stats.users.online))).toBeInTheDocument();
    const p95 = screen.getByText('Normal istek p95').closest('.admin-tile') as HTMLElement;
    expect(p95).toHaveClass('admin-tile--ok');
    expect(within(p95).getByText(/hedef 1 sn/)).toBeInTheDocument();
    expect(screen.getByText('POST /games/{game_id}/sessions/{session_no}/turns')).toBeInTheDocument();
    expect(screen.getByText('Rakibin ilk kelimesi')).toBeInTheDocument();
    expect(screen.getByText('Argüman gönder')).toBeInTheDocument();

    await userEvent.setup().click(screen.getByRole('button', { name: 'Son 7 gün' }));
    expect(screen.getByRole('button', { name: 'Son 7 gün' })).toHaveAttribute('aria-pressed', 'true');
    expect(screen.getByText('Sonuçlar')).toBeInTheDocument();
  });

  it('leads with the overall state and names each check in words, not colour alone', async () => {
    const stats = mockAdminStats({ users: 4, verified: 3, games: [] });
    vi.spyOn(api, 'getAdminStats').mockResolvedValue(stats);
    vi.spyOn(api, 'listTopics').mockResolvedValue([]);
    show();

    const status = await screen.findByRole('region', { name: 'Genel durum' });
    // Örnek veride bir 5xx ve iki model hatası var: ikisi dikkat ister.
    expect(within(status).getByText('2 konu dikkat istiyor')).toBeInTheDocument();
    const errors = within(status).getByText('Sunucu hataları').closest('li') as HTMLElement;
    expect(errors).toHaveClass('admin-check--warn');
    expect(within(errors).getByText('Dikkat')).toBeInTheDocument();
    expect(screen.getByRole('meter', { name: 'CPU' })).toHaveAttribute('aria-valuenow', '23.5');
  });

  it('keeps the last numbers on screen when a refresh fails', async () => {
    const stats = mockAdminStats({ users: 4, verified: 3, games: [] });
    const getStats = vi
      .spyOn(api, 'getAdminStats')
      .mockResolvedValueOnce(stats)
      .mockRejectedValueOnce(new Error('ağ hatası'));
    vi.spyOn(api, 'listTopics').mockResolvedValue([]);
    show();

    await screen.findByText('Çevrimiçi');
    await userEvent.setup().click(screen.getByRole('button', { name: 'Şimdi yenile' }));

    expect(await screen.findByRole('alert')).toHaveTextContent('Son yenileme başarısız');
    expect(screen.getByText('Yenilenemedi')).toBeInTheDocument();
    expect(screen.getByText('Çevrimiçi')).toBeInTheDocument();
    expect(getStats).toHaveBeenCalledTimes(2);
  });

  it('is a missing page for anyone else, without asking the server', () => {
    auth.user = { ...auth.user, is_admin: false };
    const getStats = vi.spyOn(api, 'getAdminStats');
    show();

    expect(screen.getByText('Sayfa bulunamadı')).toBeInTheDocument();
    expect(getStats).not.toHaveBeenCalled();
  });
});

describe('formatting', () => {
  it('writes times in ms below a second and in seconds above', () => {
    expect(formatMs(null)).toBe('–');
    expect(formatMs(6.8)).toBe('6,8 ms');
    expect(formatMs(41.6)).toBe('42 ms');
    expect(formatMs(12400)).toBe('12,4 sn');
  });

  it('colours the p95 by the 1 s target', () => {
    expect(p95Tone(null)).toBeUndefined();
    expect(p95Tone(120)).toBe('ok');
    expect(p95Tone(700)).toBe('warn');
    expect(p95Tone(1500)).toBe('bad');
  });
});
