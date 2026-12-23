import {
  Component,
  Suspense,
  lazy,
  useCallback,
  useEffect,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
  type ReactNode,
} from 'react';
import { useParams } from 'react-router-dom';
import { cx } from '../../lib/cx';
import { SIDE_LABELS, opposite } from '../../lib/labels';
import { isCountryMetric } from '../../lib/score';
import { roman } from '../../lib/roman';
import type { Metric, MetricChange, Session, Side, Speaker } from '../../types/api';
import { CameraMenu } from './stage/CameraMenu';
import { CaptionPanel } from './stage/CaptionPanel';
import { DebateThread } from './stage/DebateThread';
import { FlatScene, type SceneProps } from './stage/FlatScene';
import { MetricsPanel } from './stage/MetricsPanel';
import {
  BRIEFING_BEAT,
  INTRO_BEATS,
  INTRO_EXIT_MS,
  INTRO_SHOTS,
  SessionIntro,
  introState,
  setIntroState,
} from './stage/SessionIntro';
import {
  EVALUATION_STATUSES,
  citationOf,
  holdMsFor,
  metricFill,
  shotFor,
  turnRole,
  turnOrder,
  type Busy,
  type CameraShot,
  type SceneMode,
  type Shot,
} from './stage/stageModel';
import { useStage3D } from './stage/useStage3D';
import { stageSteps, verdictSteps } from '../onboarding/steps';
import { Tour } from '../onboarding/Tour';
import { useOnboarding } from '../onboarding/useOnboarding';

/** 3B salon ayrı bir parça olarak, yalnızca gerektiğinde yüklenir. */
const HallScene3D = lazy(() => import('./stage/HallScene3D'));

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
  /** Karar sonrası metrik değişimleri. */
  metricChanges?: MetricChange[];
  onChooseSide?: (side: Side) => void;
  /** Odak yuvasındaki sayfa içeriği: yazma alanı, hakem paneli veya karar kartı. */
  focus?: ReactNode;
  /** Odak içeriğinin üstünde gösterilen uyarılar (hata, yeniden dene). */
  notice?: ReactNode;
  /** "Tam döküm" çekmecesinin içeriği (konuşma listesi). */
  transcript: ReactNode;
}

const SIDES: Side[] = ['for', 'against'];

