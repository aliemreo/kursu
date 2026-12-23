import { useState, type ChangeEvent, type FormEvent } from 'react';
import { Link, Navigate } from 'react-router-dom';
import { AuthLayout } from '../../components/layout/AuthLayout';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { toUserMessage } from '../../lib/errors';
import {
  PASSWORD_HINT,
  USERNAME_HINT,
  validateRegister,
  type FieldErrors,
  type RegisterField,
  type RegisterValues,
} from '../../lib/validation';
import { mockVerificationLink } from '../../mocks/mockApi';
import { isMockMode } from '../../services';
import { useAuth } from './AuthContext';
import { ResendVerification } from './ResendVerification';

const EMPTY_VALUES: RegisterValues = {
  username: '',
  email: '',
  password: '',
  passwordRepeat: '',
};

export function RegisterPage() {
  const { user, register } = useAuth();
  const [values, setValues] = useState<RegisterValues>(EMPTY_VALUES);
  const [fieldErrors, setFieldErrors] = useState<FieldErrors<RegisterField>>({});
  const [formError, setFormError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  // Kayıt başarılıysa doğrulama e-postasının gittiği adres.
  const [sentTo, setSentTo] = useState<string | null>(null);

  if (user) {
    return <Navigate to="/" replace />;
  }

  if (sentTo) {
    const mockLink = isMockMode ? mockVerificationLink(sentTo) : undefined;
    return (
      <AuthLayout
        title="E-postanızı kontrol edin"
        subtitle="Hesabınızı etkinleştirmek için bir adım kaldı."
        footer={
          <>
            Bağlantıyı açtınız mı? <Link to="/login">Giriş yapın</Link>
          </>
        }
      >
        <Alert tone="success">
          <strong>{sentTo}</strong> adresine bir doğrulama bağlantısı gönderdik. Bağlantıyı
          açtıktan sonra giriş yapabilirsiniz. E-posta birkaç dakika içinde gelmezse spam
          klasörüne bakın.
        </Alert>
        {mockLink && (
          <Alert tone="info">
            Mock modda e-posta gönderilmez: <Link to={mockLink}>doğrulama bağlantısını açın</Link>.
          </Alert>
        )}
        <ResendVerification email={sentTo} />
      </AuthLayout>
    );
  }

  function updateField(field: keyof RegisterValues) {
    return (event: ChangeEvent<HTMLInputElement>) => {
      const value = event.target.value;
      setValues((current) => ({ ...current, [field]: value }));
    };
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const errors = validateRegister(values);
    setFieldErrors(errors);
    setFormError(null);
    if (Object.keys(errors).length > 0) return;

    setSubmitting(true);
    try {
      await register({
        username: values.username.trim(),
        email: values.email.trim(),
        password: values.password,
      });
      setSentTo(values.email.trim());
    } catch (error) {
      setFormError(toUserMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <AuthLayout
      title="Hesap oluştur"
      subtitle="Birkaç bilgiyle hemen münazaraya başlayabilirsiniz."
      footer={
        <>
          Zaten hesabınız var mı? <Link to="/login">Giriş yapın</Link>
        </>
      }
    >
      {formError && <Alert tone="error">{formError}</Alert>}

      <form className="stack" onSubmit={handleSubmit} noValidate>
        <Input
          label="Kullanıcı adı"
          autoComplete="username"
          hint={`Sıralamada görünür. ${USERNAME_HINT}`}
          value={values.username}
          onChange={updateField('username')}
          error={fieldErrors.username}
          disabled={submitting}
        />
        <Input
          label="E-posta"
          type="email"
          autoComplete="email"
          value={values.email}
          onChange={updateField('email')}
          error={fieldErrors.email}
          disabled={submitting}
        />
        <Input
          label="Şifre"
          type="password"
          autoComplete="new-password"
          hint={PASSWORD_HINT}
          value={values.password}
          onChange={updateField('password')}
          error={fieldErrors.password}
          disabled={submitting}
        />
        <Input
          label="Şifre tekrarı"
          type="password"
          autoComplete="new-password"
          value={values.passwordRepeat}
          onChange={updateField('passwordRepeat')}
          error={fieldErrors.passwordRepeat}
          disabled={submitting}
        />
        <Button type="submit" block loading={submitting}>
          {submitting ? 'Hesap oluşturuluyor…' : 'Kayıt ol'}
        </Button>
      </form>
    </AuthLayout>
  );
}