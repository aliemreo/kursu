import { useState } from 'react';
import { Link, NavLink, Outlet, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../../features/auth/AuthContext';
import { Ornament } from '../ui/Ornament';
import { PodiumMark } from '../ui/PodiumMark';
import { LogoMark, LogoWordmark } from '../ui/KursuLogo';
import { AccountMenu } from './AccountMenu';

export function AppLayout() {
  const { user, isLoading, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [loggingOut, setLoggingOut] = useState(false);

  async function handleLogout() {
    setLoggingOut(true);
    await logout();
    navigate('/login', { replace: true });
  }

  return (
    <div className="app-shell">
      <a href="#main" className="skip-link">
        İçeriğe geç
      </a>

      <header className="site-header surface-dark">
        <div className="container site-header__inner">
          <Link to="/" className="brand brand--inverse" aria-label="Kürsü ana sayfa">
            <LogoMark className="brand__logo" motion="intro" />
            <LogoWordmark className="brand__word" />
            <span className="visually-hidden">Kürsü</span>
          </Link>

          <nav className="site-nav" aria-label="Ana gezinme">
            {user && (
              <>
                <NavLink to="/" end data-tour="nav-panel">
                  Panel
                </NavLink>
                <NavLink to="/games/new" data-tour="nav-new">
                  Yeni oyun
                </NavLink>
              </>
            )}
            <NavLink to="/calisma" data-tour="nav-study">
              Çalışma Salonu
            </NavLink>
            {user && (
              <NavLink to="/leaderboard" data-tour="nav-leaderboard">
                Sıralama
              </NavLink>
            )}
          </nav>

          {!user && !isLoading && (
            <div className="site-header__user">
              <Link to="/login" state={{ from: location.pathname }} className="btn btn--gold btn--sm">
                Giriş yap
              </Link>
              <Link to="/register" className="btn btn--ghost btn--on-dark btn--sm">
                Kayıt ol
              </Link>
            </div>
          )}

          {user && (
            <div className="site-header__user">
              <AccountMenu username={user.username} onLogout={handleLogout} loggingOut={loggingOut} />
            </div>
          )}
        </div>
      </header>

      {/* Sayfa değişiminde içerik yumuşakça belirir. */}
      <main id="main" className="container main page-enter" key={location.pathname}>
        <Outlet />
      </main>

      <footer className="site-footer surface-dark">
        <div className="container site-footer__inner">
          <div className="site-footer__brand">
            <PodiumMark size="sm" caption="Birlikte düşünelim" />
          </div>
          <Ornament className="ornament--footer" />
          <p>
            Kürsü kurgusal bir eğitim oyunudur; hakem kararları gerçek politika tahmini değildir.
            Konu içerikleri ParlaMint-TR (CC BY 4.0) temel alınarak hazırlanır.
          </p>
          <p className="site-footer__meta">BLG411E · Beetropic · 2026</p>
        </div>
      </footer>
    </div>
  );
}