/**
 * Münazaranın sahne merkezli görünümü: oturum, meclis salonunun içinde geçer.
 * Kamera konuşanı izler; alttaki odak yuvasında aynı anda tek içerik durur (taraf seçimi,
 * konuşma paneli, yazma alanı, hakem ya da karar). Alttaki şerit oturumun akışını gösterir ve
 * konuşmaları yeniden oynatır. Görsel bir katmandır: oturum akışı ve API çağrıları DebatePage'de kalır.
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
  const openDrawerRef = useRef<HTMLButtonElement>(null);
  const closeDrawerRef = useRef<HTMLButtonElement>(null);
  const [manualShot, setManualShot] = useState<Shot | null>(null);
  const [replay, setReplay] = useState<number | null>(null);
  const [drawerOpen, setDrawerOpen] = useState(false);
  // Seçilen taraf, kaydedilirken kartında gösterilir; kayıt bitince (ya da hata olursa) sıfırlanır.
  const [picked, setPicked] = useState<Side | null>(null);
  const stage3d = useStage3D();
  const { gameId = '' } = useParams();

  // Oturum girişi: taraf seçilmemiş bir oturum açıldığında bir kez oynar (bu tarayıcıda). Oyuncu
  // hazırlık kartından Çalışma Salonu'na gidip dönerse sahne yeniden oynamaz, kart açılır.
  const stored = introState(gameId, session.session_no);
  const introDue = mode === 'live' && session.status === 'choosing_side' && stored !== 'seen';
  const firstBeat = stored === 'prep' ? BRIEFING_BEAT : 0;
  const [intro, setIntro] = useState<{ beat: number; leaving: boolean } | null>(() =>
    introDue ? { beat: firstBeat, leaving: false } : null,
  );
  // Karardan sonraki oturuma geçilince aynı sahne yeni oturumu alır; giriş ilk kareden önce başlar.
  useLayoutEffect(() => {
    if (introDue) setIntro((current) => current ?? { beat: firstBeat, leaving: false });
  }, [introDue, firstBeat, session.session_no]);

  const skipIntro = useCallback(() => {
    setIntro((current) => (current && current.beat < BRIEFING_BEAT ? { beat: BRIEFING_BEAT, leaving: false } : current));
  }, []);
  const finishIntro = useCallback(() => {
    setIntroState(gameId, session.session_no, 'seen');
    setIntro((current) => (current && !current.leaving ? { ...current, leaving: true } : current));
  }, [gameId, session.session_no]);
  const prepareFromIntro = useCallback(
    () => setIntroState(gameId, session.session_no, 'prep'),
    [gameId, session.session_no],
  );

  useEffect(() => {
    if (!intro) return;
    if (intro.leaving) {
      const timer = window.setTimeout(() => setIntro(null), INTRO_EXIT_MS);
      return () => window.clearTimeout(timer);
    }
    if (intro.beat >= BRIEFING_BEAT) return;
    const timer = window.setTimeout(
      () => setIntro({ beat: intro.beat + 1, leaving: false }),
      INTRO_BEATS[intro.beat],
    );
    return () => window.clearTimeout(timer);
  }, [intro]);

  const playerSide = session.player_side;
  const turns = session.turns;
  const slots = session.max_rounds * 2;

  // Rakibin yeni sözü gelince (sıra hemen oyuncuya geçse bile) kamera onda kalır; süre metnin
  // uzunluğuna göre uzar, "Söz sizde" ile hemen geçilebilir.
  const lastOpponentIndex = turns.map((t) => t.speaker).lastIndexOf('opponent');
  const lastOpponent = lastOpponentIndex >= 0 ? turns[lastOpponentIndex] : undefined;
  const lastOpponentId = lastOpponent?.id;
  const lastOpponentText = lastOpponent?.text ?? '';
  const [holdOpponentId, setHoldOpponentId] = useState<string | null>(null);
  const seenOpponentId = useRef(lastOpponentId);
  useEffect(() => {
    if (!lastOpponentId || lastOpponentId === seenOpponentId.current) return;
    seenOpponentId.current = lastOpponentId;
    setHoldOpponentId(lastOpponentId);
    const timer = window.setTimeout(() => setHoldOpponentId(null), holdMsFor(lastOpponentText));
    return () => window.clearTimeout(timer);
  }, [lastOpponentId, lastOpponentText]);

  useEffect(() => {
    if (busy !== 'side') setPicked(null);
  }, [busy]);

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
  const autoShot: Shot = replayTurn ? replayTurn.speaker : holdsOpponent ? 'opponent' : baseShot;
  const shot = manualShot ?? autoShot;
  const cameraShot: CameraShot = intro && !intro.leaving ? INTRO_SHOTS[intro.beat] : shot;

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

  // Salonun sektörleri ülkeyi gösterir; münazara performansı yalnızca metrik panelinde durur.
  const fills = useMemo(() => metrics.filter(isCountryMetric).map(metricFill), [metrics]);
  // Girişin ilk bölümünde salon karanlıktır; önerge gelince koltuklar dalga hâlinde yanar.
  const sceneFills = useMemo(() => (intro?.beat === 0 && !intro.leaving ? fills.map(() => 0) : fills), [intro, fills]);
  const deltaOf = (id: string) => metricChanges.find((c) => c.metric_id === id)?.applied_delta;

  const choosing = mode === 'live' && session.status === 'choosing_side';

  // İlk kullanım: taraf seçiminde (giriş bittikten sonra) sahne turu, ilk kararda tek adımlık not.
  // Araçlar menüsünden tur yeniden açılabilir; o zaman hedefi olmayan adımlar atlanır.
  const stageTour = useOnboarding('stage');
  const verdictTour = useOnboarding('verdict');
  const [tourAgain, setTourAgain] = useState(false);
  const showStageTour = !intro && mode === 'live' && ((stageTour.due && choosing) || tourAgain);
  const showVerdictTour = !intro && mode === 'verdict' && verdictTour.due;
  const sideBusy = busy === 'side';
  const sideOf = (speaker: Speaker): Side | null =>
    speaker === 'player' ? playerSide : playerSide ? opposite(playerSide) : null;
  const positionOf = (speaker: Speaker) => {
    const side = sideOf(speaker);
    return side ? session.topic.positions[side] : undefined;
  };
  const noteOf = (index: number) => `${roman(index + 1)}. konuşma · ${turnRole(index, slots)}`;

  // Odak yuvası: aynı anda tek içerik.
  let focusContent: ReactNode;
  let focusKey: string;
  if (replayTurn && replay !== null) {
    focusKey = `replay-${replay}`;
    focusContent = (
      <CaptionPanel
        speaker={replayTurn.speaker}
        side={sideOf(replayTurn.speaker)}
        position={positionOf(replayTurn.speaker)}
        note={`${noteOf(replay)} · tekrar`}
        text={replayTurn.text}
        source={citationOf(replayTurn)}
        actions={
          <button type="button" className="btn btn--sm btn--on-dark" onClick={() => setReplay(null)}>
            Canlıya dön
          </button>
        }
      />
    );
  } else if (mode === 'verdict') {
    focusKey = 'verdict';
    focusContent = focus;
  } else if (choosing) {
    focusKey = 'choose';
    focusContent = (
      <>
        {notice}
        <header className="choose__head">
          <p className="choose__eyebrow">Taraf seçimi</p>
          <h2 className="choose__title">Hangi kürsüye çıkacaksınız?</h2>
          <p className="choose__lead">
            {sideBusy
              ? 'Taraf kaydediliyor…'
              : `Tezlerden birini seçin; rakip diğer tarafı savunur. Her taraf ${session.max_rounds} kez konuşur.`}
          </p>
        </header>
        <div className="dstage__choices" data-tour="stage-sides">
          {SIDES.map((side) => (
            <SideCard
              key={side}
              session={session}
              side={side}
              picked={picked}
              disabled={sideBusy}
              onChoose={
                onChooseSide &&
                ((chosen) => {
                  setPicked(chosen);
                  onChooseSide(chosen);
                })
              }
            />
          ))}
        </div>
      </>
    );
  } else if (pendingText) {
    focusKey = 'pending';
    focusContent = (
      <CaptionPanel
        speaker="player"
        side={playerSide}
        position={positionOf('player')}
        note="Gönderiliyor…"
        text={pendingText}
      />
    );
  } else if (busy === 'opponent') {
    focusKey = 'opponent-live';
    focusContent = (
      <CaptionPanel
        speaker="opponent"
        side={sideOf('opponent')}
        position={positionOf('opponent')}
        note={noteOf(turns.length)}
        text={opponentText ?? undefined}
        streaming={!!opponentText}
      >
        <p className="caption__waiting">
          <span className="typing-dots" aria-hidden="true">
            <span />
            <span />
            <span />
          </span>
          Rakip yanıt hazırlıyor
        </p>
      </CaptionPanel>
    );
  } else if (holdsOpponent && lastOpponent) {
    focusKey = `hold-${lastOpponent.id}`;
    focusContent = (
      <CaptionPanel
        speaker="opponent"
        side={sideOf('opponent')}
        position={positionOf('opponent')}
        note={noteOf(lastOpponentIndex)}
        text={lastOpponent.text}
        source={citationOf(lastOpponent)}
        actions={
          <button type="button" className="btn btn--sm btn--gold" onClick={() => setHoldOpponentId(null)}>
            {baseShot === 'judge' ? 'Hakeme geç' : 'Söz sizde'}
          </button>
        }
      />
    );
  } else {
    focusKey = `status-${session.status}`;
    focusContent = (
      <>
        {notice}
        {focus}
      </>
    );
  }

  // Oyuncu okurken ve yazarken kamera sabit durur ve odak yuvası yazı masasına döner. Kamerayı
  // elle seçen oyuncu salona bakmak istiyordur; o zaman kamera serbesttir.
  const sceneMode: SceneMode =
    intro || manualShot !== null
      ? 'cinematic'
      : replayTurn || (busy === 'opponent' && opponentText) || (holdsOpponent && lastOpponent)
        ? 'reading'
        : mode === 'live' && session.status === 'awaiting_player' && !pendingText && busy !== 'send'
          ? 'writing'
          : 'cinematic';

  const sceneProps: SceneProps = {
    shot: cameraShot,
    fills: sceneFills,
    speaking: busy === 'opponent',
    paused: drawerOpen,
    cinematic: !!intro,
    still: sceneMode !== 'cinematic',
    // Söz kimdeyse ışık onda: yazarken oyuncu, okurken konuşan (tekrar edilen konuşmada o konuşmacı).
    focus: sceneMode === 'writing' ? 'player' : sceneMode === 'reading' ? (replayTurn?.speaker ?? 'opponent') : null,
  };
  const flat = <FlatScene {...sceneProps} />;

  return (
    <section
      className={cx(
        'dstage',
        (shot !== 'wide' || mode === 'verdict') && 'is-condensed',
        intro && 'is-intro',
        intro?.leaving && 'is-intro-leaving',
        mode === 'verdict' && 'is-verdict',
        sceneMode === 'reading' && 'is-reading',
        sceneMode === 'writing' && 'is-writing',
      )}
      aria-label="Münazara sahnesi"
    >
      <div className="dstage__view">
        {stage3d.on ? (
          <SceneBoundary fallback={flat}>
            <Suspense fallback={flat}>
              <HallScene3D {...sceneProps} />
            </Suspense>
          </SceneBoundary>
        ) : (
          flat
        )}

        {intro ? (
          <SessionIntro
            session={session}
            gameId={gameId}
            total={sessions.length}
            beat={intro.beat}
            leaving={intro.leaving}
            onSkip={skipIntro}
            onFinish={finishIntro}
            onPrepare={prepareFromIntro}
          />
        ) : (
          <PhaseCue session={session} mode={mode} busy={busy} />
        )}

        <header className="dstage__title" data-tour="stage-topic">
          <div className="dstage__progress">
            <p className="eyebrow eyebrow--gold">
              Oturum {roman(session.session_no)} / {roman(sessions.length)}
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
        </header>

        {/* Kararda değişimler kartın kendisinde: panel kapalı başlar, istenirse açılır. */}
        <MetricsPanel
          key={choosing ? 'choose' : 'debate'}
          metrics={metrics}
          deltaOf={deltaOf}
          defaultOpen={choosing ? undefined : false}
        />

        <div className="dstage__focus" aria-live="polite">
          {!intro && (
            <div className="dstage__focus-inner" key={focusKey}>
              {focusContent}
            </div>
          )}
        </div>

        <footer className="dstage__rail" data-tour="stage-rail">
          <DebateThread
            session={session}
            mode={mode}
            replay={replay}
            sending={!!pendingText}
            onReplay={(index) => {
              setManualShot(null);
              setReplay(index);
            }}
          />
          <div className="dstage__tools">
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
            <CameraMenu
              manualShot={manualShot}
              onShot={setManualShot}
              threeD={stage3d.available ? stage3d.enabled : undefined}
              onThreeD={stage3d.set}
              onReplayIntro={
                mode === 'live' && !busy && !intro ? () => setIntro({ beat: 0, leaving: false }) : undefined
              }
              onShowTour={mode === 'live' && !intro ? () => setTourAgain(true) : undefined}
            />
          </div>
        </footer>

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

      {showStageTour && (
        <Tour
          steps={stageSteps(session.max_rounds)}
          label="Sahne tanıtımı"
          onClose={() => {
            stageTour.finish();
            setTourAgain(false);
          }}
        />
      )}
      {showVerdictTour && <Tour steps={verdictSteps()} label="Karar tanıtımı" onClose={verdictTour.finish} />}
    </section>
  );
}

