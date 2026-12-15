import { useEffect, useRef, useState, type CSSProperties } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Alert } from '../../components/ui/Alert';
import { LogoMark } from '../../components/ui/KursuLogo';
import { Reveal, RevealTitle } from '../../components/ui/Reveal';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { toUserMessage } from '../../lib/errors';
import { api } from '../../services';
import { prefersReducedMotion } from '../debate/stage/useStage3D';

const RECOMMENDED_SESSIONS = 3;
const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'];
/** Başlat'tan sonra sahneye geçişin (perde) süresi; oturum girişi koyu zeminle devam eder. */
const CURTAIN_MS = 700;

/**
 * Yeni oyun ekranı. Oyuncu yalnızca oturum sayısını seçer; sistem her oturuma farklı bir
 * katalog konusu atar (contracts/openapi.yaml, POST /games). Taraf her oturumun başında seçilir.
 * Görünüm sitenin eskiz diliyle: gündem kâğıdı bandı, hap seçici, açık gündem listesi, altın düğme.
 * Düğme "Kürsüye çık" demez: o söz, oturum girişindeki düğmenin (SessionIntro).
 */
export function TopicSelectPage() {
  const navigate = useNavigate();
  const { data, error, loading, reload } = useAsync(
    () => Promise.all([api.getGameConfig(), api.listTopics()]),
    [],
  );
  const [config, topics] = data ?? [null, null];

  const [sessionCount, setSessionCount] = useState<number | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [curtain, setCurtain] = useState<CSSProperties | null>(null);
  const startRef = useRef<HTMLButtonElement>(null);
  const leaveTimer = useRef<number>();

  useEffect(() => () => window.clearTimeout(leaveTimer.current), []);

  useEffect(() => {
    if (config && sessionCount === null) {
      setSessionCount(Math.min(RECOMMENDED_SESSIONS, config.max_sessions));
    }
  }, [config, sessionCount]);

  async function handleCreate() {
    if (sessionCount === null) return;
    setSubmitting(true);
    setSubmitError(null);
    try {
      const game = await api.createGame({ session_count: sessionCount });
      const target = `/games/${game.id}`;
      if (prefersReducedMotion()) {
        navigate(target);
        return;
      }
      // Perde düğmeden açılır ve ekranı koyuya boyar; sahnenin girişi aynı koyu zeminden başlar.
      const box = startRef.current?.getBoundingClientRect();
      setCurtain({
        '--x': `${box ? box.left + box.width / 2 : window.innerWidth / 2}px`,
        '--y': `${box ? box.top + box.height / 2 : window.innerHeight / 2}px`,
      } as CSSProperties);
      leaveTimer.current = window.setTimeout(() => navigate(target), CURTAIN_MS);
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

  const rounds = config && sessionCount !== null ? sessionCount * config.rounds_per_session : null;

  return (
    <div className="page newgame">
      <section
        className="newgame__band bleed surface-dark chamber-band chamber-band--agenda"
        aria-labelledby="newgame-title"
      >
        <div className="newgame__head">
          <p className="eyebrow eyebrow--gold">Yeni oyun</p>
          <RevealTitle id="newgame-title" className="display" text="Kaç oturum oynamak istersiniz?" />
          <p className="lead">
            Her oturumda gündemden farklı bir konu gelir. Tarafınızı oturum başında seçersiniz.
          </p>
        </div>
      </section>

      <div className="newgame__body narrow">
        {loading && <LoadingState label="Oyun ayarları yükleniyor…" />}
        {error && <ErrorState message={error} onRetry={reload} />}

        {config && (
          <Reveal>
            <section className="newgame__count" aria-labelledby="count-title">
              <h2 id="count-title" className="newgame__label">
                Oturum sayısı
              </h2>
              <div className="count-pills" role="radiogroup" aria-labelledby="count-title">
                {options.map((n) => (
                  <button
                    key={n}
                    type="button"
                    role="radio"
                    aria-checked={sessionCount === n}
                    className={cx('count-pills__option', sessionCount === n && 'is-selected')}
                    onClick={() => setSessionCount(n)}
                    disabled={submitting}
                  >
                    {n}
                    {n === RECOMMENDED_SESSIONS && (
                      <span className="count-pills__tag">Önerilen</span>
                    )}
                  </button>
                ))}
              </div>
              {sessionCount !== null && (
                <>
                  <SessionPath count={sessionCount} rounds={config.rounds_per_session} />
                  <p className="newgame__summary" aria-live="polite">
                    {sessionCount} farklı konu · {rounds} argüman · argüman başına en fazla{' '}
                    {config.max_turn_length} karakter
                  </p>
                </>
              )}
            </section>
          </Reveal>
        )}

        {topics && (
          <Reveal delay={120}>
            <section className="agenda" aria-labelledby="agenda-title">
              <div className="agenda__head">
                <h2 id="agenda-title" className="newgame__label">
                  Gündemdeki konular
                </h2>
                <span className="muted">{topics.length} konu · oturumlara rastgele atanır</span>
              </div>
              <ol className="agenda__list">
                {topics.map((topic, index) => (
                  <li key={topic.id}>
                    <details className="agenda__item">
                      <summary>
                        <span className="agenda__no">{ROMAN[index] ?? index + 1}</span>
                        <span className="agenda__text">
                          <span className="agenda__title">{topic.title}</span>
                          <span className="agenda__motion">{topic.motion}</span>
                        </span>
                      </summary>
                      <dl className="agenda__positions">
                        <div>
                          <dt>Lehinde</dt>
                          <dd>{topic.positions.for}</dd>
                        </div>
                        <div>
                          <dt>Aleyhinde</dt>
                          <dd>{topic.positions.against}</dd>
                        </div>
                      </dl>
                    </details>
                  </li>
                ))}
              </ol>
            </section>
          </Reveal>
        )}

        {submitError && <Alert tone="error">{submitError}</Alert>}

        {config && (
          <div className="newgame__actions">
            <button
              ref={startRef}
              type="button"
              className="stage-cta"
              onClick={handleCreate}
              disabled={sessionCount === null || submitting || !!curtain}
              aria-busy={submitting}
            >
              {submitting ? 'Oyun hazırlanıyor…' : 'Oyunu başlat'}
              <span className="stage-cta__meta">
                {sessionCount} oturum
              </span>
            </button>
            <Link to="/" className="newgame__cancel">
              Vazgeç
            </Link>
          </div>
        )}
      </div>

      {curtain && (
        <div className="newgame__curtain" style={curtain} role="status">
          <LogoMark className="newgame__curtain-mark" motion="loop" />
          <span>Gündem hazırlanıyor…</span>
        </div>
      )}
    </div>
  );
}

/**
 * Seçilen oyunun yolu: oturumlar sırayla, sonunda nihai skor. Sayı değiştikçe duraklar eklenir
 * ya da çıkar; oyun ekranındaki ilerleme şeridiyle aynı dil.
 */
function SessionPath({ count, rounds }: { count: number; rounds: number }) {
  return (
    <ol className="session-path" aria-label={`${count} oturum, ardından nihai skor`}>
      {Array.from({ length: count }, (_, i) => (
        <li key={i} className="session-path__stop" style={{ '--i': i } as CSSProperties}>
          <span className="session-path__dot" aria-hidden="true">
            {ROMAN[i] ?? i + 1}
          </span>
          <span className="session-path__label">{i + 1}. oturum</span>
          <span className="session-path__meta">{rounds} tur · konu çekilir</span>
        </li>
      ))}
      <li className="session-path__stop session-path__stop--end">
        <span className="session-path__dot" aria-hidden="true" />
        <span className="session-path__label">Nihai skor</span>
        <span className="session-path__meta">sıralamaya girer</span>
      </li>
    </ol>
  );
}
