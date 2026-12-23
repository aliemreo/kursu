import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from 'react';
import { Link, Navigate, useParams } from 'react-router-dom';
import { Alert } from '../../components/ui/Alert';
import { Button } from '../../components/ui/Button';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { isApiError, toUserMessage } from '../../lib/errors';
import { newUuid } from '../../lib/uuid';
import { roman } from '../../lib/roman';
import { api } from '../../services';
import type { Game, Session, Side, Verdict } from '../../types/api';
import { useEvidenceCards, useResearchOverview } from '../research/hooks';
import { Composer, readDraft, writeDraft } from './Composer';
import { DebateStage } from './DebateStage';
import { StageVerdict } from './stage/StageVerdict';
import { citationOf, turnRole } from './stage/stageModel';
import { TurnMessage } from './TurnMessage';

/** /game-config yüklenemezse kullanılır; backend aynı sınırı ayrıca doğrular. */
const FALLBACK_MAX_TURN_LENGTH = 4000;

type Busy = 'side' | 'send' | 'opponent' | 'evaluate' | null;

const EVALUATION_STATUSES = ['awaiting_evaluation', 'evaluation_failed', 'evaluated'];

export function DebatePage() {
  const { gameId = '' } = useParams();
  const {
    data: game,
    error,
    loading,
    reload,
    setData,
  } = useAsync(() => api.getGame(gameId), [gameId]);
  const { data: config } = useAsync(() => api.getGameConfig(), []);
  const maxTurnLength = config?.max_turn_length ?? FALLBACK_MAX_TURN_LENGTH;

  const [draft, setDraft] = useState('');
  // Gönderilen argüman sunucu yanıtını beklemeden konuşmada gösterilir.
  const [pendingText, setPendingText] = useState<string | null>(null);
  // Rakibin o ana kadar yazdığı metin; yanıt kelime kelime gelir (ADR 0009).
  const [streamText, setStreamText] = useState<string | null>(null);
  const [busy, setBusy] = useState<Busy>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const [lastVerdict, setLastVerdict] = useState<{
    verdict: Verdict;
    topicTitle: string;
    side: Side | null;
  } | null>(null);
  // Aynı argüman tekrar gönderilirse aynı kimlik kullanılır; backend ikinci bir tur oluşturmaz.
  const clientTurnId = useRef(newUuid());
  const autoRequested = useRef<string | null>(null);

  const session = game?.sessions[game.current_session - 1];
  const evidence = useEvidenceCards();
  const { overview } = useResearchOverview();

  // Taslak, oyun ve oturum başına bu tarayıcıda saklanır; oturum değişince o oturumun taslağı gelir.
  const draftKey = game && session ? `kursu.draft.${game.id}.${session.session_no}` : null;
  useEffect(() => {
    if (draftKey) setDraft(readDraft(draftKey));
  }, [draftKey]);
  useEffect(() => {
    if (draftKey) writeDraft(draftKey, draft);
  }, [draftKey, draft]);

  const replaceSession = useCallback(
    (current: Game, updated: Session) => {
      setData({
        ...current,
        sessions: current.sessions.map((s) => (s.session_no === updated.session_no ? updated : s)),
      });
    },
    [setData],
  );

  const requestOpponent = useCallback(
    async (current: Game, sessionNo: number) => {
      setBusy('opponent');
      setActionError(null);
      try {
        const result = await api.streamOpponentTurn(current.id, sessionNo, setStreamText);
        replaceSession(current, result.session);
      } catch (err) {
        setActionError(toUserMessage(err));
      } finally {
        setStreamText(null);
        setBusy(null);
      }
    },
    [replaceSession],
  );

  // Sıra rakipteyse (açılış konuşması, kaldığı yerden devam) rakip turu bir kez otomatik istenir.
  useEffect(() => {
    if (!game || !session || session.status !== 'awaiting_opponent' || busy) return;
    const key = `${session.session_no}:${session.turns.length}`;
    if (autoRequested.current === key) return;
    autoRequested.current = key;
    void requestOpponent(game, session.session_no);
  }, [game, session, busy, requestOpponent]);

  // Yükleme ekranı sahnenin koyu zemininde: Yeni oyun'daki perdeyle oturum girişi arasında açık renkli
  // bir sayfa görünmez.
  if (loading && !game) {
    return (
      <div className="debate debate--stage">
        <div className="dstage-loading">
          <LoadingState label="Gündem hazırlanıyor…" />
        </div>
      </div>
    );
  }
  if (error) return <ErrorState message={error} onRetry={reload} />;
  if (!game || !session) return null;

  if (lastVerdict) {
    const finished = game.status === 'finished';
    // Karar, değerlendirilen oturumun sahnesinde geniş planda açıklanır.
    const judged = game.sessions[lastVerdict.verdict.session_no - 1] ?? session;
    return (
      <div className="debate debate--stage">
        <DebateStage
          session={judged}
          sessions={game.sessions}
          metrics={game.metrics}
          busy={null}
          pendingText={null}
          mode="verdict"
          metricChanges={lastVerdict.verdict.metric_changes}
          transcript={
            <ol className="thread">
              {judged.turns.map((turn, index) => (
                <TurnMessage key={turn.id} turn={turn} number={index + 1} />
              ))}
            </ol>
          }
          focus={
            <StageVerdict
              verdict={lastVerdict.verdict}
              topicTitle={lastVerdict.topicTitle}
              playerSide={lastVerdict.side}
              metrics={game.metrics}
              next={
                finished
                  ? {
                      note: 'Tüm oturumlar tamamlandı. Nihai skorunuz hazır.',
                      action: (
                        <Link to={`/games/${game.id}/results`} className="stage-cta">
                          Oyun sonucunu gör <span aria-hidden="true">→</span>
                        </Link>
                      ),
                    }
                  : {
                      note: `Sıradaki: ${roman(game.current_session)}. oturum · ${session.topic.title}`,
                      action: (
                        <button type="button" className="stage-cta" data-track="next-session" onClick={() => setLastVerdict(null)}>
                          Sonraki oturuma geç <span aria-hidden="true">→</span>
                        </button>
                      ),
                    }
              }
            />
          }
        />
      </div>
    );
  }

  if (game.status === 'finished') {
    return <Navigate to={`/games/${game.id}/results`} replace />;
  }

  const current = game;
  const playerSide = session.player_side;
  const remaining = session.max_rounds - session.rounds_played;
  // Aleyhindeki oyuncunun kapanış konuşmasına yanıt gelmez.
  const opponentReplies = !(playerSide === 'against' && remaining === 1);

  async function handleChooseSide(side: Side) {
    setBusy('side');
    setActionError(null);
    try {
      const updated = await api.chooseSide(current.id, session!.session_no, side);
      replaceSession(current, updated);
    } catch (err) {
      setActionError(toUserMessage(err));
      if (isApiError(err, 'SIDE_ALREADY_CHOSEN')) reload();
    } finally {
      setBusy(null);
    }
  }

  async function handleSubmit() {
    const text = draft.trim();

    if (text.length === 0) {
      setActionError('Argümanınızı yazmadan gönderemezsiniz.');
      return;
    }
    if (text.length > maxTurnLength) {
      setActionError(`Argümanınız en fazla ${maxTurnLength} karakter olabilir.`);
      return;
    }

    setBusy('send');
    setActionError(null);
    setPendingText(text);
    setDraft('');
    try {
      const result = await api.submitTurn(current.id, session!.session_no, {
        text,
        client_turn_id: clientTurnId.current,
        // Rakip yanıtı ayrıca, yazıldıkça istenir (aşağıdaki otomatik istek).
        opponent_reply: 'deferred',
      });
      replaceSession(current, result.session);
      clientTurnId.current = newUuid();
    } catch (err) {
      setActionError(toUserMessage(err));
      if (isApiError(err, 'OPPONENT_UNAVAILABLE')) {
        // Argüman kaydedildi; rakip turu ayrıca istenecek.
        clientTurnId.current = newUuid();
        autoRequested.current = `${session!.session_no}:${session!.turns.length + 1}`;
        reload();
      } else {
        // Gönderilemedi: metin geri gelir, aynı kimlikle yeniden gönderilebilir.
        setDraft(text);
      }
    } finally {
      setPendingText(null);
      setBusy(null);
    }
  }

  async function handleEvaluate() {
    setBusy('evaluate');
    setActionError(null);
    try {
      const result = await api.evaluateSession(current.id, session!.session_no);
      setLastVerdict({
        verdict: result.verdict,
        topicTitle: session!.topic.title,
        side: playerSide,
      });
      reload();
    } catch (err) {
      setActionError(toUserMessage(err));
      if (isApiError(err, 'EVALUATION_FAILED')) reload();
    } finally {
      setBusy(null);
    }
  }

  const transcript = (
    <ol className="thread">
      {session.turns.length === 0 && !pendingText && (
        <li className="thread__empty">
          {session.status === 'awaiting_player' ? (
            <>
              <strong>İlk söz sizde.</strong> Tezinizi açık bir iddia ve en az bir gerekçeyle kurun;
              hakem dökümün tamamını değerlendirir.
            </>
          ) : (
            'Henüz konuşma yok.'
          )}
        </li>
      )}
      {session.turns.map((turn, index) => (
        <TurnMessage key={turn.id} turn={turn} number={index + 1} />
      ))}
      {pendingText && (
        <TurnMessage
          turn={{
            id: 'pending',
            speaker: 'player',
            text: pendingText,
            created_at: '',
            citations: [],
          }}
          number={session.turns.length + 1}
          pending
        />
      )}
      {(busy === 'opponent' || (busy === 'send' && pendingText && opponentReplies)) && (
        <li
          className={cx('turn turn--opponent', !streamText && 'turn--typing')}
          aria-label={streamText ? 'Rakip konuşuyor' : 'Rakip yanıt hazırlıyor'}
        >
          <span className="avatar avatar--opponent" aria-hidden="true">
            YZ
          </span>
          <div className="turn__content">
            {streamText ? (
              <p className="turn__bubble">
                {streamText}
                <span className="stream-caret" aria-hidden="true" />
              </p>
            ) : (
              <p className="turn__bubble">
                <span className="typing-dots" aria-hidden="true">
                  <span />
                  <span />
                  <span />
                </span>
                Rakip yanıt hazırlıyor
              </p>
            )}
          </div>
        </li>
      )}
    </ol>
  );

  const notice = (
    <>
      {session.status === 'awaiting_opponent' && busy !== 'opponent' && actionError && (
        <div className="row">
          <Button
            variant="secondary"
            data-track="opponent-retry"
            onClick={() => void requestOpponent(current, session.session_no)}
          >
            Rakip yanıtını tekrar iste
          </Button>
        </div>
      )}
      {actionError && <Alert tone="error">{actionError}</Alert>}
    </>
  );

  const lastOpponentTurn = [...session.turns].reverse().find((t) => t.speaker === 'opponent');

  let focus: ReactNode = null;
  if (session.status === 'awaiting_player') {
    const turnIndex = session.turns.length;
    focus = (
      <Composer
        draft={draft}
        onDraft={setDraft}
        onSubmit={() => void handleSubmit()}
        sending={busy === 'send'}
        maxLength={maxTurnLength}
        side={playerSide}
        thesis={playerSide ? session.topic.positions[playerSide] : undefined}
        motion={session.topic.motion}
        turnNumber={turnIndex + 1}
        turnRole={turnRole(turnIndex, session.max_rounds * 2)}
        maxRounds={session.max_rounds}
        remaining={remaining}
        opponentLast={
          lastOpponentTurn && {
            text: lastOpponentTurn.text,
            note: `${roman(session.turns.indexOf(lastOpponentTurn) + 1)}. konuşma · ${turnRole(
              session.turns.indexOf(lastOpponentTurn),
              session.max_rounds * 2,
            )}`,
            source: citationOf(lastOpponentTurn),
          }
        }
        cards={evidence.cards}
        researchTopic={overview?.game_topics.find((t) => t.topic_id === session.topic.id)?.research_topic}
        prepareUrl={`/calisma/ara?${new URLSearchParams({
          oyun: session.topic.id,
          ...(playerSide ? { tez: playerSide } : {}),
          oyun_id: game.id,
        })}`}
      />
    );
  } else if (EVALUATION_STATUSES.includes(session.status)) {
    focus = (
      <section className="judge-panel" aria-labelledby="judge-title">
        <div className="judge-panel__text">
          <h2 id="judge-title">
            {session.status === 'evaluation_failed'
              ? 'Değerlendirme tamamlanamadı'
              : 'Konuşmalar tamamlandı'}
          </h2>
          <p>
            {session.status === 'evaluation_failed'
              ? 'Metrikler değişmedi. Değerlendirmeyi yeniden başlatabilirsiniz.'
              : 'Bağımsız hakem dökümün tamamını okuyup önce kazananı, sonra metriklere etkisini belirleyecek.'}
          </p>
        </div>
        <Button
          className="btn--lg btn--gold"
          data-track={session.status === 'evaluation_failed' ? 'evaluation-retry' : undefined}
          onClick={handleEvaluate}
          loading={busy === 'evaluate'}
        >
          {busy === 'evaluate'
            ? 'Hakem değerlendiriyor…'
            : session.status === 'awaiting_evaluation'
              ? 'Kararı açıkla'
              : 'Tekrar dene'}
        </Button>
      </section>
    );
  }

  return (
    <div className="debate debate--stage">
      <DebateStage
        session={session}
        sessions={game.sessions}
        metrics={game.metrics}
        busy={busy}
        pendingText={pendingText}
        opponentText={streamText}
        onChooseSide={(side) => void handleChooseSide(side)}
        focus={focus}
        notice={notice}
        transcript={transcript}
      />
    </div>
  );
}
