import { lazy, Suspense, useEffect } from 'react';
import { Link, Route, Routes, useLocation } from 'react-router-dom';
import { AppLayout } from './components/layout/AppLayout';
import { Colonnade } from './components/layout/Colonnade';
import { MockBanner } from './components/layout/MockBanner';
import { ProtectedRoute } from './components/layout/ProtectedRoute';
import { ForgotPasswordPage } from './features/auth/ForgotPasswordPage';
import { LoginPage } from './features/auth/LoginPage';
import { RegisterPage } from './features/auth/RegisterPage';
import { ResetPasswordPage } from './features/auth/ResetPasswordPage';
import { VerifyEmailPage } from './features/auth/VerifyEmailPage';
import { DashboardPage } from './features/dashboard/DashboardPage';
import { DebatePage } from './features/debate/DebatePage';
import { LeaderboardPage } from './features/leaderboard/LeaderboardPage';
import { ProfilePage } from './features/profile/ProfilePage';
import { StudyCardsPage } from './features/research/StudyCardsPage';
import { StudyCoverPage } from './features/research/StudyCoverPage';
import { StudyResultsPage } from './features/research/StudyResultsPage';
import { ResultsPage } from './features/results/ResultsPage';
import { TopicSelectPage } from './features/topics/TopicSelectPage';
import { LoadingState } from './components/ui/StateViews';
import { startAnalytics, trackPage } from './lib/analytics';

// Yalnızca yöneticiler açar; oyuncuların indirdiği koda girmesin diye ayrı yüklenir (ADR 0026).
const AdminPage = lazy(() => import('./features/admin/AdminPage'));

export default function App() {
  const { pathname } = useLocation();
  useEffect(() => startAnalytics(), []);
  useEffect(() => trackPage(pathname), [pathname]);

  return (
    <>
      <MockBanner />
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
        <Route path="/verify-email" element={<VerifyEmailPage />} />
        <Route path="/forgot-password" element={<ForgotPasswordPage />} />
        <Route path="/reset-password" element={<ResetPasswordPage />} />

        {/* Sıralama (UC-08) ve Çalışma Salonu kapağı herkese açık; arama ve kartlar giriş ister. */}
        <Route element={<AppLayout />}>
          <Route path="leaderboard" element={<LeaderboardPage />} />
          <Route path="calisma" element={<StudyCoverPage />} />
        </Route>

        <Route element={<ProtectedRoute />}>
          <Route element={<AppLayout />}>
            <Route index element={<DashboardPage />} />
            <Route path="games/new" element={<TopicSelectPage />} />
            <Route path="games/:gameId" element={<DebatePage />} />
            <Route path="games/:gameId/results" element={<ResultsPage />} />
            <Route path="profile" element={<ProfilePage />} />
            <Route path="calisma/ara" element={<StudyResultsPage />} />
            <Route path="calisma/kartlar" element={<StudyCardsPage />} />
            <Route
              path="admin"
              element={
                <Suspense fallback={<LoadingState label="Yönetim paneli yükleniyor…" />}>
                  <AdminPage />
                </Suspense>
              }
            />
          </Route>
        </Route>

        <Route path="*" element={<NotFoundPage />} />
      </Routes>
    </>
  );
}

function NotFoundPage() {
  return (
    <div className="not-found surface-dark">
      <Colonnade className="stage__arch" />
      <section className="not-found__card">
        <p className="eyebrow eyebrow--gold">404</p>
        <h1 className="display">Sayfa bulunamadı</h1>
        <p className="lead">Aradığınız sayfa mevcut değil veya taşınmış olabilir.</p>
        <Link className="btn btn--gold btn--lg" to="/">
          Ana sayfaya dön
        </Link>
      </section>
    </div>
  );
}