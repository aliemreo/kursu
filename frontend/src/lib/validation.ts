export type FieldErrors<K extends string> = Partial<Record<K, string>>;

export function isValidEmail(value: string): boolean {
  return /^\S+@\S+\.\S+$/.test(value.trim());
}

/** Sözleşmedeki Username kuralı: 3-30 karakter, yalnızca harf, rakam, "_" ve ".". */
export function isValidUsername(value: string): boolean {
  return /^[A-Za-z0-9_.]{3,30}$/.test(value.trim());
}

/** Kural hata alınmadan önce de görünsün: "Elif Şahin" gibi bir ad ilk denemede reddediliyordu. */
export const USERNAME_HINT =
  '3-30 karakter: İngilizce harf, rakam, "_" ve "."; boşluk ve Türkçe harf (ç, ğ, ı, ö, ş, ü) olmaz.';

/** Yeni şifre kuralı (sözleşmede NewPassword): en az 7 karakter ve en az bir rakam. */
export const PASSWORD_MIN_LENGTH = 7;
export const PASSWORD_RULE_MESSAGE = `Şifre en az ${PASSWORD_MIN_LENGTH} karakter olmalı ve en az bir rakam içermelidir.`;
export const PASSWORD_HINT = `En az ${PASSWORD_MIN_LENGTH} karakter ve en az bir rakam.`;

/** Kayıtta ve şifre yenilemede seçilen şifre. Girişte uygulanmaz: eski şifreler çalışmaya devam eder. */
export function isValidNewPassword(value: string): boolean {
  return value.length >= PASSWORD_MIN_LENGTH && /[0-9]/.test(value);
}

export type LoginField = 'email' | 'password';

export function validateLogin(email: string, password: string): FieldErrors<LoginField> {
  const errors: FieldErrors<LoginField> = {};
  if (!isValidEmail(email)) {
    errors.email = 'Geçerli bir e-posta adresi girin.';
  }
  if (password.length === 0) {
    errors.password = 'Şifre boş bırakılamaz.';
  }
  return errors;
}

export type RegisterField = 'username' | 'email' | 'password' | 'passwordRepeat';

export interface RegisterValues {
  username: string;
  email: string;
  password: string;
  passwordRepeat: string;
}

export function validateRegister(values: RegisterValues): FieldErrors<RegisterField> {
  const errors: FieldErrors<RegisterField> = {};
  if (!isValidUsername(values.username)) {
    errors.username =
      'Kullanıcı adı 3-30 karakter olmalı; yalnızca İngilizce harf, rakam, "_" ve "." içerebilir.';
  }
  if (!isValidEmail(values.email)) {
    errors.email = 'Geçerli bir e-posta adresi girin.';
  }
  if (!isValidNewPassword(values.password)) {
    errors.password = PASSWORD_RULE_MESSAGE;
  }
  if (values.passwordRepeat !== values.password) {
    errors.passwordRepeat = 'Şifreler eşleşmiyor.';
  }
  return errors;
}

export type NewPasswordField = 'password' | 'passwordRepeat';

/** Şifre yenilemede yeni şifre: kayıttaki kural, iki kez aynı yazılmış. */
export function validateNewPassword(
  password: string,
  passwordRepeat: string,
): FieldErrors<NewPasswordField> {
  const errors: FieldErrors<NewPasswordField> = {};
  if (!isValidNewPassword(password)) {
    errors.password = PASSWORD_RULE_MESSAGE;
  }
  if (passwordRepeat !== password) {
    errors.passwordRepeat = 'Şifreler eşleşmiyor.';
  }
  return errors;
}

export type PasswordChangeField = 'currentPassword' | 'newPassword' | 'newPasswordRepeat';

export interface PasswordChangeValues {
  currentPassword: string;
  newPassword: string;
  newPasswordRepeat: string;
}

/** Profilde şifre değiştirme: mevcut şifre herhangi biri olabilir, yeni şifre kayıttaki kurala uyar. */
export function validatePasswordChange(
  values: PasswordChangeValues,
): FieldErrors<PasswordChangeField> {
  const errors: FieldErrors<PasswordChangeField> = {};
  if (values.currentPassword.length === 0) {
    errors.currentPassword = 'Mevcut şifrenizi girin.';
  }
  if (!isValidNewPassword(values.newPassword)) {
    errors.newPassword = PASSWORD_RULE_MESSAGE;
  } else if (values.newPassword === values.currentPassword) {
    errors.newPassword = 'Yeni şifre mevcut şifrenizden farklı olmalı.';
  }
  if (values.newPasswordRepeat !== values.newPassword) {
    errors.newPasswordRepeat = 'Şifreler eşleşmiyor.';
  }
  return errors;
}

/** Profilde kullanıcı adı: kayıttaki kural. */
export function validateUsername(value: string): string | undefined {
  return isValidUsername(value)
    ? undefined
    : 'Kullanıcı adı 3-30 karakter olmalı; yalnızca İngilizce harf, rakam, "_" ve "." içerebilir.';
}

/** Oyunun adı en fazla bu kadar karakter olabilir (sözleşmede GameRename). */
export const GAME_NAME_MAX_LENGTH = 60;
