import { useEffect, useMemo, useRef, useState, type CSSProperties, type ReactNode } from 'react';
import { Link, useParams } from 'react-router-dom';
import { cx } from '../../lib/cx';
import { SIDE_LABELS, formatDelta, opposite } from '../../lib/labels';
import { isCountryMetric } from '../../lib/score';
import type { Metric, MetricChange, Session, Side } from '../../types/api';

type Shot = 'wide' | 'player' | 'opponent' | 'judge';
type Busy = 'side' | 'send' | 'opponent' | 'evaluate' | null;

interface DebateStageProps {
  session: Session;
  /** Oyunun tüm oturumları; künyedeki ilerleme noktaları için. */
  sessions: Session[];
  metrics: Metric[];
  /** Sayfadaki işlem durumu; sahne yalnızca okur. */
  busy: Busy;
  pendingText: string | null;
  /** Rakibin yazılmakta olan yanıtı (akış sürerken); yoksa "hazırlıyor" gösterilir. */
  opponentText?: string | null;
  /** 'verdict': karar açıklandı, sahne geniş planda kararı gösterir. */
  mode?: 'live' | 'verdict';
  /** Karar sonrası koltuk sektörlerinde gösterilecek metrik değişimleri. */
  metricChanges?: MetricChange[];
  onChooseSide?: (side: Side) => void;
  /** Odak yuvasındaki sayfa içeriği: yazma alanı, hakem paneli veya karar kartı. */
  focus?: ReactNode;
  /** Odak içeriğinin üstünde gösterilen uyarılar (hata, yeniden dene). */
  notice?: ReactNode;
  /** "Tam döküm" çekmecesinin içeriği (konuşma listesi). */
  transcript: ReactNode;
}

/** Dünya koordinatları: sahne 1600x900'lük bir çizim, kamera bunun üzerinde gezinir. */
const WORLD_W = 1600;
const WORLD_H = 900;
const CAMERAS: Record<Shot, { x: number; y: number; z: number }> = {
  wide: { x: 800, y: 470, z: 1 },
  player: { x: 400, y: 520, z: 1.9 },
  opponent: { x: 1200, y: 520, z: 1.9 },
  judge: { x: 800, y: 560, z: 1.6 },
};
const SHOT_LABELS: Record<Shot, string> = {
  wide: 'Geniş',
  player: 'Siz',
  opponent: 'Rakip',
  judge: 'Hakem',
};
const PODIUM_X: Record<'player' | 'opponent', number> = { player: 400, opponent: 1200 };
const COLUMNS = [160, 320, 480, 640, 960, 1120, 1280, 1440];
const CX = 800;
const CY = 660;
const SIDES: Side[] = ['for', 'against'];
const EVALUATION_STATUSES = ['awaiting_evaluation', 'evaluation_failed', 'evaluated'];
/** Rakibin yeni konuşması geldiğinde kameranın onda kalacağı süre. */
const OPPONENT_HOLD_MS = 7000;

/** Oturumun durumundan kameranın kime bakacağını çıkarır. */
function shotFor(session: Session, busy: Busy, pendingText: string | null): Shot {
  if (session.status === 'choosing_side') return 'wide';
  if (busy === 'evaluate' || EVALUATION_STATUSES.includes(session.status)) return 'judge';
  if (pendingText) return 'player';
  if (busy === 'opponent' || session.status === 'awaiting_opponent') return 'opponent';
  if (session.status === 'awaiting_player') return 'player';
  return 'wide';
}

/**
 * Münazaranın sahne merkezli görünümü: oturum, meclis salonunun içinde geçer.
 * Kamera konuşanı izler; alttaki odak yuvasında aynı anda tek içerik durur (taraf seçimi,
 * altyazı, yazma alanı, hakem ya da karar). Döküm şeridi konuşmaları yeniden oynatır.
 * Görsel bir katmandır: oturum akışı ve API çağrıları DebatePage'de kalır.
 */
