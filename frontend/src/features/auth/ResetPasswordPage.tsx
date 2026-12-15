import { useState, type FormEvent } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { AuthLayout } from '../../components/layout/AuthLayout';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { ERROR_MESSAGES, isApiError, toUserMessage } from '../../lib/errors';
import {
  PASSWORD_HINT,
  validateNewPassword,
  type FieldErrors,
  type NewPasswordField,
} from '../../lib/validation';
import { api } from '../../services';

/**
 * E-postadaki şifre yenileme bağlantısının açtığı sayfa: `/reset-password?token=...`. Yeni şifre
 * kaydedilince hesap tüm cihazlarda oturumu kapatır; oyuncu yeni şifresiyle giriş yapar.
 */
export function ResetPasswordPage() {
  const [params] = useSearchParams();
  const token = params.get('token') ?? '';

  const [password, setPassword] = useState('');
  const [passwordRepeat, setPasswordRepeat] = useState('');
  const [fieldErrors, setFieldErrors] = useState<FieldErrors<NewPasswordField>>({});
  const [formError, setFormError] = useState<string | null>(
    token ? null : ERROR_MESSAGES.INVALID_RESET_TOKEN,
  );
  const [linkInvalid, setLinkInvalid] = useState(!token);
  const [submitting, setSubmitting] = useState(false);
  const [done, setDone] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const errors = validateNewPassword(password, passwordRepeat);
    setFieldErrors(errors);
    setFormError(null);
    if (Object.keys(errors).length > 0) return;

    setSubmitting(true);
    try {
      await api.resetPassword({ token, password });
      setDone(true);
    } catch (error) {
      setFormError(toUserMessage(error));
      setLinkInvalid(isApiError(error, 'INVALID_RESET_TOKEN'));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <AuthLayout
      title="Yeni şifre belirle"
      subtitle="Yeni şifrenizle tüm cihazlarda yeniden giriş yaparsınız."
      footer={
        <>
          Şifrenizi hatırladınız mı? <Link to="/login">Giriş yapın</Link>
        </>
      }
    >
      {done ? (
        <>
          <Alert tone="success" title="Şifreniz değişti">
            Açık oturumlarınız kapatıldı. Yeni şifrenizle giriş yapabilirsiniz.
          </Alert>
          <Link className="btn btn--primary btn--block" to="/login">
            Giriş yap
          </Link>
        </>
      ) : linkInvalid ? (
        <div className="stack">
          <Alert tone="error">{formError}</Alert>
          <Link className="btn btn--primary btn--block" to="/forgot-password">
            Yeni bağlantı iste
          </Link>
        </div>
      ) : (
        <>
          {formError && <Alert tone="error">{formError}</Alert>}
          <form className="stack" onSubmit={handleSubmit} noValidate>
            <Input
              label="Yeni şifre"
              type="password"
              autoComplete="new-password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              error={fieldErrors.password}
              hint={PASSWORD_HINT}
              disabled={submitting}
              autoFocus
            />
            <Input
              label="Yeni şifre (tekrar)"
              type="password"
              autoComplete="new-password"
              value={passwordRepeat}
              onChange={(event) => setPasswordRepeat(event.target.value)}
              error={fieldErrors.passwordRepeat}
              disabled={submitting}
            />
            <Button type="submit" block loading={submitting}>
              {submitting ? 'Kaydediliyor…' : 'Şifreyi kaydet'}
            </Button>
          </form>
        </>
      )}
    </AuthLayout>
  );
}
