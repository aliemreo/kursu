import { fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { newUuid } from '../../lib/uuid';
import { PASSWORD_RULE_MESSAGE } from '../../lib/validation';
import { ProfilePage } from './ProfilePage';

const changePassword = vi.fn();
const changeUsername = vi.fn();
const deleteAccount = vi.fn();
const user = {
  id: newUuid(),
  email: 'oyuncu@kursu.test',
  username: 'oyuncu',
  created_at: '2026-12-01T10:00:00Z',
};

vi.mock('../auth/AuthContext', () => ({
  useAuth: () => ({ user, changePassword, changeUsername, deleteAccount }),
}));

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
  afterEach(() => {
    changePassword.mockReset();
    changeUsername.mockReset();
    deleteAccount.mockReset();
  });

  function renderPage() {
    render(
      <MemoryRouter initialEntries={['/profile']}>
        <Routes>
          <Route path="/profile" element={<ProfilePage />} />
          <Route path="/login" element={<p>Giriş sayfası</p>} />
        </Routes>
      </MemoryRouter>,
    );
  }

  it('shows the account', () => {
    renderPage();

    expect(screen.getByText('oyuncu@kursu.test')).toBeInTheDocument();
    expect(screen.getByLabelText('Kullanıcı adı')).toHaveValue('oyuncu');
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

  describe('username', () => {
    const save = () => fireEvent.click(screen.getByRole('button', { name: 'Kullanıcı adını kaydet' }));

    it('changes the username', async () => {
      changeUsername.mockResolvedValue(undefined);
      renderPage();

      fireEvent.change(screen.getByLabelText('Kullanıcı adı'), { target: { value: ' yeni_ad ' } });
      save();

      expect(await screen.findByText('Kullanıcı adınız değişti')).toBeInTheDocument();
      expect(changeUsername).toHaveBeenCalledWith('yeni_ad');
    });

    it('checks the username before sending it', () => {
      renderPage();

      fireEvent.change(screen.getByLabelText('Kullanıcı adı'), { target: { value: 'ab' } });
      save();

      expect(screen.getByText(/3-30 karakter olmalı/)).toBeInTheDocument();
      expect(changeUsername).not.toHaveBeenCalled();
    });

    it('cannot save the username the account has', () => {
      renderPage();

      expect(screen.getByRole('button', { name: 'Kullanıcı adını kaydet' })).toBeDisabled();
    });

    it('says so when the username is taken', async () => {
      changeUsername.mockRejectedValue(
        new ApiError(409, 'USERNAME_TAKEN', ERROR_MESSAGES.USERNAME_TAKEN),
      );
      renderPage();

      fireEvent.change(screen.getByLabelText('Kullanıcı adı'), { target: { value: 'baskasi' } });
      save();

      expect(await screen.findByText(ERROR_MESSAGES.USERNAME_TAKEN)).toBeInTheDocument();
    });
  });

  describe('delete account', () => {
    function openAndFill(password: string, confirm = true) {
      fireEvent.click(screen.getByRole('button', { name: 'Hesabımı silmek istiyorum' }));
      fireEvent.change(screen.getByLabelText('Şifreniz'), { target: { value: password } });
      if (confirm) fireEvent.click(screen.getByRole('checkbox'));
    }

    const submit = () =>
      fireEvent.click(screen.getByRole('button', { name: 'Hesabı kalıcı olarak sil' }));

    it('deletes the account with the password and goes to the login page', async () => {
      deleteAccount.mockResolvedValue(undefined);
      renderPage();

      openAndFill(CURRENT);
      submit();

      expect(await screen.findByText('Giriş sayfası')).toBeInTheDocument();
      expect(deleteAccount).toHaveBeenCalledWith(CURRENT);
    });

    it('needs the confirmation and the password', () => {
      renderPage();

      openAndFill(CURRENT, false);
      expect(screen.getByRole('button', { name: 'Hesabı kalıcı olarak sil' })).toBeDisabled();

      fireEvent.change(screen.getByLabelText('Şifreniz'), { target: { value: '' } });
      fireEvent.click(screen.getByRole('checkbox'));
      submit();
      expect(screen.getByText('Onay için şifrenizi girin.')).toBeInTheDocument();
      expect(deleteAccount).not.toHaveBeenCalled();
    });

    it('stays on the page when the password is wrong', async () => {
      deleteAccount.mockRejectedValue(
        new ApiError(400, 'WRONG_PASSWORD', ERROR_MESSAGES.WRONG_PASSWORD),
      );
      renderPage();

      openAndFill(CURRENT);
      submit();

      expect(await screen.findByText(ERROR_MESSAGES.WRONG_PASSWORD)).toBeInTheDocument();
      expect(screen.queryByText('Giriş sayfası')).not.toBeInTheDocument();
    });
  });
});