/** 3B salon çizilemezse (WebGL bağlamı kurulamadı vb.) düz sahneye düşülür. */
class SceneBoundary extends Component<{ fallback: ReactNode; children: ReactNode }, { failed: boolean }> {
  state = { failed: false };

  static getDerivedStateFromError() {
    return { failed: true };
  }

  render() {
    return this.state.failed ? this.props.fallback : this.props.children;
  }
}

/** Evre değişince sahnenin ortasında kısa süre görünen başlık: akışın nerede olduğunu söyler. */
function PhaseCue({ session, mode, busy }: { session: Session; mode: 'live' | 'verdict'; busy: Busy }) {
  let phase: string | null = null;
  if (mode === 'verdict') phase = 'Karar';
  else if (session.status === 'choosing_side') phase = 'Kürsünüzü seçin';
  else if (busy === 'evaluate') phase = 'Hakem değerlendiriyor';
  else if (EVALUATION_STATUSES.includes(session.status)) phase = 'Konuşmalar tamamlandı';
  else if (session.status === 'awaiting_player') phase = 'Söz sizde';
  else if (session.status === 'awaiting_opponent' || busy === 'opponent') phase = 'Rakip kürsüde';
  if (!phase) return null;
  return (
    <p className="dstage__cue" key={`${session.session_no}-${phase}`} aria-hidden="true">
      {phase}
    </p>
  );
}

