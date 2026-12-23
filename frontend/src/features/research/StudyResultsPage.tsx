import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { EmptyState } from '../../components/ui/EmptyState';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { isApiError, toUserMessage } from '../../lib/errors';
import { SIDE_LABELS, opposite } from '../../lib/labels';
import {
  PARLIAMENT_SIDE_LABELS,
  TRANSPARENCY_LINE,
  longDate,
  parseStudyQuery,
  speechIdOf,
  studyUrl,
  toSearchParams,
  type SpeechSource,
  type StudyQuery,
} from '../../lib/research';
import { api } from '../../services';
import type {
  GameTopicResearch,
  ParliamentSide,
  ResearchOverview,
  ResearchResults,
} from '../../types/api';
import { AnswerPanel } from './AnswerPanel';
import { HitCard, HitSkeleton } from './HitCard';
import { useEvidenceCards, useResearchOverview } from './hooks';
import { SpeechDrawer } from './SpeechDrawer';
import { StudyNotes } from './StudyNotes';
import { StudySearchForm } from './StudySearchForm';

const PER_SIDE = 5;
const MORE_PER_SIDE = 10;
const ALL_TOPICS: readonly string[] = [
  'agriculture', 'civil_rights', 'culture', 'defense', 'domestic_commerce', 'education', 'energy',
  'environment', 'foreign_trade', 'government_operations', 'health', 'housing', 'immigration',
  'international_affairs', 'labor', 'law_and_crime', 'macroeconomics', 'public_lands',
  'social_welfare', 'technology', 'transportation',
];

type SearchState =
  | { status: 'loading' }
  | { status: 'done'; data: ResearchResults }
  | { status: 'unavailable' }
  | { status: 'error'; message: string };

