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
import type { Topic } from '../../types/api';
import { prefersReducedMotion } from '../debate/stage/useStage3D';
import { PageHint } from '../onboarding/PageHint';

const RECOMMENDED_SESSIONS = 3;
const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X'];
/** Başlat'tan sonra sahneye geçişin (perde) süresi; oturum girişi koyu zeminle devam eder. */
const CURTAIN_MS = 700;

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

/**
 * Yeni oyun ekranı. Oyuncu ya oturum sayısını seçer ve sistem en az oynadığı konuları atar, ya da
 * konuları kendisi seçer; seçim sırası oturum sırasıdır (contracts/openapi.yaml 0.8.0, POST /games).
 * Taraf her oturumun başında seçilir.
 * Görünüm sitenin eskiz diliyle: gündem kâğıdı bandı, hap seçiciler, açık gündem listesi (seçim
 * modunda satırlar seçilebilir), oyunun yolu ve sahneye açılan perde.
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
  const [curtain, setCurtain] = useState<CSSProperties | null>(null);
  const startRef = useRef<HTMLButtonElement>(null);
  const leaveTimer = useRef<number>();

  useEffect(() => () => window.clearTimeout(leaveTimer.current), []);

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
  const chosenTopics = chosen
    .map((id) => topics?.find((t) => t.id === id))
    .filter((t): t is Topic => Boolean(t));

  return (
    <div className="page newgame">
      <section
        className="newgame__band bleed surface-dark chamber-band chamber-band--agenda"
        aria-labelledby="newgame-title"
      >
        <div className="newgame__head">
          <p className="eyebrow eyebrow--gold">Yeni oyun</p>
          <RevealTitle
            id="newgame-title"
            className="display"
            text="Hangi konuları tartışmak istersiniz?"
          />
          <p className="lead">
            Her oturumda gündemden farklı bir konu tartışılır. Konuları kendiniz seçebilir ya da
            seçimi bize bırakabilirsiniz. Tarafınızı oturum başında seçersiniz.
          </p>
        </div>
      </section>

      <div className="newgame__body narrow">
        <PageHint id="hint-new-game" />
        {loading && <LoadingState label="Oyun ayarları yükleniyor…" />}
        {error && <ErrorState message={error} onRetry={reload} />}

        {config && (
          <Reveal>
            <section className="newgame__count" aria-labelledby="mode-title">
              <h2 id="mode-title" className="newgame__label">
                Konular nasıl seçilsin?
              </h2>
              <div className="mode-pills" role="radiogroup" aria-labelledby="mode-title">
                {MODES.map((option) => (
                  <button
                    key={option.id}
                    type="button"
                    role="radio"
                    aria-checked={mode === option.id}
                    className={cx('mode-pills__option', mode === option.id && 'is-selected')}
                    data-track={option.id === 'random' ? 'topics-random' : 'topics-choose'}
                    onClick={() => setMode(option.id)}
                    disabled={submitting}
                  >
                    <span className="mode-pills__title">{option.title}</span>
                    <span className="mode-pills__hint">{option.hint}</span>
                  </button>
                ))}
              </div>

              {mode === 'random' && (
                <>
                  <h3 id="count-title" className="newgame__label newgame__label--sub">
                    Oturum sayısı
                  </h3>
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
                </>
              )}

              {mode === 'choose' && (
                <p className="newgame__hint" aria-live="polite">
                  {chosen.length === 0
                    ? `Aşağıdaki gündemden en az ${config.min_sessions}, en fazla ${config.max_sessions} konu seçin.`
                    : `${chosen.length} konu seçildi${full ? ' · en fazla bu kadar seçebilirsiniz' : ''}.`}
                </p>
              )}

              {count !== null && count > 0 && (
                <>
                  <SessionPath
                    count={count}
                    rounds={config.rounds_per_session}
                    titles={mode === 'choose' ? chosenTopics.map((t) => t.title) : undefined}
                  />
                  <p className="newgame__summary" aria-live="polite">
                    {count} farklı konu · {count * config.rounds_per_session} argüman · argüman
                    başına en fazla {config.max_turn_length} karakter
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
                <span className="muted">
                  {topics.length} konu ·{' '}
                  {mode === 'choose'
                    ? 'seçim sıranız oturum sırasıdır'
                    : 'en az oynadıklarınız önce gelir'}
                </span>
              </div>
              <ol className="agenda__list">
                {topics.map((topic, index) => (
                  <AgendaItem
                    key={topic.id}
                    topic={topic}
                    no={roman(index)}
                    order={mode === 'choose' ? chosen.indexOf(topic.id) : null}
                    disabled={submitting || (full && !chosen.includes(topic.id))}
                    onToggle={() => toggleTopic(topic.id)}
                  />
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
              data-track="game-start"
              onClick={handleCreate}
              disabled={!ready || submitting || !!curtain}
              aria-busy={submitting}
            >
              {submitting
                ? 'Oyun hazırlanıyor…'
                : ready
                  ? `${count} oturumlu oyunu başlat`
                  : 'Konu seçin'}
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
 * Gündemdeki bir konu: numara, başlık ve önerge. Satıra tıklamak iki tarafın tezlerini açar ya da
 * kapatır (sağdaki ok bunu gösterir); konuyu oturuma ekleyen, seçim modunda sağdaki ayrı "Seç"
 * düğmesidir ve seçilince oturum sırasını yazar. Okumak için tıklamak hiçbir şeyi seçmez.
 */