/**
 * Tez kartı: kartın tamamı bir düğme. Konuşma sırası noktalarla gösterilir (siz bordo, rakip krem):
 * lehinde açılışı siz yaparsınız, aleyhinde kapanışı.
 */
function SideCard({
  session,
  side,
  picked,
  disabled,
  onChoose,
}: {
  session: Session;
  side: Side;
  picked: Side | null;
  disabled: boolean;
  onChoose?: (side: Side) => void;
}) {
  const saving = disabled && picked === side;
  return (
    <button
      type="button"
      className={cx('side-card', `is-${side}`, saving && 'is-picked', disabled && picked && picked !== side && 'is-dimmed')}
      disabled={disabled || !onChoose}
      aria-busy={saving}
      data-track={side === 'for' ? 'side-for' : 'side-against'}
      onClick={() => onChoose?.(side)}
    >
      <span className="side-card__label">{SIDE_LABELS[side]}</span>
      <span className="side-card__thesis">{session.topic.positions[side]}</span>
      <span className="side-card__order">
        <span className="side-card__dots" aria-hidden="true">
          {turnOrder(session.max_rounds, side).map((speaker, i) => (
            <i key={i} className={`is-${speaker}`} />
          ))}
        </span>
        {side === 'for' ? 'İlk sözü siz alırsınız' : 'Rakip açılışı yapar, siz kapanışı'}
      </span>
      <span className="side-card__cta">
        {saving ? 'Kaydediliyor…' : 'Bu kürsüye çık'}
        {!saving && <i aria-hidden="true">→</i>}
      </span>
    </button>
  );
}