/** Arama sonuçları: iktidar ve muhalefet yan yana, her taraftan aynı sayıda. */
export function StudyResultsPage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const { overview } = useResearchOverview();
  const query = useMemo(() => parseStudyQuery(params, ALL_TOPICS), [params]);
  const key = params.toString();
  const [perSide, setPerSide] = useState(PER_SIDE);
  const [state, setState] = useState<SearchState>({ status: 'loading' });
  const [attempt, setAttempt] = useState(0);
  const [open, setOpen] = useState<SpeechSource | null>(null);
  const opener = useRef<HTMLButtonElement | null>(null);
  const cards = useEvidenceCards();
  const labels = useMemo(() => new Map(overview?.topics.map((t) => [t.id, t.label])), [overview]);

  useEffect(() => setPerSide(PER_SIDE), [key]);

  useEffect(() => {
    if (query.q.length < 3) return;
    let active = true;
    setState({ status: 'loading' });
    api.searchResearch(toSearchParams(query, perSide)).then(
      (data) => active && setState({ status: 'done', data }),
      (err: unknown) => {
        if (!active) return;
        setState(
          isApiError(err, 'RESEARCH_UNAVAILABLE') || (isApiError(err) && err.status === 0)
            ? { status: 'unavailable' }
            : { status: 'error', message: toUserMessage(err) },
        );
      },
    );
    return () => {
      active = false;
    };
    // query, key'den türetilir.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key, perSide, attempt]);

  const update = (change: Partial<StudyQuery>) => navigate(studyUrl({ ...query, ...change }));
  const sides: ParliamentSide[] = query.side ? [query.side] : ['government', 'opposition'];
  const filtered = Boolean(query.topic || query.side || query.from || query.to);
  const gameTopic = overview?.game_topics.find((t) => t.topic_id === query.gameTopic);

  // Oyundan gelen bağlantı yalnızca oyun konusunu taşır; arama konunun hazır ayarından gelir.
  const preset = !query.q && query.gameTopic ? gameTopic : undefined;
  useEffect(() => {
    if (preset) {
      navigate(studyUrl({ ...query, q: preset.queries[0], topic: preset.research_topic }), { replace: true });
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [preset]);

  function closeDrawer() {
    setOpen(null);
    opener.current?.focus();
  }

  if (query.q.length < 3 && query.gameTopic && !overview) {
    return (
      <div className="page study">
        <LoadingState label="Hazırlık açılıyor…" />
      </div>
    );
  }

  if (query.q.length < 3) {
    return (
      <div className="page study">
        <section className="study-bar bleed surface-dark chamber-band chamber-band--record">
          <div className="container">
            <StudySearchForm autoFocus examples={overview?.examples.slice(0, 3)} />
          </div>
        </section>
        <StudyNotes />
      </div>
    );
  }

  return (
    <div className={cx('page study study--results', query.gameId && 'study--from-game')}>
      <section className="study-bar bleed surface-dark chamber-band chamber-band--record" aria-label="Arama">
        <div className="container study-bar__inner">
          <Link to="/calisma" className="eyebrow eyebrow--gold study-bar__home">
            Çalışma Salonu
          </Link>
          <StudySearchForm initial={query.q} base={{ ...query }} />
          <Link to="/calisma/kartlar" className="pill-btn pill-btn--on-dark" data-track="study-open-cards">
            Kartlarım{cards.cards.length > 0 && ` (${cards.cards.length})`}
          </Link>
        </div>
      </section>

      <h1 className="study-question">{query.q}</h1>

      {query.gameTopic && gameTopic && (
        <GamePrep
          topic={gameTopic}
          thesis={query.thesis}
          onOpenSource={(source, button) => {
            opener.current = button;
            setOpen(source);
          }}
        />
      )}

      {query.gameId && (
        // Sayfanın neresinde olursa olsun oyuna tek tıkla dönülsün: köşede sabit durur.
        <Link to={`/games/${query.gameId}`} className="stage-cta stage-cta--sm study-return">
          <span aria-hidden="true">←</span> Oyuna dön
        </Link>
      )}

      <Filters query={query} overview={overview} onChange={update} />

      <AnswerPanel
        query={query}
        queryKey={key}
        onOpenSource={(hit, button) => {
          opener.current = button;
          setOpen(hit);
        }}
      />

      <section className="study-results" aria-labelledby="results-title" aria-busy={state.status === 'loading'}>
        <header className="study-results__head">
          <h2 id="results-title" className="study-results__title">
            Bulunan konuşmalar
          </h2>
          <p className="muted" role="status">
            {state.status === 'loading' && 'Tutanaklarda aranıyor… (1–5 sn)'}
            {state.status === 'done' && summary(state.data, sides)}
          </p>
        </header>

        {state.status === 'unavailable' && (
          <Alert tone="warning" title="Meclis arşivi şu anda kapalı">
            <p>
              Arama servisine ulaşılamadı. Biraz sonra tekrar deneyin; kayıtlı kartlarınız yerinde
              duruyor.
            </p>
            <div className="row" style={{ marginTop: 10 }}>
              <Button variant="secondary" onClick={() => setAttempt((n) => n + 1)}>
                Tekrar dene
              </Button>
              <Link to="/calisma/kartlar" className="btn btn--ghost">
                Kartlarıma git
              </Link>
            </div>
          </Alert>
        )}
        {state.status === 'error' && (
          <ErrorState message={state.message} onRetry={() => setAttempt((n) => n + 1)} />
        )}

        {state.status === 'done' && state.data.results.length === 0 ? (
          <EmptyState
            title="Bu arama için kayıt bulunamadı"
            description={
              filtered
                ? 'Filtreler sonuçları daraltıyor olabilir. Tarih aralığını genişletin veya konuyu kaldırın.'
                : 'Farklı kelimelerle deneyin; örneğin kurum, yasa ya da yıl adı ekleyin.'
            }
            action={
              filtered ? (
                <Button
                  variant="secondary"
                  onClick={() => update({ topic: undefined, side: undefined, from: undefined, to: undefined })}
                >
                  Filtreleri temizle
                </Button>
              ) : undefined
            }
          />
        ) : (
          (state.status === 'loading' || state.status === 'done') && (
            <div className={`study-columns study-columns--${sides.length}`}>
              {sides.map((side) => {
                const hits =
                  state.status === 'done' ? state.data.results.filter((h) => h.side === side) : null;
                return (
                  <section key={side} className={`study-column study-column--${side}`} aria-labelledby={`col-${side}`}>
                    <h2 id={`col-${side}`} className="study-column__title">
                      {PARLIAMENT_SIDE_LABELS[side]}
                      {hits && <span className="section-head__count">{hits.length}</span>}
                    </h2>
                    {!hits && Array.from({ length: 3 }, (_, i) => <HitSkeleton key={i} />)}
                    {hits?.length === 0 && (
                      <p className="study-column__empty">Bu taraftan eşleşen konuşma bulunamadı.</p>
                    )}
                    {hits?.map((hit) => (
                      <HitCard
                        key={hit.passage_id}
                        hit={hit}
                        query={query.q}
                        topicLabel={hit.topic ? labels.get(hit.topic) : undefined}
                        saved={cards.isSaved(hit.passage_id)}
                        onSave={() => cards.save(hit, query.q)}
                        onOpen={(button) => {
                          opener.current = button;
                          setOpen(hit);
                        }}
                      />
                    ))}
                  </section>
                );
              })}
            </div>
          )
        )}

        {state.status === 'done' && state.data.results.length > 0 && (
          <div className="study-results__foot">
            <p className="study-transparency">{TRANSPARENCY_LINE}</p>
            {perSide < MORE_PER_SIDE &&
              sides.some((s) => state.data.results.filter((h) => h.side === s).length >= perSide) && (
                <Button variant="secondary" onClick={() => setPerSide(MORE_PER_SIDE)}>
                  Her taraftan daha fazla göster
                </Button>
              )}
          </div>
        )}
      </section>

      <StudyNotes />

      {open && (
        <SpeechDrawer
          hit={open}
          query={query.q}
          topicLabel={open.topic ? labels.get(open.topic) : undefined}
          onClose={closeDrawer}
        />
      )}
    </div>
  );
}

function summary(data: ResearchResults, sides: ParliamentSide[]): string {
  const counts = sides.map(
    (side) => `${PARLIAMENT_SIDE_LABELS[side]} ${data.results.filter((h) => h.side === side).length}`,
  );
  return `${data.results.length} konuşma · ${counts.join(' · ')}`;
}

/* ---------- Filtreler ---------- */

/**
 * TBMM yasama dönemleri (açılış tarihleriyle); kayıt kapsamına göre kırpılır. Tutanaklar dönem
 * dönem okunduğu için gün seçmekten daha anlamlı bir süzgeç.
 */
const TERMS = [
  { label: '24. Dönem', from: '2011-06-28', to: '2015-06-22' },
  { label: '25. Dönem', from: '2015-06-23', to: '2015-11-16' },
  { label: '26. Dönem', from: '2015-11-17', to: '2018-07-06' },
  { label: '27. Dönem', from: '2018-07-07', to: '2023-04-30' },
];

const SIDE_OPTIONS: { value: ParliamentSide | undefined; label: string }[] = [
  { value: undefined, label: 'Her ikisi' },
  { value: 'government', label: 'İktidar' },
  { value: 'opposition', label: 'Muhalefet' },
  { value: 'other', label: 'Diğer' },
];

const yearOf = (date: string) => Number(date.slice(0, 4));
const clampDate = (date: string, min: string, max: string) =>
  date < min ? min : date > max ? max : date;

function Filters({
  query,
  overview,
  onChange,
}: {
  query: StudyQuery;
  overview: ResearchOverview | null;
  onChange: (change: Partial<StudyQuery>) => void;
}) {
  const min = overview?.coverage.date_from ?? '2011-06-28';
  const max = overview?.coverage.date_to ?? '2022-11-17';
  const years = Array.from({ length: yearOf(max) - yearOf(min) + 1 }, (_, i) => yearOf(min) + i);
  const terms = TERMS.map((t) => ({ ...t, from: clampDate(t.from, min, max), to: clampDate(t.to, min, max) }));
  const activeTerm = terms.find((t) => t.from === query.from && t.to === query.to);
  const fromYear = query.from ? yearOf(query.from) : yearOf(min);
  const toYear = query.to ? yearOf(query.to) : yearOf(max);
  const active = [query.topic, query.side, query.from || query.to].filter(Boolean).length;

  function setYears(from: number, to: number) {
    const [a, b] = from <= to ? [from, to] : [to, from];
    const start = clampDate(`${a}-01-01`, min, max);
    const end = clampDate(`${b}-12-31`, min, max);
    onChange({ from: start === min ? undefined : start, to: end === max ? undefined : end });
  }

  return (
    <form className="study-filters" aria-label="Filtreler" onSubmit={(e) => e.preventDefault()}>
      <div className="study-filter">
        <label className="study-filter__label" htmlFor="filter-topic">
          Konu
        </label>
        <select
          id="filter-topic"
          className="pill-select"
          value={query.topic ?? ''}
          onChange={(e) => onChange({ topic: (e.target.value || undefined) as StudyQuery['topic'] })}
        >
          <option value="">Tüm konular</option>
          {overview?.topics.map((t) => (
            <option key={t.id} value={t.id}>
              {t.label}
            </option>
          ))}
        </select>
      </div>

      <div className="study-filter" role="group" aria-labelledby="filter-side">
        <span id="filter-side" className="study-filter__label">
          Taraf
        </span>
        <div className="seg-pills">
          {SIDE_OPTIONS.map((option) => (
            <button
              key={option.label}
              type="button"
              className="seg-pills__option"
              aria-pressed={query.side === option.value}
              onClick={() => onChange({ side: option.value })}
            >
              {option.label}
            </button>
          ))}
        </div>
      </div>

      <div className="study-filter study-filter--wide" role="group" aria-labelledby="filter-term">
        <span id="filter-term" className="study-filter__label">
          Dönem
        </span>
        <div className="study-filter__period">
          <div className="seg-pills seg-pills--wrap">
            <button
              type="button"
              className="seg-pills__option"
              aria-pressed={!query.from && !query.to}
              onClick={() => onChange({ from: undefined, to: undefined })}
            >
              Tümü
            </button>
            {terms.map((term) => (
              <button
                key={term.label}
                type="button"
                className="seg-pills__option"
                aria-pressed={activeTerm?.label === term.label}
                title={`${longDate(term.from)} – ${longDate(term.to)}`}
                onClick={() => onChange({ from: term.from, to: term.to })}
              >
                {term.label}
                <small>
                  {yearOf(term.from) === yearOf(term.to)
                    ? yearOf(term.from)
                    : `${yearOf(term.from)}–${String(yearOf(term.to)).slice(2)}`}
                </small>
              </button>
            ))}
          </div>
          <div className="study-filter__years">
            <span aria-hidden="true">ya da</span>
            <select
              className="pill-select pill-select--sm"
              aria-label="Başlangıç yılı"
              value={fromYear}
              onChange={(e) => setYears(Number(e.target.value), toYear)}
            >
              {years.map((y) => (
                <option key={y} value={y}>
                  {y}
                </option>
              ))}
            </select>
            <span aria-hidden="true">–</span>
            <select
              className="pill-select pill-select--sm"
              aria-label="Bitiş yılı"
              value={toYear}
              onChange={(e) => setYears(fromYear, Number(e.target.value))}
            >
              {years.map((y) => (
                <option key={y} value={y}>
                  {y}
                </option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {active > 0 && (
        <p className="study-filters__active" aria-live="polite">
          {active} filtre açık
          {(query.from || query.to) && !activeTerm && (
            <> · {longDate(query.from ?? min)} – {longDate(query.to ?? max)}</>
          )}
          <button
            type="button"
            className="study-filters__clear"
            onClick={() => onChange({ topic: undefined, side: undefined, from: undefined, to: undefined })}
          >
            Temizle
          </button>
        </p>
      )}
    </form>
  );
}

/* ---------- Oyundan gelen oyuncu için seçilmiş alıntılar ---------- */

function GamePrep({
  topic,
  thesis,
  onOpenSource,
}: {
  topic: GameTopicResearch;
  thesis?: 'for' | 'against';
  onOpenSource: (source: SpeechSource, opener: HTMLButtonElement) => void;
}) {
  const { data: topics } = useAsync(() => api.listTopics(), []);
  const gameTopic = topics?.find((t) => t.id === topic.topic_id);
  const columns: { position: 'for' | 'against'; title: string }[] = thesis
    ? [
        { position: thesis, title: 'Tezini destekleyen' },
        { position: opposite(thesis), title: 'Rakibin kullanabileceği' },
      ]
    : [
        { position: 'for', title: SIDE_LABELS.for },
        { position: 'against', title: SIDE_LABELS.against },
      ];

  return (
    <section className="study-prep" aria-labelledby="prep-title">
      <header className="study-prep__head">
        <div>
          <p className="eyebrow">Oyundan geldiniz · {topic.title}</p>
          <h2 id="prep-title">
            {thesis && gameTopic
              ? `Tezin (${SIDE_LABELS[thesis]}): ${gameTopic.positions[thesis]}`
              : gameTopic?.motion ?? topic.title}
          </h2>
          <p className="muted">
            Oyunun bu konu için seçtiği alıntılar; konuşmacılar yalnızca rolüyle gösterilir. Aşağıda
            aynı konunun Meclis’teki geniş kaydı var.
          </p>
        </div>
      </header>
      <div className="study-prep__columns">
        {columns.map((column) => (
          <div key={column.position} className="study-prep__column">
            <h3>{column.title}</h3>
            <ul>
              {topic.excerpts
                .filter((e) => e.position === column.position)
                .map((e) => (
                  <li key={e.speech_id}>
                    <blockquote>«{e.excerpt}»</blockquote>
                    <p className="muted">
                      {e.speaker} · {e.date && longDate(e.date)} · <code>{e.speech_id}</code>
                    </p>
                    {/* Konuşmanın tamamı ve kaydı (konuşmacısıyla) yan panelde: alıntı doğrulanabilir. */}
                    <button
                      type="button"
                      className="hit__more"
                      onClick={(event) =>
                        onOpenSource(
                          {
                            speech_id: speechIdOf(e.speech_id),
                            para_ids: [e.speech_id],
                            speaker: e.speaker === 'Bakan' ? 'Bakan' : 'Milletvekili',
                            date: e.date ?? undefined,
                            // Konu verilmez: oyun konusunun etiketi konuşmanın kayıttaki konusu değildir.
                          },
                          event.currentTarget,
                        )
                      }
                    >
                      Konuşmanın tamamını oku
                      <span className="hit__more-arrow" aria-hidden="true">
                        →
                      </span>
                    </button>
                  </li>
                ))}
            </ul>
          </div>
        ))}
      </div>
    </section>
  );
}
