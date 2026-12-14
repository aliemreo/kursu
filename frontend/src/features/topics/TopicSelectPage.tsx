import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { RevealTitle } from '../../components/ui/Reveal';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { toUserMessage } from '../../lib/errors';
import { api } from '../../services';
import type { Topic } from '../../types/api';

const RECOMMENDED_SESSIONS = 3;
const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'];

type Mode = 'random' | 'choose';

const MODES: { id: Mode; title: string; hint: string }[] = [
  {
    id: 'random',
    title: 'Rastgele',
    hint: 'Oturum sayısını seçin; en az oynadığınız konular önce gelir.',
  },
  {
    id: 'choose',
    title: 'Kendim seçeyim',
    hint: 'Tartışmak istediğiniz konuları seçin; seçim sıranız oturum sırasıdır.',
  },
];

function roman(index: number): string {
  return ROMAN[index] ?? String(index + 1);
}

function TopicCardBody({ topic, no }: { topic: Topic; no: string }) {
  return (
    <>
      <span className="topic-card__no">{no}</span>
      <span className="topic-card__title">{topic.title}</span>
      <span className="topic-card__summary">{topic.motion}</span>
      <span className="topic-card__positions">
        <span>
          <strong>Lehinde:</strong> {topic.positions.for}
        </span>
        <span>
          <strong>Aleyhinde:</strong> {topic.positions.against}
        </span>
      </span>
    </>
  );
}

/**
 * Yeni oyun ekranı. Oyuncu ya oturum sayısını seçer ve sistem en az oynadığı konuları atar, ya da
 * konuları kendisi seçer; seçim sırası oturum sırasıdır (contracts/openapi.yaml 0.8.0, POST /games).
 * Taraf her oturumun başında seçilir.
 */
