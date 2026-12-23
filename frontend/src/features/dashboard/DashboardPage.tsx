import { useState, type FormEvent, type KeyboardEvent } from 'react';
import { Link } from 'react-router-dom';
import { Colonnade } from '../../components/layout/Colonnade';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { EmptyState } from '../../components/ui/EmptyState';
import { ProgressBar } from '../../components/ui/ProgressBar';
import { Reveal, RevealTitle } from '../../components/ui/Reveal';
import { StatusBadge } from '../../components/ui/StatusBadge';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { toUserMessage } from '../../lib/errors';
import { formatDate } from '../../lib/labels';
import { GAME_NAME_MAX_LENGTH } from '../../lib/validation';
import { roman } from '../../lib/roman';
import { api } from '../../services';
import type { GameSummary } from '../../types/api';
import { useAuth } from '../auth/AuthContext';
import { siteSteps } from '../onboarding/steps';
import { Tour } from '../onboarding/Tour';
import { useOnboarding } from '../onboarding/useOnboarding';
import { HowToPlay } from './HowToPlay';

export function DashboardPage() {
  const { user } = useAuth();
  const { data, error, loading, reload, setData } = useAsync(() => api.listGames(), []);
  const siteTour = useOnboarding('site');

  const games = data ?? [];
  // Liste en yeniden eskiye gelir; numaralar en eskiden başlar.
  const numberOf = (game: GameSummary) => games.length - games.indexOf(game);
  const active = games.filter((g) => g.status === 'active');
  const finished = games.filter((g) => g.status === 'finished');
  const resume = active[0];
  const scores = finished.map((g) => g.final_score).filter((s): s is number => s != null);
  const best = scores.length > 0 ? Math.max(...scores) : null;

  const actions: GameActions = {
    numberOf,
    onRenamed: (summary) => setData(games.map((g) => (g.id === summary.id ? summary : g))),
    onDeleted: (id) => setData(games.filter((g) => g.id !== id)),
  };

  return (
    <div className="page">
      <section className="stage bleed surface-dark" aria-labelledby="welcome-title">
        <Colonnade className="stage__arch" />
        <div className="container stage__inner">
          <div className="stage__text">
            <p className="eyebrow eyebrow--gold">Meclis açıldı</p>
            <RevealTitle
              id="welcome-title"
              className="display"
              text={`Hoş geldiniz, ${user?.username ?? ''}`}
            />
            <p className="lead">
              Tarafınızı seçin, yapay zekâ rakibine karşı tezinizi savunun ve bağımsız hakemin
              kararını dinleyin.
            </p>
          </div>

          {resume ? (
            <ResumeCard game={resume} number={numberOf(resume)} />
          ) : (
            data && (
              <Reveal delay={300} className="stage__cta">
                <Link to="/games/new" className="btn btn--gold btn--lg" data-tour="start" data-track="game-new">
                  Yeni oyun başlat
                </Link>
              </Reveal>
            )
          )}
        </div>
      </section>

      {/* İlk ziyarette kısa site turu; oyun listesi gelince (başlat düğmesi yerindeyken) başlar. */}
      {data && siteTour.due && <Tour steps={siteSteps()} label="Site tanıtımı" onClose={siteTour.finish} />}

      {loading && <LoadingState label="Oyunlar yükleniyor…" />}
      {error && <ErrorState message={error} onRetry={reload} />}

      {data && data.length > 0 && (
        <Reveal>
          <ul className="stat-grid" aria-label="Özet">
            <li className="stat">
              <span className="stat__value">{games.length}</span>
              <span className="stat__label">Oynanan oyun</span>
            </li>
            <li className="stat">
              <span className="stat__value">{finished.length}</span>
              <span className="stat__label">Tamamlanan</span>
            </li>
            <li className="stat">
              <span className="stat__value">{best ?? '–'}</span>
              <span className="stat__label">En iyi skor</span>
            </li>
          </ul>
        </Reveal>
      )}

      {data && data.length === 0 && (
        <Reveal>
          <EmptyState
            title="Kürsü sizi bekliyor"
            description="İlk oyununuzu başlatmak için oturum sayısını seçmeniz yeterli. Bir oturum birkaç dakika sürer."
            action={
              <Link to="/games/new" className="btn btn--primary">
                İlk oyunu başlat
              </Link>
            }
          />
        </Reveal>
      )}

      {data && (
        <Reveal>
          <HowToPlay open={data.length === 0} />
        </Reveal>
      )}

      {active.length > 0 && (
        <GameSection title="Devam eden oyunlar" games={active} actions={actions} />
      )}
      {finished.length > 0 && (
        <GameSection title="Tamamlanan oyunlar" games={finished} actions={actions} />
      )}
    </div>
  );
}

/** Yarım kalan en son oyun: panelin tek ve belirgin birincil eylemi. */
function ResumeCard({ game, number }: { game: GameSummary; number: number }) {
  // Oyun listesi konuyu taşımaz; bekleyen oturumun konusu oyunun kendisinden gelir. Gelmezse kart
  // konusuz da işe yarar.
  const { data } = useAsync(() => api.getGame(game.id), [game.id]);
  const topic = data?.sessions[game.current_session - 1]?.topic.title;

  return (
    <Reveal delay={250} className="resume-card">
      <p className="eyebrow eyebrow--gold">Yarım kalan oyun</p>
      <h2 className="resume-card__title">
        {gameName(game, number)}
        <span>
          {roman(game.current_session)}. oturum sizi bekliyor
          {topic && `: ${topic}`}
        </span>
      </h2>
      <ProgressBar
        value={game.completed_sessions}
        max={game.session_count}
        label={`${game.completed_sessions} / ${game.session_count} oturum tamamlandı`}
      />
      <div className="resume-card__actions">
        <Link to={`/games/${game.id}`} className="btn btn--gold btn--lg" data-tour="start">
          Kaldığınız yerden devam edin
        </Link>
        <Link to="/games/new" className="btn btn--on-dark" data-track="game-new">
          Yeni oyun
        </Link>
      </div>
    </Reveal>
  );
}

