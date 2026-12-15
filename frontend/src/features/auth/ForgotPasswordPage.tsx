import { useState, type FormEvent } from 'react';
import { Link } from 'react-router-dom';
import { AuthLayout } from '../../components/layout/AuthLayout';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { toUserMessage } from '../../lib/errors';
import { isValidEmail } from '../../lib/validation';
import { mockResetLink } from '../../mocks/mockApi';
import { api, isMockMode } from '../../services';

/**
 * "Şifremi unuttum": e-postaya şifre yenileme bağlantısı istenir (sözleşme 0.9.0). Backend hesap
 * olsun olmasın aynı yanıtı verir, bu yüzden mesaj kesin konuşmaz.
 */
export function ForgotPasswordPage() {
  const [email, setEmail] = useState('');
  const [emailError, setEmailError] = useState<string | undefined>();
  const [formError, setFormError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [sentTo, setSentTo] = useState<string | null>(null);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setFormError(null);
    if (!isValidEmail(email)) {
      setEmailError('Geçerli bir e-posta adresi girin.');
      return;
    }
    setEmailError(undefined);
    setSubmitting(true);
    try {
      await api.forgotPassword(email.trim());
      setSentTo(email.trim());
    } catch (error) {
      setFormError(toUserMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  const mockLink = sentTo && isMockMode ? mockResetLink(sentTo) : undefined;

  return (
    <AuthLayout
      title="Şifremi unuttum"
      subtitle="E-posta adresinize yeni şifre belirleme bağlantısı gönderelim."
      footer={
        <>
          Şifrenizi hatırladınız mı? <Link to="/login">Giriş yapın</Link>
        </>
      }
    >
      {sentTo ? (
        <div className="stack">
          <Alert tone="success">
            <strong>{sentTo}</strong> adresine kayıtlı bir hesap varsa şifre yenileme bağlantısı
            gönderdik. Bağlantı kısa bir süre ve bir kez geçerlidir. E-posta birkaç dakika içinde
            gelmezse spam klasörüne bakın; yeni bağlantı en fazla dakikada bir gönderilir.
          </Alert>
          {mockLink && (
            <Alert tone="info">
              Mock modda e-posta gönderilmez: <Link to={mockLink}>yenileme bağlantısını açın</Link>.
            </Alert>
          )}
          <Button variant="secondary" block onClick={() => setSentTo(null)}>
            Başka bir adres dene
          </Button>
        </div>
      ) : (
        <>
          {formError && <Alert tone="error">{formError}</Alert>}
          <form className="stack" onSubmit={handleSubmit} noValidate>
            <Input
              label="E-posta"
              type="email"
              autoComplete="email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              error={emailError}
              disabled={submitting}
              autoFocus
            />
            <Button type="submit" block loading={submitting}>
              {submitting ? 'Gönderiliyor…' : 'Bağlantı gönder'}
            </Button>
          </form>
        </>
      )}
    </AuthLayout>
  );
}
