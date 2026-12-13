import { useState } from 'react';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { toUserMessage } from '../../lib/errors';
import { api } from '../../services';

interface ResendVerificationProps {
  email: string;
}

/**
 * Doğrulama e-postasını yeniden ister. Backend hesap olsun olmasın aynı yanıtı verir ve aynı
 * hesaba en fazla dakikada bir e-posta gönderir; mesaj bu yüzden kesin konuşmaz.
 */
export function ResendVerification({ email }: ResendVerificationProps) {
  const [state, setState] = useState<'idle' | 'sending' | 'sent'>('idle');
  const [error, setError] = useState<string | null>(null);

  async function resend() {
    setState('sending');
    setError(null);
    try {
      await api.resendVerification(email.trim());
      setState('sent');
    } catch (caught) {
      setError(toUserMessage(caught));
      setState('idle');
    }
  }

  return (
    <div className="stack">
      {state === 'sent' && (
        <Alert tone="success">
          Hesabınız doğrulanmadıysa yeni bir bağlantı gönderdik. Birkaç dakika içinde gelmezse
          spam klasörüne bakın; yeni bağlantı en fazla dakikada bir gönderilir.
        </Alert>
      )}
      {error && <Alert tone="error">{error}</Alert>}
      <Button
        variant="secondary"
        block
        loading={state === 'sending'}
        disabled={state === 'sending' || email.trim() === ''}
        onClick={resend}
      >
        Doğrulama e-postasını tekrar gönder
      </Button>
    </div>
  );
}