/** Oyunun adı: oyuncunun verdiği ad, yoksa sıra numarası ("Oyun III"). */
function gameName(game: GameSummary, number: number): string {
  return game.name ?? `Oyun ${roman(number)}`;
}

interface GameActions {
  numberOf: (game: GameSummary) => number;
  onRenamed: (game: GameSummary) => void;
  onDeleted: (gameId: string) => void;
}

function GameSection({
  title,
  games,
  actions,
}: {
  title: string;
  games: GameSummary[];
  actions: GameActions;
}) {
  return (
    <section className="section" aria-label={title}>
      <Reveal>
        <header className="section-head">
          <h2 className="section-title">{title}</h2>
          <span className="section-head__count">{games.length}</span>
        </header>
      </Reveal>
      <ul className="game-list">
        {games.map((game, index) => (
          <GameItem
            key={game.id}
            game={game}
            number={actions.numberOf(game)}
            delay={Math.min(index, 6) * 70}
            onRenamed={actions.onRenamed}
            onDeleted={actions.onDeleted}
          />
        ))}
      </ul>
    </section>
  );
}

type Mode = 'view' | 'rename' | 'delete';

interface GameItemProps {
  game: GameSummary;
  number: number;
  delay: number;
  onRenamed: (game: GameSummary) => void;
  onDeleted: (gameId: string) => void;
}

function GameItem({ game, number, delay, onRenamed, onDeleted }: GameItemProps) {
  const isFinished = game.status === 'finished';
  const name = gameName(game, number);
  const [mode, setMode] = useState<Mode>('view');
  const [draft, setDraft] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  function open(next: Mode) {
    setDraft(game.name ?? '');
    setError(null);
    setMode(next);
  }

  function close() {
    setError(null);
    setMode('view');
  }

  async function run(action: () => Promise<void>) {
    setBusy(true);
    setError(null);
    try {
      await action();
    } catch (err) {
      setError(toUserMessage(err));
    } finally {
      setBusy(false);
    }
  }

  function rename(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    void run(async () => {
      onRenamed(await api.renameGame(game.id, draft.trim() || null));
      setMode('view');
    });
  }

  function remove() {
    void run(async () => {
      await api.deleteGame(game.id);
      onDeleted(game.id);
    });
  }

  function cancelOnEscape(event: KeyboardEvent) {
    if (event.key === 'Escape' && !busy) close();
  }

  return (
    <Reveal as="li" className="game-card" delay={delay}>
      <span className="game-card__no">{roman(number)}</span>
      <div className="game-card__body">
        {mode === 'rename' ? (
          <form className="game-card__rename" onSubmit={rename} onKeyDown={cancelOnEscape}>
            <label className="visually-hidden" htmlFor={`game-name-${game.id}`}>
              {`${name} için yeni ad`}
            </label>
            <input
              id={`game-name-${game.id}`}
              className="input"
              value={draft}
              onChange={(event) => setDraft(event.target.value)}
              placeholder={`Oyun ${roman(number)}`}
              maxLength={GAME_NAME_MAX_LENGTH}
              disabled={busy}
              autoFocus
            />
            <Button type="submit" variant="secondary" loading={busy}>
              Kaydet
            </Button>
            <Button variant="ghost" onClick={close} disabled={busy}>
              Vazgeç
            </Button>
          </form>
        ) : (
          <div className="game-card__head">
            <h3>{name}</h3>
            <StatusBadge kind="game" status={game.status} />
          </div>
        )}
        <span className="game-card__date">
          {formatDate(game.created_at)} · {game.session_count} oturum
        </span>
        {!isFinished && (
          <ProgressBar
            value={game.completed_sessions}
            max={game.session_count}
            label={`${game.completed_sessions} / ${game.session_count} oturum tamamlandı`}
          />
        )}
        {mode === 'delete' && (
          <div className="game-card__confirm" role="group" aria-label={`${name} silinsin mi?`}>
            <p>Bu oyun ve münazara metinleri silinecek. Bu işlem geri alınamaz.</p>
            <div className="game-card__tools">
              <Button variant="danger" onClick={remove} loading={busy} data-track="game-delete">
                Oyunu sil
              </Button>
              <Button variant="ghost" onClick={close} disabled={busy}>
                Vazgeç
              </Button>
            </div>
          </div>
        )}
        {error && <Alert tone="error">{error}</Alert>}
        {mode === 'view' && (
          <div className="game-card__tools">
            <button
              type="button"
              className="game-card__tool"
              data-track="game-rename"
              onClick={() => open('rename')}
            >
              Adını değiştir<span className="visually-hidden">: {name}</span>
            </button>
            {!isFinished && (
              <button
                type="button"
                className="game-card__tool game-card__tool--danger"
                onClick={() => open('delete')}
              >
                Sil<span className="visually-hidden">: {name}</span>
              </button>
            )}
          </div>
        )}
      </div>
      {isFinished && (
        <span className="game-card__score">
          {game.final_score ?? '–'}
          <small>skor</small>
        </span>
      )}
      <Link
        to={isFinished ? `/games/${game.id}/results` : `/games/${game.id}`}
        className="btn btn--secondary"
        data-track={isFinished ? 'results-open' : undefined}
      >
        {isFinished ? 'Sonuçlar' : 'Devam et'}
      </Link>
    </Reveal>
  );
}
