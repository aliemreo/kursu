import { useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { RevealTitle } from '../../components/ui/Reveal';
import { toUserMessage } from '../../lib/errors';
import { formatDate } from '../../lib/labels';
import {
  PASSWORD_HINT,
  USERNAME_HINT,
  validatePasswordChange,
  validateUsername,
  type FieldErrors,
  type PasswordChangeField,
  type PasswordChangeValues,
} from '../../lib/validation';
import type { User } from '../../types/api';
import { useAuth } from '../auth/AuthContext';

/**
 * Profil: hesap bilgileri, kullanıcı adı ve şifre değiştirme, hesabı silme (sözleşme 0.10.0).
 */
export function ProfilePage() {
  const { user } = useAuth();

  return (
    <div className="page profile">
      <section
        className="profile__band bleed surface-dark chamber-band chamber-band--plain"
        aria-labelledby="profile-title"
      >
        <div className="profile__head">
          <p className="eyebrow eyebrow--gold">Profil</p>
          <RevealTitle id="profile-title" className="display" text={user?.username ?? 'Hesabım'} />
          <p className="lead">Hesap bilgileriniz, kullanıcı adınız ve şifreniz.</p>
        </div>
      </section>

      <div className="profile__body narrow">
        {user && <AccountSection user={user} />}
        <PasswordSection />
        <DeleteSection />
      </div>
    </div>
  );
}

function AccountSection({ user }: { user: User }) {
  const { changeUsername } = useAuth();
  const [username, setUsername] = useState(user.username);
  const [fieldError, setFieldError] = useState<string | undefined>();
  const [formError, setFormError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [done, setDone] = useState(false);
  const unchanged = username.trim().toLowerCase() === user.username;

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const error = validateUsername(username);
    setFieldError(error);
    setFormError(null);
    setDone(false);
    if (error || unchanged) return;

    setSubmitting(true);
    try {
      await changeUsername(username.trim());
      setDone(true);
    } catch (err) {
      setFormError(toUserMessage(err));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="card profile__card" aria-labelledby="profile-account">
      <h2 id="profile-account" className="profile__title">
        Hesap
      </h2>
      <dl className="profile__facts">
        <div>
          <dt>E-posta</dt>
          <dd>{user.email}</dd>
        </div>
        <div>
          <dt>Üyelik tarihi</dt>
          <dd>{formatDate(user.created_at)}</dd>
        </div>
      </dl>

      {done && (
        <Alert tone="success" title="Kullanıcı adınız değişti">
          Sıralamada artık <strong>{user.username}</strong> adıyla görünürsünüz.
        </Alert>
      )}
      {formError && <Alert tone="error">{formError}</Alert>}

      <form className="stack" onSubmit={handleSubmit} noValidate>
        <Input
          label="Kullanıcı adı"
          autoComplete="username"
          value={username}
          onChange={(event) => {
            setUsername(event.target.value);
            setDone(false);
          }}
          error={fieldError}
          hint={`Sıralamada görünen ad; girişte e-postanızı kullanırsınız. ${USERNAME_HINT}`}
          disabled={submitting}
        />
        <Button
          type="submit"
          variant="secondary"
          loading={submitting}
          disabled={unchanged}
          data-track="username-change"
        >
          {submitting ? 'Kaydediliyor…' : 'Kullanıcı adını kaydet'}
        </Button>
      </form>
    </section>
  );
}

const EMPTY_PASSWORDS: PasswordChangeValues = {
  currentPassword: '',
  newPassword: '',
  newPasswordRepeat: '',
};

function PasswordSection() {
  const { changePassword } = useAuth();
  const [values, setValues] = useState<PasswordChangeValues>(EMPTY_PASSWORDS);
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
      setValues(EMPTY_PASSWORDS);
      setDone(true);
    } catch (error) {
      setFormError(toUserMessage(error));
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="card profile__card" aria-labelledby="profile-password">
      <h2 id="profile-password" className="profile__title">
        Şifre değiştir
      </h2>
      <p className="profile__note">
        Şifreniz değişince diğer cihazlardaki oturumlarınız kapanır; bu cihazda oturumunuz açık
        kalır.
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
        <Button type="submit" loading={submitting} data-track="password-change">
          {submitting ? 'Kaydediliyor…' : 'Şifreyi değiştir'}
        </Button>
      </form>
    </section>
  );
}

function DeleteSection() {
  const { deleteAccount } = useAuth();
  const navigate = useNavigate();
  const [open, setOpen] = useState(false);
  const [password, setPassword] = useState('');
  const [confirmed, setConfirmed] = useState(false);
  const [fieldError, setFieldError] = useState<string | undefined>();
  const [formError, setFormError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  function cancel() {
    setOpen(false);
    setPassword('');
    setConfirmed(false);
    setFieldError(undefined);
    setFormError(null);
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const error = password.length === 0 ? 'Onay için şifrenizi girin.' : undefined;
    setFieldError(error);
    setFormError(null);
    if (error || !confirmed) return;

    setSubmitting(true);
    try {
      await deleteAccount(password);
      navigate('/login', { replace: true, state: { accountDeleted: true } });
    } catch (err) {
      setFormError(toUserMessage(err));
      setSubmitting(false);
    }
  }

  return (
    <section className="card profile__card profile__danger" aria-labelledby="profile-delete">
      <h2 id="profile-delete" className="profile__title">
        Hesabı sil
      </h2>
      <p className="profile__note">
        Hesabınız, bütün oyunlarınız, münazara metinleriniz ve sıralamadaki yeriniz kalıcı olarak
        silinir. Bu işlem geri alınamaz.
      </p>

      {!open ? (
        <Button variant="danger" onClick={() => setOpen(true)}>
          Hesabımı silmek istiyorum
        </Button>
      ) : (
        <>
          {formError && <Alert tone="error">{formError}</Alert>}
          <form className="stack" onSubmit={handleSubmit} noValidate>
            <Input
              label="Şifreniz"
              type="password"
              autoComplete="current-password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              error={fieldError}
              disabled={submitting}
              autoFocus
            />
            <label className="profile__confirm">
              <input
                type="checkbox"
                checked={confirmed}
                onChange={(event) => setConfirmed(event.target.checked)}
                disabled={submitting}
              />
              <span>Hesabımın ve bütün oyunlarımın geri alınamaz biçimde silineceğini anlıyorum.</span>
            </label>
            <div className="profile__actions">
              <Button
                type="submit"
                variant="danger"
                data-track="account-delete"
                loading={submitting}
                disabled={!confirmed}
              >
                {submitting ? 'Siliniyor…' : 'Hesabı kalıcı olarak sil'}
              </Button>
              <Button variant="ghost" onClick={cancel} disabled={submitting}>
                Vazgeç
              </Button>
            </div>
          </form>
        </>
      )}
    </section>
  );
}
