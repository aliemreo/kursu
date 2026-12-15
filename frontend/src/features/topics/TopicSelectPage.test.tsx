import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { beforeEach, describe, expect, it } from 'vitest';
import { tokenStorage } from '../../lib/tokenStorage';
import { mockApi } from '../../mocks/mockApi';
import { DEMO_USER } from '../../mocks/mockData';
import { TopicSelectPage } from './TopicSelectPage';

function renderPage() {
  return render(
    <MemoryRouter initialEntries={['/games/new']}>
      <Routes>
        <Route path="/games/new" element={<TopicSelectPage />} />
        <Route path="/games/:id" element={<p>Oyun ekranı</p>} />
      </Routes>
    </MemoryRouter>,
  );
}

describe('Yeni oyun', () => {
  beforeEach(async () => {
    tokenStorage.clear();
    window.localStorage.clear();
    const result = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
    tokenStorage.set(result.access_token);
  });

  it('preselects the recommended count and updates the summary and the button', async () => {
    const user = userEvent.setup();
    renderPage();
    const three = await screen.findByRole('radio', { name: /3/ });
    expect(three).toHaveAttribute('aria-checked', 'true');
    expect(screen.getByText(/3 farklı konu/)).toBeInTheDocument();

    await user.click(screen.getByRole('radio', { name: '2' }));
    expect(screen.getByRole('radio', { name: '2' })).toHaveAttribute('aria-checked', 'true');
    expect(screen.getByText(/2 farklı konu/)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Oyunu başlat\s*2 oturum/ })).toBeInTheDocument();
  });

  it('lists the agenda openly and reveals both positions of a topic', async () => {
    const user = userEvent.setup();
    renderPage();
    const list = await screen.findByRole('list');
    const first = list.querySelector('summary') as HTMLElement;
    expect(first.closest('details')).not.toHaveAttribute('open');
    await user.click(first);
    expect(first.closest('details')).toHaveAttribute('open');
    expect(screen.getAllByText('Lehinde')[0]).toBeVisible();
  });

  it('creates the game and goes to the stage', async () => {
    const user = userEvent.setup();
    renderPage();
    await user.click(await screen.findByRole('button', { name: /Oyunu başlat/ }));
    // Perde kapanır, ardından oyun ekranına geçilir.
    expect(await screen.findByRole('status')).toHaveTextContent('Gündem hazırlanıyor');
    expect(await screen.findByText('Oyun ekranı', {}, { timeout: 3000 })).toBeInTheDocument();
  });
});