export function TopicSelectPage() {
  const navigate = useNavigate();
  const { data, error, loading, reload } = useAsync(
    () => Promise.all([api.getGameConfig(), api.listTopics()]),
    [],
  );
  const [config, topics] = data ?? [null, null];

  const [mode, setMode] = useState<Mode>('random');
  const [sessionCount, setSessionCount] = useState<number | null>(null);
  const [chosen, setChosen] = useState<string[]>([]);
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState<string | null>(null);

  useEffect(() => {
    if (config && sessionCount === null) {
      setSessionCount(Math.min(RECOMMENDED_SESSIONS, config.max_sessions));
    }
  }, [config, sessionCount]);

  const count = mode === 'choose' ? chosen.length : sessionCount;
  const full = config !== null && chosen.length >= config.max_sessions;
  const ready =
    config !== null && count !== null && count >= config.min_sessions && count <= config.max_sessions;

  function toggleTopic(id: string) {
    setChosen((current) =>
      current.includes(id) ? current.filter((t) => t !== id) : full ? current : [...current, id],
    );
  }

  async function handleCreate() {
    if (!ready || count === null) return;
    setSubmitting(true);
    setSubmitError(null);
    try {
      const game = await api.createGame(
        mode === 'choose' ? { session_count: count, topic_ids: chosen } : { session_count: count },
      );
      navigate(`/games/${game.id}`);
    } catch (err) {
      setSubmitError(toUserMessage(err));
      setSubmitting(false);
    }
  }

  const options = config
    ? Array.from(
        { length: config.max_sessions - config.min_sessions + 1 },
        (_, i) => config.min_sessions + i,
      )
    : [];

  return (
    <div className="stack-lg narrow">
      <header className="page-header">
        <p className="eyebrow">Yeni oyun</p>
        <RevealTitle className="display display--ink" text="Hangi konuları tartışmak istersiniz?" />
        <p className="lead lead--ink">
          Her oturumda katalogdan farklı bir konu tartışılır. Konuları kendiniz seçebilir ya da
          seçimi bize bırakabilirsiniz. Tarafınızı oturum başında seçersiniz.
        </p>
      </header>

      {loading && <LoadingState label="Oyun ayarları yükleniyor…" />}
      {error && <ErrorState message={error} onRetry={reload} />}

      {config && (
        <section className="card stack" aria-labelledby="mode-title">
          <h2 id="mode-title" className="section-title">
            Konular nasıl seçilsin?
          </h2>
          <div className="mode-picker" role="radiogroup" aria-labelledby="mode-title">
            {MODES.map((option) => (
              <button
                key={option.id}
                type="button"
                role="radio"
                aria-checked={mode === option.id}
                className={cx(
                  'mode-picker__option',
                  mode === option.id && 'mode-picker__option--selected',
                )}
                onClick={() => setMode(option.id)}
                disabled={submitting}
              >
                <span className="mode-picker__title">{option.title}</span>
                <span className="mode-picker__hint">{option.hint}</span>
              </button>
            ))}
          </div>

          {mode === 'random' && (
            <>
              <h3 id="count-title" className="section-title">
                Oturum sayısı
              </h3>
              <div className="count-picker" role="radiogroup" aria-labelledby="count-title">
                {options.map((n) => (
                  <button
                    key={n}
                    type="button"
                    role="radio"
                    aria-checked={sessionCount === n}
                    className={cx(
                      'count-picker__option',
                      sessionCount === n && 'count-picker__option--selected',
                    )}
                    onClick={() => setSessionCount(n)}
                    disabled={submitting}
                  >
                    <span className="count-picker__value">{n}</span>
                    {n === RECOMMENDED_SESSIONS && (
                      <span className="count-picker__tag">Önerilen</span>
                    )}
                  </button>
                ))}
              </div>
            </>
          )}

          {mode === 'choose' && (
            <p className="muted" aria-live="polite">
              {chosen.length === 0
                ? `Aşağıdan en az ${config.min_sessions}, en fazla ${config.max_sessions} konu seçin.`
                : `${chosen.length} konu seçildi${full ? ' · en fazla bu kadar seçebilirsiniz' : ''}.`}
            </p>
          )}

          {count !== null && count > 0 && (
            <ul className="summary-list" aria-label="Oyun özeti">
              <li>
                <strong>{count}</strong> farklı konu
              </li>
              <li>
                <strong>{count * config.rounds_per_session}</strong> argüman yazacaksınız
              </li>
              <li>
                Argüman başına en fazla <strong>{config.max_turn_length}</strong> karakter
              </li>
            </ul>
          )}
        </section>
      )}

      {topics && mode === 'choose' && (
        <section className="card stack" aria-labelledby="topics-title">
          <h2 id="topics-title" className="section-title">
            Konu kataloğu <span className="muted">· {topics.length} konu</span>
          </h2>
          <div className="topic-grid">
            {topics.map((topic, index) => {
              const order = chosen.indexOf(topic.id);
              const selected = order >= 0;
              return (
                <button
                  key={topic.id}
                  type="button"
                  aria-pressed={selected}
                  className={cx(
                    'topic-card',
                    'topic-card--selectable',
                    selected && 'topic-card--selected',
                  )}
                  onClick={() => toggleTopic(topic.id)}
                  disabled={submitting || (!selected && full)}
                >
                  <TopicCardBody topic={topic} no={selected ? `${order + 1}. oturum` : roman(index)} />
                </button>
              );
            })}
          </div>
        </section>
      )}

      {topics && mode === 'random' && (
        <details className="card disclosure">
          <summary>
            <span>Konu kataloğu</span>
            <span className="muted">{topics.length} konu · en az oynadıklarınız önce gelir</span>
          </summary>
          <div className="topic-grid">
            {topics.map((topic, index) => (
              <article key={topic.id} className="topic-card topic-card--static">
                <TopicCardBody topic={topic} no={roman(index)} />
              </article>
            ))}
          </div>
        </details>
      )}

      {submitError && <Alert tone="error">{submitError}</Alert>}

      {config && (
        <div className="action-bar">
          <Link to="/" className="btn btn--ghost">
            Vazgeç
          </Link>
          <Button className="btn--lg" onClick={handleCreate} disabled={!ready} loading={submitting}>
            {ready ? `${count} oturumlu oyunu başlat` : 'Konu seçin'}
          </Button>
        </div>
      )}
    </div>
  );
}
