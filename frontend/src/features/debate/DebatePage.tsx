import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type FormEvent,
  type KeyboardEvent,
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
import { api } from '../../services';
import type { Game, Session, Side, Verdict } from '../../types/api';
import { VerdictCard } from '../results/VerdictCard';
import { DebateStage } from './DebateStage';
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

  if (loading && !game) return <LoadingState label="Münazara yükleniyor…" />;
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
            <div className="dstage__verdict">
              <VerdictCard
                verdict={lastVerdict.verdict}
                topicTitle={lastVerdict.topicTitle}
                playerSide={lastVerdict.side}
                highlight
              />
              <div className="action-bar">
                <span className="muted">
                  {finished
                    ? 'Tüm oturumlar tamamlandı. Nihai skorunuz hazır.'
                    : `Sıradaki: ${game.current_session}. oturum · ${session.topic.title}`}
                </span>
                {finished ? (
                  <Link to={`/games/${game.id}/results`} className="btn btn--primary btn--lg">
                    Oyun sonucunu gör
                  </Link>
                ) : (
                  <Button className="btn--lg" onClick={() => setLastVerdict(null)}>
                    Sonraki oturuma geç
                  </Button>
                )}
              </div>
            </div>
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
  const nearLimit = draft.length > maxTurnLength * 0.9;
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

  async function handleSubmit(event?: FormEvent<HTMLFormElement>) {
    event?.preventDefault();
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

  function handleKeyDown(event: KeyboardEvent<HTMLTextAreaElement>) {
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
      event.preventDefault();
      void handleSubmit();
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
            onClick={() => void requestOpponent(current, session.session_no)}
          >
            Rakip yanıtını tekrar iste
          </Button>
        </div>
      )}
      {actionError && <Alert tone="error">{actionError}</Alert>}
    </>
  );

  let focus: ReactNode = null;
  if (session.status === 'awaiting_player') {
    focus = (
      <form className="composer" onSubmit={handleSubmit}>
        <div className="composer__head">
          <label htmlFor="turn-input" className="field__label">
            Sıra sizde
          </label>
          <span
            className={cx('composer__remaining', remaining === 1 && 'composer__remaining--last')}
          >
            {remaining === 1 ? 'Kapanış konuşmanız' : `${remaining} konuşma hakkınız kaldı`}
          </span>
        </div>
        <textarea
          id="turn-input"
          className="textarea"
          rows={3}
          maxLength={maxTurnLength}
          value={draft}
          onChange={(event) => setDraft(event.target.value)}
          onKeyDown={handleKeyDown}
          disabled={busy === 'send'}
          aria-describedby="turn-help"
          placeholder="İddianız, gerekçeniz ve rakibin argümanına yanıtınız…"
        />
        <div className="composer__footer">
          <span id="turn-help" className={cx('field__hint', nearLimit && 'field__hint--warn')}>
            {draft.length} / {maxTurnLength} · Ctrl+Enter ile gönderin
          </span>
          <Button
            type="submit"
            className="btn--lg"
            loading={busy === 'send'}
            disabled={!draft.trim()}
          >
            {busy === 'send' ? 'Gönderiliyor…' : 'Gönder'}
          </Button>
        </div>
      </form>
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