function AgendaItem({
  topic,
  no,
  order,
  disabled,
  onToggle,
}: {
  topic: Topic;
  no: string;
  order: number | null;
  disabled: boolean;
  onToggle: () => void;
}) {
  const [open, setOpen] = useState(false);
  const positionsId = `agenda-positions-${topic.id}`;
  const selectable = order !== null;
  const selected = selectable && order >= 0;

  return (
    <li className={cx('agenda__item', selected && 'is-selected')}>
      <div className="agenda__row">
        <button
          type="button"
          className="agenda__lead agenda__toggle"
          aria-expanded={open}
          aria-controls={positionsId}
          onClick={() => setOpen((v) => !v)}
        >
          <span className="agenda__no">{no}</span>
          <span className="agenda__text">
            <span className="agenda__title">{topic.title}</span>
            <span className="agenda__motion">{topic.motion}</span>
          </span>
          <span className="agenda__chevron" aria-hidden="true" />
        </button>
        {selectable && (
          <button
            type="button"
            className="agenda__pick"
            aria-pressed={selected}
            // Görünen metni de içerir; ekran okuyucu hangi konunun düğmesi olduğunu duyar.
            aria-label={`${topic.title}: ${selected ? `${order + 1}. oturum` : 'Seç'}`}
            onClick={onToggle}
            disabled={disabled}
          >
            {selected ? (
              <>
                <span aria-hidden="true">✓ </span>
                {order + 1}. oturum
              </>
            ) : (
              'Seç'
            )}
          </button>
        )}
      </div>
      <dl id={positionsId} className="agenda__positions" hidden={!open}>
        <div>
          <dt>Lehinde</dt>
          <dd>{topic.positions.for}</dd>
        </div>
        <div>
          <dt>Aleyhinde</dt>
          <dd>{topic.positions.against}</dd>
        </div>
      </dl>
    </li>
  );
}

/**
 * Seçilen oyunun yolu: oturumlar sırayla, sonunda nihai skor. Sayı değiştikçe duraklar eklenir
 * ya da çıkar; seçim modunda durakta seçilen konunun adı yazar. Oyun ekranındaki ilerleme
 * şeridiyle aynı dil.
 */
function SessionPath({
  count,
  rounds,
  titles,
}: {
  count: number;
  rounds: number;
  titles?: string[];
}) {
  return (
    <ol className="session-path" aria-label={`${count} oturum, ardından nihai skor`}>
      {Array.from({ length: count }, (_, i) => (
        <li key={i} className="session-path__stop" style={{ '--i': i } as CSSProperties}>
          <span className="session-path__dot" aria-hidden="true">
            {roman(i)}
          </span>
          <span className="session-path__label">{i + 1}. oturum</span>
          <span className="session-path__meta">
            {titles?.[i] ?? `${rounds} tur · en az oynanan konu`}
          </span>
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
