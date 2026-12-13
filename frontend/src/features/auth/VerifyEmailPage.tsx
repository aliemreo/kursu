import { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { AuthLayout } from '../../components/layout/AuthLayout';
import { Alert } from '../../components/ui/Alert';
import { Input } from '../../components/ui/Input';
import { LoadingState } from '../../components/ui/StateViews';
import { ERROR_MESSAGES, toUserMessage } from '../../lib/errors';
import { api } from '../../services';
import { ResendVerification } from './ResendVerification';

type Status = 'verifying' | 'verified' | 'failed';

/** E-postadaki bağlantının açtığı sayfa: `/verify-email?token=...` */
export function VerifyEmailPage() {
  const [params] = useSearchParams();
  const token = params.get('token') ?? '';
  const [status, setStatus] = useState<Status>(token ? 'verifying' : 'failed');
  const [error, setError] = useState<string>(ERROR_MESSAGES.INVALID_VERIFICATION_TOKEN);
  const [email, setEmail] = useState('');

  useEffect(() => {
    if (!token) return;
    let active = true;
    // Doğrulama tekrarlanabilir, bu yüzden StrictMode'daki ikinci çağrı zararsızdır.
    api
      .verifyEmail(token)
      .then(() => active && setStatus('verified'))
      .catch((caught: unknown) => {
        if (!active) return;
        setError(toUserMessage(caught));
        setStatus('failed');
      });
    return () => {
      active = false;
    };
  }, [token]);

  return (
    <AuthLayout
      title="E-posta doğrulama"
      subtitle="Hesabınız doğrulandıktan sonra münazaraya başlayabilirsiniz."
      footer={
        <>
          Hesabınız doğrulandı mı? <Link to="/login">Giriş yapın</Link>
        </>
      }
    >
      {status === 'verifying' && <LoadingState label="Bağlantı doğrulanıyor…" />}

      {status === 'verified' && (
        <>
          <Alert tone="success" title="E-posta adresiniz doğrulandı">
            Artık giriş yapabilirsiniz.
          </Alert>
          <Link className="btn btn--primary btn--block" to="/login">
            Giriş yap
          </Link>
        </>
      )}

      {status === 'failed' && (
        <div className="stack">
          <Alert tone="error">{error}</Alert>
          <Input
            label="E-posta"
            type="email"
            autoComplete="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
          />
          <ResendVerification email={email} />
        </div>
      )}
    </AuthLayout>
  );
}
