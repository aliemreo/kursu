import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { api } from '../../services';
import { VerifyEmailPage } from './VerifyEmailPage';

function renderAt(path: string) {
  render(
    <MemoryRouter initialEntries={[path]}>
      <VerifyEmailPage />
    </MemoryRouter>,
  );
}

const RESEND = { name: 'Doğrulama e-postasını tekrar gönder' };

describe('VerifyEmailPage', () => {
  afterEach(() => vi.restoreAllMocks());

  it('verifies the token from the link and offers to log in', async () => {
    const verify = vi.spyOn(api, 'verifyEmail').mockResolvedValue();

    renderAt('/verify-email?token=abc.def');

    expect(await screen.findByText('E-posta adresiniz doğrulandı')).toBeInTheDocument();
    expect(verify).toHaveBeenCalledWith('abc.def');
    expect(screen.getByRole('link', { name: 'Giriş yap' })).toHaveAttribute('href', '/login');
  });

  it('offers a new link when the token is rejected', async () => {
    vi.spyOn(api, 'verifyEmail').mockRejectedValue(
      new ApiError(400, 'INVALID_VERIFICATION_TOKEN', ERROR_MESSAGES.INVALID_VERIFICATION_TOKEN),
    );

    renderAt('/verify-email?token=eski');

    expect(await screen.findByText(ERROR_MESSAGES.INVALID_VERIFICATION_TOKEN)).toBeInTheDocument();
    expect(screen.getByRole('button', RESEND)).toBeDisabled(); // until an email is entered
  });

  it('does not call the API without a token', () => {
    const verify = vi.spyOn(api, 'verifyEmail');

    renderAt('/verify-email');

    expect(screen.getByText(ERROR_MESSAGES.INVALID_VERIFICATION_TOKEN)).toBeInTheDocument();
    expect(verify).not.toHaveBeenCalled();
  });
});
