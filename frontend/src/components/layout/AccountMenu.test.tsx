import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import { AccountMenu } from './AccountMenu';

describe('AccountMenu', () => {
  it('opens a menu with the logout inside, and closes on Escape back to the trigger', async () => {
    const user = userEvent.setup();
    const onLogout = vi.fn();
    render(
      <MemoryRouter>
        <AccountMenu username="demo" onLogout={onLogout} loggingOut={false} />
      </MemoryRouter>,
    );
    const trigger = screen.getByRole('button', { name: /demo.*hesap menüsü/ });
    expect(screen.queryByRole('button', { name: /Çıkış yap/ })).not.toBeInTheDocument();

    await user.click(trigger);
    expect(trigger).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getByRole('link', { name: 'Kanıt kartlarım' })).toHaveAttribute('href', '/calisma/kartlar');
    expect(screen.getByRole('link', { name: 'Profil ve şifre' })).toHaveAttribute('href', '/profile');

    await user.keyboard('{Escape}');
    expect(trigger).toHaveAttribute('aria-expanded', 'false');
    expect(trigger).toHaveFocus();

    await user.click(trigger);
    await user.click(screen.getByRole('button', { name: /Çıkış yap/ }));
    expect(onLogout).toHaveBeenCalledOnce();
  });
});
