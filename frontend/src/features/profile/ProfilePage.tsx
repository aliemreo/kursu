import { useState, type FormEvent } from 'react';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { RevealTitle } from '../../components/ui/Reveal';
import { toUserMessage } from '../../lib/errors';
import { formatDate } from '../../lib/labels';
import {
  PASSWORD_HINT,
  validatePasswordChange,
  type FieldErrors,
  type PasswordChangeField,
  type PasswordChangeValues,
} from '../../lib/validation';
import { useAuth } from '../auth/AuthContext';

const EMPTY: PasswordChangeValues = { currentPassword: '', newPassword: '', newPasswordRepeat: '' };

/** Profil: hesap bilgileri ve oturum açıkken şifre değiştirme (sözleşme 0.10.0). */
export function ProfilePage() {
  const { user, changePassword } = useAuth();
  const [values, setValues] = useState<PasswordChangeValues>(EMPTY);
  const [fieldErrors, setFieldErrors] = useState<FieldErrors<PasswordChangeField>>({});
  const [formError, setFormError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [done, setDone] = useState(false);

  function update(field: PasswordChangeField, value: string) {
    setValues((current) => ({ ...current, [field]: value }));
    setDone(false);
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const errors = validatePasswordChange(values);
    setFieldErrors(errors);
    setFormError(null);
    setDone(false);
    if (Object.keys(errors).length > 0) return;

    setSubmitting(true);
    try {
      await changePassword({
        current_password: values.currentPassword,
        new_password: values.newPassword,
      });
      setValues(EMPTY);
      setDone(true);
    } catch (error) {
      setFormError(toUserMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="page profile">
      <section
        className="profile__band bleed surface-dark chamber-band chamber-band--plain"
        aria-labelledby="profile-title"
      >
        <div className="profile__head">
          <p className="eyebrow eyebrow--gold">Profil</p>
          <RevealTitle id="profile-title" className="display" text={user?.username ?? 'Hesabım'} />
          <p className="lead">Hesap bilgileriniz ve şifreniz.</p>
        </div>
      </section>

      <div className="profile__body narrow">
        {user && (
          <section className="card profile__card" aria-labelledby="profile-account">
            <h2 id="profile-account" className="profile__title">
              Hesap
            </h2>
            <dl className="profile__facts">
              <div>
                <dt>Kullanıcı adı</dt>
                <dd>{user.username}</dd>
              </div>
              <div>
                <dt>E-posta</dt>
                <dd>{user.email}</dd>
              </div>
              <div>
                <dt>Üyelik tarihi</dt>
                <dd>{formatDate(user.created_at)}</dd>
              </div>
            </dl>
          </section>
        )}

        <section className="card profile__card" aria-labelledby="profile-password">
          <h2 id="profile-password" className="profile__title">
            Şifre değiştir
          </h2>
          <p className="profile__note">
            Şifreniz değişince diğer cihazlardaki oturumlarınız kapanır; bu cihazda oturumunuz
            açık kalır.
          </p>

          {done && (
            <Alert tone="success" title="Şifreniz değişti">
              Diğer cihazlardaki oturumlarınız kapatıldı.
            </Alert>
          )}
          {formError && <Alert tone="error">{formError}</Alert>}

          <form className="stack" onSubmit={handleSubmit} noValidate>
            <Input
              label="Mevcut şifre"
              type="password"
              autoComplete="current-password"
              value={values.currentPassword}
              onChange={(event) => update('currentPassword', event.target.value)}
              error={fieldErrors.currentPassword}
              disabled={submitting}
            />
            <Input
              label="Yeni şifre"
              type="password"
              autoComplete="new-password"
              value={values.newPassword}
              onChange={(event) => update('newPassword', event.target.value)}
              error={fieldErrors.newPassword}
              hint={PASSWORD_HINT}
              disabled={submitting}
            />
            <Input
              label="Yeni şifre (tekrar)"
              type="password"
              autoComplete="new-password"
              value={values.newPasswordRepeat}
              onChange={(event) => update('newPasswordRepeat', event.target.value)}
              error={fieldErrors.newPasswordRepeat}
              disabled={submitting}
            />
            <Button type="submit" loading={submitting}>
              {submitting ? 'Kaydediliyor…' : 'Şifreyi değiştir'}
            </Button>
          </form>
        </section>
      </div>
    </div>
  );
}