export function DebateStage({
  session,
  sessions,
  metrics,
  busy,
  pendingText,
  opponentText = null,
  mode = 'live',
  metricChanges = [],
  onChooseSide,
  focus,
  notice,
  transcript,
}: DebateStageProps) {
  const viewRef = useRef<HTMLDivElement>(null);
  const openDrawerRef = useRef<HTMLButtonElement>(null);
  const closeDrawerRef = useRef<HTMLButtonElement>(null);
  const [size, setSize] = useState({ w: 0, h: 0 });
  const [manualShot, setManualShot] = useState<Shot | null>(null);
  const [replay, setReplay] = useState<number | null>(null);
  const [drawerOpen, setDrawerOpen] = useState(false);

  const playerSide = session.player_side;
  const turns = session.turns;

  // Rakibin yeni sözü gelince (sıra hemen oyuncuya geçse bile) kamera kısa süre rakipte kalır.
  const lastOpponent = [...turns].reverse().find((t) => t.speaker === 'opponent');
  const lastOpponentId = lastOpponent?.id;
  const [holdOpponentId, setHoldOpponentId] = useState<string | null>(null);
  const seenOpponentId = useRef(lastOpponentId);
  useEffect(() => {
    if (!lastOpponentId || lastOpponentId === seenOpponentId.current) return;
    seenOpponentId.current = lastOpponentId;
    setHoldOpponentId(lastOpponentId);
    const timer = window.setTimeout(() => setHoldOpponentId(null), OPPONENT_HOLD_MS);
    return () => window.clearTimeout(timer);
  }, [lastOpponentId]);

  // Oturum değişince tekrar ve el kamerası sıfırlanır.
  useEffect(() => {
    setReplay(null);
    setManualShot(null);
  }, [session.session_no]);

  // Karar açıklanınca ya da yeni oturuma geçilince sahne yeniden tam görünür.
  // Karar sonrası veriler yeniden yüklenirken tarayıcı sayfayı kaydırabilir; metrikler güncellenince de hizalanır.
  useEffect(() => {
    window.scrollTo?.({ top: 0 });
  }, [mode, session.session_no, metrics]);

  const baseShot = mode === 'verdict' ? 'wide' : shotFor(session, busy, pendingText);
  const holdsOpponent =
    mode === 'live' &&
    holdOpponentId !== null &&
    !pendingText &&
    busy !== 'evaluate' &&
    (baseShot === 'player' || baseShot === 'judge');
  const replayTurn = replay !== null ? turns[replay] : undefined;
  const autoShot: Shot = replayTurn
    ? replayTurn.speaker
    : holdsOpponent
      ? 'opponent'
      : baseShot;
  const shot = manualShot ?? autoShot;

  useEffect(() => {
    const el = viewRef.current;
    if (!el || typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(() => setSize({ w: el.clientWidth, h: el.clientHeight }));
    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    if (!drawerOpen) return;
    closeDrawerRef.current?.focus({ preventScroll: true });
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape') closeDrawer();
    };
    document.addEventListener('keydown', onKey);
    return () => document.removeEventListener('keydown', onKey);
  }, [drawerOpen]);

  // Döküm çekmecesi yeni konuşmayla birlikte en alta kayar (sayfa yerinde kalır).
  const drawerBodyRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const body = drawerBodyRef.current;
    if (body) body.scrollTop = body.scrollHeight;
  }, [turns.length, pendingText, busy, drawerOpen]);

  function closeDrawer() {
    setDrawerOpen(false);
    openDrawerRef.current?.focus({ preventScroll: true });
  }

  const transform = useMemo(() => {
    if (!size.w) return undefined;
    const cam = CAMERAS[shot];
    const scale = Math.max(size.w / WORLD_W, size.h / WORLD_H) * cam.z;
    const tx = Math.min(0, Math.max(size.w - WORLD_W * scale, size.w / 2 - cam.x * scale));
    const ty = Math.min(0, Math.max(size.h - WORLD_H * scale, size.h / 2 - cam.y * scale));
    return `translate(${tx}px, ${ty}px) scale(${scale})`;
  }, [shot, size]);

  // Salonun sektörleri ülkeyi gösterir; münazara performansı yalnızca aşağıdaki listede durur.
  const sectors = useMemo(() => metrics.filter(isCountryMetric), [metrics]);
  const sectorCount = Math.max(sectors.length, 1);
  const seats = useMemo(() => {
    const list: { x: number; y: number; sector: number; rank: number }[] = [];
    for (let row = 0; row < 8; row++) {
      const radius = 250 + row * 40;
      const n = Math.round(radius / 24);
      for (let i = 0; i <= n; i++) {
        const angle = 182 + (176 * i) / n;
        const rad = (angle * Math.PI) / 180;
        const sector = Math.min(sectorCount - 1, Math.floor(((angle - 182) / 176) * sectorCount));
        list.push({
          x: CX + radius * Math.cos(rad),
          y: CY + radius * Math.sin(rad) * 0.78,
          sector,
          rank: 0,
        });
      }
    }
    // Her sektörde koltuklar karışık sırayla yanar; dolu oran metrik değerini izler.
    for (let k = 0; k < sectorCount; k++) {
      const own = list.filter((s) => s.sector === k);
      own.forEach((s, i) => (s.rank = ((i * 7919) % own.length) / own.length));
    }
    return list;
  }, [sectorCount]);

  const fill = sectors.map((m) => (m.max > m.min ? (m.value - m.min) / (m.max - m.min) : 0));
  const deltaOf = (id: string) => metricChanges.find((c) => c.metric_id === id)?.applied_delta;

  const choosing = mode === 'live' && session.status === 'choosing_side';
  const sideBusy = busy === 'side';
  const speakerSide: Record<'player' | 'opponent', Side | null> = {
    player: playerSide,
    opponent: playerSide ? opposite(playerSide) : null,
  };

  const caption =
    shot === 'judge'
      ? { name: 'Hakem', role: 'Dökümün tamamı değerlendiriliyor', position: '' }
      : shot === 'wide'
        ? null
        : {
            name: shot === 'player' ? 'Siz' : 'Yapay zekâ rakibi',
            role: speakerSide[shot] ? SIDE_LABELS[speakerSide[shot]!] : '',
            position: speakerSide[shot] ? session.topic.positions[speakerSide[shot]!] : '',
          };

  // Odak yuvası: aynı anda tek içerik.
  let focusContent: ReactNode;
  if (replayTurn && replay !== null) {
    focusContent = (
      <Subtitle text={replayTurn.text} source={citationOf(replayTurn)}>
        <small>{replay + 1}. konuşmanın tekrarı</small>
      </Subtitle>
    );
  } else if (mode === 'verdict') {
    focusContent = focus;
  } else if (choosing) {
    focusContent = (
      <>
        {notice}
        <p className="dstage__subs">
          Hangi kürsüye çıkacaksınız?
          <small>
            {sideBusy
              ? 'Taraf kaydediliyor…'
              : `Tezlerden birini seçin; rakip diğer tarafı savunur. Her taraf ${session.max_rounds} kez konuşur.`}
          </small>
        </p>
        <div className="dstage__choices">
          {SIDES.map((side) => (
            <SideCard key={side} session={session} side={side} disabled={sideBusy} onChoose={onChooseSide} />
          ))}
        </div>
        <PrepareLinks topicId={session.topic.id} />
      </>
    );
  } else if (pendingText) {
    focusContent = <Subtitle text={pendingText} />;
  } else if (busy === 'opponent' && opponentText) {
    // Subtitle'dan farklı olarak anahtar yok: metin büyüdükçe altyazı yeniden kurulmaz.
    focusContent = (
      <div className="dstage__subs" aria-live="off">
        <q>
          {opponentText}
          <span className="stream-caret" aria-hidden="true" />
        </q>
      </div>
    );
  } else if (busy === 'opponent') {
    focusContent = (
      <p className="dstage__subs">
        <span className="typing-dots" aria-hidden="true">
          <span />
          <span />
          <span />
        </span>
        Rakip yanıt hazırlıyor
      </p>
    );
  } else if (holdsOpponent && lastOpponent) {
    focusContent = (
      <Subtitle text={lastOpponent.text} source={citationOf(lastOpponent)}>
        <button
          type="button"
          className="btn btn--sm btn--on-dark dstage__skip"
          onClick={() => setHoldOpponentId(null)}
        >
          {baseShot === 'judge' ? 'Hakeme geç' : 'Söz sizde'}
        </button>
      </Subtitle>
    );
  } else {
    focusContent = (
      <>
        {notice}
        {focus}
      </>
    );
  }

  const slots = session.max_rounds * 2;
  const order: ('player' | 'opponent')[] = Array.from({ length: slots }, (_, i) =>
    (playerSide === 'against') === (i % 2 === 0) ? 'opponent' : 'player',
  );

  return (
    <section className={cx('dstage', shot !== 'wide' && 'is-close')} aria-label="Münazara sahnesi">
      <div ref={viewRef} className="dstage__view">
        <div className={cx('dstage__world', choosing && 'is-choosing')} style={{ transform }}>
          <svg viewBox={`0 0 ${WORLD_W} ${WORLD_H}`} aria-hidden="true" focusable="false">
            <g className="dstage__colonnade">
              <path d="M640 230 C640 120 960 120 960 230" />
              <path d="M670 230 C670 150 930 150 930 230" />
              <rect x="620" y="230" width="360" height="26" />
              <path d="M80 330 L800 250 L1520 330 Z" />
              <rect x="60" y="330" width="1480" height="20" />
              {COLUMNS.map((x) => (
                <g key={x}>
                  <rect x={x - 18} y="350" width="36" height="12" />
                  <line x1={x - 10} y1="362" x2={x - 10} y2="470" />
                  <line x1={x} y1="362" x2={x} y2="470" />
                  <line x1={x + 10} y1="362" x2={x + 10} y2="470" />
                </g>
              ))}
            </g>
            {seats.map((s, i) => (
              <circle
                key={i}
                className={cx('dstage__seat', s.rank < (fill[s.sector] ?? 0) && 'is-lit')}
                style={{ transitionDelay: `${(s.rank * 0.8).toFixed(2)}s` }}
                cx={s.x.toFixed(1)}
                cy={s.y.toFixed(1)}
                r="6.5"
              />
            ))}
          </svg>

          {sectors.map((m, k) => {
            const mid = ((182 + (176 * (k + 0.5)) / sectorCount) * Math.PI) / 180;
            const delta = deltaOf(m.id);
            return (
              <div
                key={m.id}
                className="dstage__sector"
                style={{ left: CX + 600 * Math.cos(mid), top: CY + 600 * Math.sin(mid) * 0.78 - 40 }}
              >
                <span>{m.name}</span>
                <b>{Math.round(m.value)}</b>
                {delta !== undefined && delta !== 0 && (
                  <em className={delta > 0 ? 'is-up' : 'is-down'}>{formatDelta(delta)}</em>
                )}
              </div>
            );
          })}

          <div className={cx('dstage__spot', shot === 'player' && 'is-on')} style={{ left: 400 }} />
          <div className={cx('dstage__spot', shot === 'opponent' && 'is-on')} style={{ left: 1200 }} />
          <div className={cx('dstage__spot', shot === 'judge' && 'is-on')} style={{ left: 800 }} />

          <Podium x={PODIUM_X.player} label="Siz" active={shot === 'player'} />
          <div className={cx('dstage__pod dstage__pod--judge', shot === 'judge' && 'is-on')}>
            <div className="dstage__chair" />
            <div className="dstage__desk">
              <span className="dstage__plate">Hakem</span>
            </div>
          </div>
          <Podium
            x={PODIUM_X.opponent}
            label="YZ"
            opponent
            active={shot === 'opponent'}
            speaking={busy === 'opponent'}
          />

          {/* Geniş ekranda taraf seçimi kürsülerin üstündeki tez kartlarıyla yapılır. */}
          {choosing && (
            <div className="dstage__plaques">
              {SIDES.map((side, i) => (
                <SideCard
                  key={side}
                  session={session}
                  side={side}
                  disabled={sideBusy}
                  onChoose={onChooseSide}
                  style={{ left: i === 0 ? PODIUM_X.player : PODIUM_X.opponent }}
                />
              ))}
            </div>
          )}
        </div>

        <div className="dstage__title">
          <div className="dstage__progress">
            <p className="eyebrow eyebrow--gold">
              Oturum {session.session_no} / {sessions.length}
            </p>
            <ol aria-label="Oturumlar">
              {sessions.map((s) => (
                <li
                  key={s.session_no}
                  className={cx(
                    s.status === 'finished' && 'is-done',
                    s.session_no === session.session_no && 'is-current',
                  )}
                  title={s.topic.title}
                />
              ))}
            </ol>
          </div>
          <h1>{session.topic.title}</h1>
          <blockquote>{session.topic.motion}</blockquote>
          {caption && (
            <div className="dstage__speaker" key={shot}>
              <h3>{caption.name}</h3>
              {caption.role && <p>{caption.role}</p>}
              {caption.position && <q>{caption.position}</q>}
            </div>
          )}
        </div>

        <ul className="dstage__metrics" aria-label="Metrikler">
          {metrics.map((m) => {
            const delta = deltaOf(m.id);
            return (
              <li key={m.id}>
                {m.name}
                <b>{Math.round(m.value)}</b>
                {delta !== undefined && delta !== 0 && (
                  <em className={delta > 0 ? 'is-up' : 'is-down'}>{formatDelta(delta)}</em>
                )}
              </li>
            );
          })}
        </ul>

        <div className="dstage__focus" aria-live="polite">
          {focusContent}
        </div>

        <div className="dstage__rail">
          <span className="dstage__label">Döküm</span>
          <div className="dstage__turns" role="group" aria-label="Konuşmaları yeniden oynat">
            {order.map((speaker, i) => {
              const turn = turns[i];
              if (!turn) {
                return (
                  <span key={i} className={cx('dstage__chip is-empty', `is-${speaker}`)} aria-hidden="true">
                    <i />
                    {i + 1}
                  </span>
                );
              }
              return (
                <button
                  key={turn.id}
                  type="button"
                  className={cx('dstage__chip', `is-${turn.speaker}`)}
                  aria-pressed={replay === i}
                  aria-label={`${i + 1}. konuşma, ${turn.speaker === 'player' ? 'siz' : 'rakip'}: yeniden oynat`}
                  onClick={() => {
                    setManualShot(null);
                    setReplay(replay === i ? null : i);
                  }}
                >
                  <i />
                  {i + 1} {turn.speaker === 'player' ? 'Siz' : 'YZ'}
                </button>
              );
            })}
            {replay !== null && (
              <button type="button" className="dstage__chip is-live" onClick={() => setReplay(null)}>
                Canlıya dön
              </button>
            )}
          </div>
          <button
            ref={openDrawerRef}
            type="button"
            className="btn btn--sm btn--on-dark"
            aria-expanded={drawerOpen}
            aria-controls="debate-transcript"
            onClick={() => setDrawerOpen(true)}
          >
            Tam döküm
          </button>
          <div className="dstage__cams" role="group" aria-label="Kamera">
            <span className="dstage__label">Kamera</span>
            <button
              type="button"
              className="btn btn--sm btn--on-dark"
              aria-pressed={manualShot === null}
              onClick={() => setManualShot(null)}
            >
              Otomatik
            </button>
            {(Object.keys(SHOT_LABELS) as Shot[]).map((s) => (
              <button
                key={s}
                type="button"
                className="btn btn--sm btn--on-dark"
                aria-pressed={manualShot === s}
                onClick={() => setManualShot(s)}
              >
                {SHOT_LABELS[s]}
              </button>
            ))}
          </div>
        </div>

        <aside
          id="debate-transcript"
          className={cx('dstage__drawer', drawerOpen && 'is-open')}
          aria-label="Tam döküm"
          aria-hidden={!drawerOpen}
        >
          <header>
            <h2>Döküm</h2>
            <button ref={closeDrawerRef} type="button" className="btn btn--sm btn--secondary" onClick={closeDrawer}>
              Kapat
            </button>
          </header>
          <div ref={drawerBodyRef} className="dstage__drawer-body">
            {transcript}
          </div>
        </aside>
      </div>
    </section>
  );
}

