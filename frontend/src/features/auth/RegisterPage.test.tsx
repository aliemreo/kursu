import { fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { api } from '../../services';
import { AuthProvider } from './AuthContext';
import { RegisterPage } from './RegisterPage';

describe('RegisterPage', () => {
  afterEach(() => vi.restoreAllMocks());

  it('says before the first try that a username has no Turkish letters or spaces', async () => {
    const register = vi.spyOn(api, 'register');
    render(
      <MemoryRouter>
        <AuthProvider>
          <RegisterPage />
        </AuthProvider>
      </MemoryRouter>,
    );

    const username = await screen.findByLabelText('Kullanıcı adı');
    expect(username).toHaveAccessibleDescription(/boşluk ve Türkçe harf .* olmaz/);

    fireEvent.change(username, { target: { value: 'Elif Şahin' } });
    fireEvent.click(screen.getByRole('button', { name: 'Kayıt ol' }));

    expect(await screen.findByText(/yalnızca İngilizce harf/)).toBeInTheDocument();
    expect(register).not.toHaveBeenCalled();
  });
});
