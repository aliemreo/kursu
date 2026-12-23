import { cx } from '../../../lib/cx';
import { SESSION_STATUS_LABELS } from '../../../lib/labels';
import { roman } from '../../../lib/roman';
import type { Session } from '../../../types/api';
import { EVALUATION_STATUSES, turnOrder, turnRole } from './stageModel';

interface DebateThreadProps {
  session: Session;
  mode: 'live' | 'verdict';
  /** Yeniden oynatılan konuşmanın sırası; yoksa null. */
  replay: number | null;
  onReplay: (index: number | null) => void;
  /** Gönderilmekte olan argüman varsa sıradaki adım oyuncunundur. */
  sending: boolean;
}

type Step = 'side' | number | 'judge' | 'verdict';

/**
 * Oturumun yolu: taraf seçimi → konuşmalar → hakem → karar. Biten konuşmalar yeniden oynatılır,
 * şu anki adım vurgulanır; sıra oyuncudaysa adım nabız gibi atar.
 */
export function DebateThread({ session, mode, replay, onReplay, sending }: DebateThreadProps) {
  const order = turnOrder(session.max_rounds, session.player_side);
  const turns = session.turns;

  let current: Step;
  if (mode === 'verdict') current = 'verdict';
  else if (session.status === 'choosing_side' || session.status === 'pending') current = 'side';
  else if (EVALUATION_STATUSES.includes(session.status)) current = 'judge';
  else current = Math.min(turns.length, order.length - 1);

  const status =
    mode === 'verdict'
      ? 'Karar açıklandı'
      : sending
        ? 'Argümanınız gönderiliyor'
        : SESSION_STATUS_LABELS[session.status];
  const yourTurn = mode === 'live' && session.status === 'awaiting_player';
  const steps = order.length + 3;
  const position = current === 'side' ? 0 : current === 'judge' ? steps - 2 : current === 'verdict' ? steps - 1 : current + 1;

  return (
    <div className="thread-path">
      <ol
        className="thread-path__steps"
        aria-label="Oturumun akışı"
        style={{ ['--progress' as string]: (position / (steps - 1)).toFixed(3) }}
      >
        <li className={cx('thread-path__node is-mark', current === 'side' ? 'is-current' : 'is-done')}>
          <span>Taraf</span>
        </li>
        {order.map((speaker, i) => {
          const turn = turns[i];
          const isCurrent = current === i;
          // Yalnızca sözcüğün baş harfi küçülür; "II. tur" içindeki Roma rakamı kalır.
          const role = turnRole(i, order.length).replace(/^\p{Lu}(?=\p{Ll})/u, (c) => c.toLowerCase());
          const label = `${roman(i + 1)}. konuşma, ${role}, ${speaker === 'player' ? 'siz' : 'rakip'}`;
          return (
            <li
              key={i}
              className={cx(
                'thread-path__node',
                `is-${speaker}`,
                turn && 'is-done',
                isCurrent && 'is-current',
                isCurrent && yourTurn && speaker === 'player' && 'is-yours',
              )}
              aria-current={isCurrent ? 'step' : undefined}
            >
              {turn ? (
                <button
                  type="button"
                  aria-pressed={replay === i}
                  aria-label={`${label}: yeniden oynat`}
                  title={turnRole(i, order.length)}
                  onClick={() => onReplay(replay === i ? null : i)}
                >
                  <i aria-hidden="true" />
                  {speaker === 'player' ? 'Siz' : 'YZ'}
                </button>
              ) : (
                <span title={turnRole(i, order.length)}>
                  <i aria-hidden="true" />
                  <span className="visually-hidden">{label}</span>
                  <span aria-hidden="true">{speaker === 'player' ? 'Siz' : 'YZ'}</span>
                </span>
              )}
            </li>
          );
        })}
        <li
          className={cx(
            'thread-path__node is-mark',
            current === 'judge' && 'is-current',
            mode === 'verdict' && 'is-done',
          )}
        >
          <span>Hakem</span>
        </li>
        <li className={cx('thread-path__node is-mark', current === 'verdict' && 'is-current')}>
          <span>Karar</span>
        </li>
      </ol>
      <p className={cx('thread-path__status', yourTurn && 'is-yours')} aria-live="polite">
        {replay !== null ? (
          <button type="button" className="thread-path__live" onClick={() => onReplay(null)}>
            Canlıya dön
          </button>
        ) : (
          status
        )}
      </p>
    </div>
  );
}