function citationOf(turn: Session['turns'][number]): string | undefined {
  const cite = turn.citations[0];
  if (!cite) return undefined;
  return ['Kaynak konuşma · ParlaMint-TR', cite.speaker, cite.date].filter(Boolean).join(' · ');
}

/** Taraf seçmeden önce Çalışma Salonu'na geçiş: her tez için Meclis kaydı ve seçilmiş alıntılar. */
function PrepareLinks({ topicId }: { topicId: string }) {
  const { gameId } = useParams();
  const url = (side: Side) =>
    `/calisma/ara?${new URLSearchParams({ oyun: topicId, tez: side, ...(gameId ? { oyun_id: gameId } : {}) })}`;
  return (
    <p className="dstage__prep">
      Önce hazırlanın:{' '}
      {SIDES.map((side, i) => (
        <span key={side}>
          {i > 0 && ' · '}
          <Link to={url(side)}>{SIDE_LABELS[side]} tez için kaynaklar</Link>
        </span>
      ))}
    </p>
  );
}

function Subtitle({ text, source, children }: { text: string; source?: string; children?: ReactNode }) {
  return (
    <div className="dstage__subs" key={text}>
      <q>{text}</q>
      {source && <small>{source}</small>}
      {children}
    </div>
  );
}

function SideCard({
  session,
  side,
  disabled,
  onChoose,
  style,
}: {
  session: Session;
  side: Side;
  disabled: boolean;
  onChoose?: (side: Side) => void;
  style?: CSSProperties;
}) {
  return (
    <button
      type="button"
      className={cx('dstage__plaque', side === 'against' && 'is-against')}
      style={style}
      disabled={disabled || !onChoose}
      onClick={() => onChoose?.(side)}
    >
      <small>{SIDE_LABELS[side]}</small>
      {session.topic.positions[side]}
      <em>{side === 'for' ? 'İlk sözü siz alırsınız' : 'Rakip açılışı yapar, siz kapanışı'}</em>
    </button>
  );
}

function Podium({
  x,
  label,
  active,
  opponent = false,
  speaking = false,
}: {
  x: number;
  label: string;
  active: boolean;
  opponent?: boolean;
  speaking?: boolean;
}) {
  return (
    <div
      className={cx('dstage__pod', opponent && 'dstage__pod--opponent', active && 'is-on')}
      style={{ left: x }}
    >
      <svg className="dstage__person" viewBox="0 0 120 120" aria-hidden="true" focusable="false">
        <circle cx="60" cy="34" r="26" />
        <path d="M8 122 Q12 72 60 68 Q108 72 112 122Z" />
      </svg>
      <div className="dstage__desk">
        <span className="dstage__plate">{label}</span>
        {speaking && (
          <span className="dstage__voice" aria-hidden="true">
            {Array.from({ length: 7 }, (_, i) => (
              <i key={i} />
            ))}
          </span>
        )}
      </div>
    </div>
  );
}
