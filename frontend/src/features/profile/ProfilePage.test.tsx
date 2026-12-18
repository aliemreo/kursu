import { fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { newUuid } from '../../lib/uuid';
import { PASSWORD_RULE_MESSAGE } from '../../lib/validation';
import { ProfilePage } from './ProfilePage';

const changePassword = vi.fn();
const user = {
  id: newUuid(),
  email: 'oyuncu@kursu.test',
  username: 'oyuncu',
  created_at: '2026-12-01T10:00:00Z',
};

vi.mock('../auth/AuthContext', () => ({ useAuth: () => ({ user, changePassword }) }));

// Made per run: secret scanners report password-like literals. A v4 UUID always has a digit.
const CURRENT = newUuid();
const NEW_PASSWORD = newUuid();

function fill(current: string, next: string, repeat = next) {
  fireEvent.change(screen.getByLabelText('Mevcut şifre'), { target: { value: current } });
  fireEvent.change(screen.getByLabelText('Yeni şifre'), { target: { value: next } });
  fireEvent.change(screen.getByLabelText('Yeni şifre (tekrar)'), { target: { value: repeat } });
  fireEvent.click(screen.getByRole('button', { name: 'Şifreyi değiştir' }));
}

describe('ProfilePage', () => {
  afterEach(() => changePassword.mockReset());

  function renderPage() {
    render(
      <MemoryRouter>
        <ProfilePage />
      </MemoryRouter>,
    );
  }

  it('shows the account', () => {
    renderPage();

    expect(screen.getByText('oyuncu@kursu.test')).toBeInTheDocument();
    expect(screen.getByText('Kullanıcı adı')).toBeInTheDocument();
  });

  it('changes the password and empties the form', async () => {
    changePassword.mockResolvedValue(undefined);
    renderPage();

    fill(CURRENT, NEW_PASSWORD);

    expect(await screen.findByText('Şifreniz değişti')).toBeInTheDocument();
    expect(changePassword).toHaveBeenCalledWith({
      current_password: CURRENT,
      new_password: NEW_PASSWORD,
    });
    expect(screen.getByLabelText('Mevcut şifre')).toHaveValue('');
  });

  it('checks the new password before sending it', () => {
    renderPage();

    fill(CURRENT, NEW_PASSWORD.slice(0, 4));
    expect(screen.getByText(PASSWORD_RULE_MESSAGE)).toBeInTheDocument();

    fill(CURRENT, NEW_PASSWORD, `${NEW_PASSWORD}x`);
    expect(screen.getByText('Şifreler eşleşmiyor.')).toBeInTheDocument();

    fill(CURRENT, CURRENT);
    expect(screen.getByText('Yeni şifre mevcut şifrenizden farklı olmalı.')).toBeInTheDocument();

    fill('', NEW_PASSWORD);
    expect(screen.getByText('Mevcut şifrenizi girin.')).toBeInTheDocument();

    expect(changePassword).not.toHaveBeenCalled();
  });

  it('says so when the current password is wrong', async () => {
    changePassword.mockRejectedValue(
      new ApiError(400, 'WRONG_PASSWORD', ERROR_MESSAGES.WRONG_PASSWORD),
    );
    renderPage();

    fill(CURRENT, NEW_PASSWORD);

    expect(await screen.findByText(ERROR_MESSAGES.WRONG_PASSWORD)).toBeInTheDocument();
    expect(screen.queryByText('Şifreniz değişti')).not.toBeInTheDocument();
  });
});
