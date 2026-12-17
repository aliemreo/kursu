import { Link } from 'react-router-dom';
import { Alert } from '../../components/ui/Alert';
import { EmptyState } from '../../components/ui/EmptyState';
import { RevealTitle } from '../../components/ui/Reveal';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { api } from '../../services';
import { useAuth } from '../auth/AuthContext';
import { CHAMBER_SIZE, ChamberSeats } from './ChamberSeats';

/**
 * TBMM Başkanlık Divanı'ndaki sırayla unvanlar: 1 Başkan, 4 Başkanvekili, 3 İdare Amiri,
 * 7 Kâtip Üye; sonrası milletvekili. Gerçek parti ya da kişiyle ilişkisi yoktur.
 */
export function titleFor(rank: number): string {
  if (rank === 1) return 'Meclis Başkanı';
  if (rank <= 5) return 'Başkanvekili';
  if (rank <= 8) return 'İdare Amiri';
  if (rank <= 15) return 'Kâtip Üye';
  return 'Milletvekili';
}

/** Oyuncular en iyi nihai skorlarına göre sıralanır; yalnızca kullanıcı adı ve skor görünür. */
export function LeaderboardPage() {
  const { user } = useAuth();
  const { data, error, loading, reload } = useAsync(() => api.getLeaderboard(20), []);
  const entries = data?.entries ?? [];
  const top = entries.length > 0 ? Math.max(...entries.map((e) => e.best_score), 1) : 1;

  return (
    <div className="page leaderboard-page">
      <section
        className="leaderboard-band bleed surface-dark chamber-band chamber-band--plain"
        aria-labelledby="leaderboard-title"
      >
        <div className="leaderboard-band__inner">
          <div className="leaderboard-band__text">
            <p className="eyebrow eyebrow--gold">Sıralama</p>
            <RevealTitle id="leaderboard-title" className="display" text="Kürsünün en iyileri" />
            <p className="lead">
              En yüksek nihai skorlar mecliste yer alır. İlk on beş, Başkanlık Divanı'nın
              unvanlarını taşır.
            </p>
          </div>
          <div className="leaderboard-band__chamber">
            <ChamberSeats entries={entries} me={user?.username} />
            <p className="leaderboard-band__count">
              {entries.length} / {CHAMBER_SIZE} sandalye dolu
            </p>
          </div>
        </div>
      </section>

      <div className="leaderboard-body">
        {loading && <LoadingState label="Sıralama yükleniyor…" />}
        {error && <ErrorState message={error} onRetry={reload} />}

        {data && data.me && !data.entries.some((e) => e.username === data.me?.username) && (
          <Alert tone="info">
            Sizin sıranız: <strong>{data.me.rank}.</strong> · {titleFor(data.me.rank)} · En iyi
            skor {data.me.best_score}
          </Alert>
        )}

        {data && data.entries.length === 0 && (
          <EmptyState
            title="Meclis henüz boş"
            description="Bir oyunu bitiren ilk oyuncu Meclis Başkanı olarak ilk sandalyeye oturur."
            action={
              <Link to="/games/new" className="stage-cta stage-cta--sm">
                Oyun başlat
              </Link>
            }
          />
        )}

        {data && data.entries.length > 0 && (
          <table className="leaderboard">
            <thead>
              <tr>
                <th scope="col">Sıra</th>
                <th scope="col">Oyuncu</th>
                <th scope="col" className="leaderboard__score">
                  En iyi skor
                </th>
              </tr>
            </thead>
            <tbody>
              {data.entries.map((entry) => {
                const isMe = entry.username === user?.username;
                return (
                  <tr
                    key={entry.username}
                    className={cx(
                      isMe && 'leaderboard__me',
                      entry.rank <= 5 && 'leaderboard__divan',
                    )}
                    aria-current={isMe ? 'true' : undefined}
                  >
                    <td>
                      <span className={cx('rank', entry.rank <= 3 && `rank--${entry.rank}`)}>
                        {entry.rank}
                      </span>
                    </td>
                    <td className="leaderboard__player">
                      <span className="leaderboard__name">
                        {entry.username}
                        {isMe && <span className="muted"> (siz)</span>}
                      </span>
                      <span className="leaderboard__title">{titleFor(entry.rank)}</span>
                    </td>
                    <td className="leaderboard__score">
                      <span className="leaderboard__bar" aria-hidden="true">
                        <span style={{ width: `${(entry.best_score / top) * 100}%` }} />
                      </span>
                      {entry.best_score}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
