import { useEffect, useId, useRef, useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useCurrentUser } from '../../features/auth/AuthContext';
import { resetOnboarding } from '../../features/onboarding/onboardingStorage';
import { initialOf } from '../../lib/labels';

interface AccountMenuProps {
  username: string;
  onLogout: () => void;
  loggingOut: boolean;
}

/**
 * Başlıktaki hesap: tek bir hap (baş harf ve kullanıcı adı), tıklayınca kısa bir menü açılır.
 * Çıkış menünün içinde; başlıkta yalnızca kim olduğunuz görünür. Esc, dışarı tıklama ve sayfa
 * değişimi menüyü kapatır.
 */
export function AccountMenu({ username, onLogout, loggingOut }: AccountMenuProps) {
  const [open, setOpen] = useState(false);
  const menuId = useId();
  const root = useRef<HTMLDivElement>(null);
  const trigger = useRef<HTMLButtonElement>(null);
  const location = useLocation();
  const navigate = useNavigate();
  const user = useCurrentUser();

  useEffect(() => setOpen(false), [location.pathname]);

  useEffect(() => {
    if (!open) return;
    const onPointer = (e: PointerEvent) => {
      if (!root.current?.contains(e.target as Node)) setOpen(false);
    };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setOpen(false);
        trigger.current?.focus();
      }
    };
    document.addEventListener('pointerdown', onPointer);
    document.addEventListener('keydown', onKey);
    return () => {
      document.removeEventListener('pointerdown', onPointer);
      document.removeEventListener('keydown', onKey);
    };
  }, [open]);

  return (
    <div className="account" ref={root}>
      <button
        ref={trigger}
        type="button"
        className="account__trigger"
        aria-expanded={open}
        aria-controls={menuId}
        onClick={() => setOpen((v) => !v)}
      >
        <span className="account__avatar" aria-hidden="true">
          {initialOf(username)}
        </span>
        <span className="account__name">{username}</span>
        <svg className="account__caret" viewBox="0 0 12 8" aria-hidden="true">
          <path d="M1 1.5l5 5 5-5" />
        </svg>
        <span className="visually-hidden">: hesap menüsü</span>
      </button>

      <div id={menuId} className="account__menu" hidden={!open}>
        <p className="account__who">
          <span className="account__label">Oturum açık</span>
          <strong>{username}</strong>
        </p>
        <Link to="/profile" className="account__item">
          Profil ve şifre
        </Link>
        <Link to="/calisma/kartlar" className="account__item">
          Kanıt kartlarım
        </Link>
        <Link to="/leaderboard" className="account__item">
          Sıralamadaki yerim
        </Link>
        {user?.is_admin && (
          <Link to="/admin" className="account__item">
            Yönetim paneli
          </Link>
        )}
        <button
          type="button"
          className="account__item"
          onClick={() => {
            // Turlar ve ipuçları yeniden gösterilir: site turu panelde hemen başlar.
            resetOnboarding(user?.id ?? 'guest');
            setOpen(false);
            navigate('/');
          }}
        >
          Tanıtımı yeniden göster
        </button>
        <button
          type="button"
          className="account__item account__item--logout"
          data-track="logout"
          onClick={onLogout}
          disabled={loggingOut}
        >
          {loggingOut ? 'Çıkış yapılıyor…' : 'Çıkış yap'}
          <small>Tüm cihazlardaki oturumlarınız kapanır</small>
        </button>
      </div>
    </div>
  );
}
