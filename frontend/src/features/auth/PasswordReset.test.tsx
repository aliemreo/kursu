import { fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { newUuid } from '../../lib/uuid';
import { PASSWORD_RULE_MESSAGE } from '../../lib/validation';
import { api } from '../../services';
import { ForgotPasswordPage } from './ForgotPasswordPage';
import { LoginPage } from './LoginPage';
import { ResetPasswordPage } from './ResetPasswordPage';

vi.mock('./AuthContext', () => ({ useAuth: () => ({ user: null, login: vi.fn() }) }));

function renderAt(path: string, page: React.ReactElement) {
  render(<MemoryRouter initialEntries={[path]}>{page}</MemoryRouter>);
}

// Made per run: secret scanners report password-like literals. A v4 UUID always has a digit.
const NEW_PASSWORD = newUuid();

describe('forgot password', () => {
  afterEach(() => vi.restoreAllMocks());

  it('is linked from the login page', () => {
    renderAt('/login', <LoginPage />);

    expect(screen.getByRole('link', { name: 'Şifremi unuttum' })).toHaveAttribute(
      'href',
      '/forgot-password',
    );
  });

  it('asks for a reset link and answers without telling whether the account exists', async () => {
    const forgot = vi.spyOn(api, 'forgotPassword').mockResolvedValue();
    renderAt('/forgot-password', <ForgotPasswordPage />);

    fireEvent.change(screen.getByLabelText('E-posta'), { target: { value: ' oyuncu@kursu.test ' } });
    fireEvent.click(screen.getByRole('button', { name: 'Bağlantı gönder' }));

    expect(await screen.findByText(/kayıtlı bir hesap varsa/)).toBeInTheDocument();
    expect(forgot).toHaveBeenCalledWith('oyuncu@kursu.test');
  });

  it('does not send an invalid address', () => {
    const forgot = vi.spyOn(api, 'forgotPassword');
    renderAt('/forgot-password', <ForgotPasswordPage />);

    fireEvent.change(screen.getByLabelText('E-posta'), { target: { value: 'adres-degil' } });
    fireEvent.click(screen.getByRole('button', { name: 'Bağlantı gönder' }));

    expect(screen.getByText('Geçerli bir e-posta adresi girin.')).toBeInTheDocument();
    expect(forgot).not.toHaveBeenCalled();
  });
});

describe('ResetPasswordPage', () => {
  afterEach(() => vi.restoreAllMocks());

  function fill(password: string, repeat = password) {
    fireEvent.change(screen.getByLabelText('Yeni şifre'), { target: { value: password } });
    fireEvent.change(screen.getByLabelText('Yeni şifre (tekrar)'), { target: { value: repeat } });
    fireEvent.click(screen.getByRole('button', { name: 'Şifreyi kaydet' }));
  }

  it('saves the new password with the token from the link', async () => {
    const reset = vi.spyOn(api, 'resetPassword').mockResolvedValue();
    renderAt('/reset-password?token=abc.def', <ResetPasswordPage />);

    fill(NEW_PASSWORD);

    expect(await screen.findByText('Şifreniz değişti')).toBeInTheDocument();
    expect(reset).toHaveBeenCalledWith({ token: 'abc.def', password: NEW_PASSWORD });
    expect(screen.getByRole('link', { name: 'Giriş yap' })).toHaveAttribute('href', '/login');
  });

  it('checks the new password before sending it', () => {
    const reset = vi.spyOn(api, 'resetPassword');
    renderAt('/reset-password?token=abc.def', <ResetPasswordPage />);

    fill(NEW_PASSWORD.slice(0, 4)); // too short
    expect(screen.getByText(PASSWORD_RULE_MESSAGE)).toBeInTheDocument();
    fill('x'.repeat(10)); // no digit
    expect(screen.getByText(PASSWORD_RULE_MESSAGE)).toBeInTheDocument();
    fill(NEW_PASSWORD, newUuid());
    expect(screen.getByText('Şifreler eşleşmiyor.')).toBeInTheDocument();
    expect(reset).not.toHaveBeenCalled();
  });

  it('offers a new link when the token is rejected', async () => {
    vi.spyOn(api, 'resetPassword').mockRejectedValue(
      new ApiError(400, 'INVALID_RESET_TOKEN', ERROR_MESSAGES.INVALID_RESET_TOKEN),
    );
    renderAt('/reset-password?token=eski', <ResetPasswordPage />);

    fill(NEW_PASSWORD);

    expect(await screen.findByText(ERROR_MESSAGES.INVALID_RESET_TOKEN)).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Yeni bağlantı iste' })).toHaveAttribute(
      'href',
      '/forgot-password',
    );
  });

  it('does not show the form without a token', () => {
    renderAt('/reset-password', <ResetPasswordPage />);

    expect(screen.getByText(ERROR_MESSAGES.INVALID_RESET_TOKEN)).toBeInTheDocument();
    expect(screen.queryByLabelText('Yeni şifre')).not.toBeInTheDocument();
  });
});
