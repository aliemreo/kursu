import { useCurrentUser } from '../auth/AuthContext';
import { initialOf, SPEAKER_LABELS } from '../../lib/labels';
import { cx } from '../../lib/cx';
import { roman } from '../../lib/roman';
import type { Turn } from '../../types/api';

interface TurnMessageProps {
  turn: Turn;
  number: number;
  /** Sunucu yanıtı beklenen, henüz kaydedilmemiş argüman. */
  pending?: boolean;
  /** Konuşmanın altında kısa bir not, ör. sonuç sayfasında hakemin alıntı yaptığı konuşma. */
  note?: string;
}

export function TurnMessage({ turn, number, pending = false, note }: TurnMessageProps) {
  const isPlayer = turn.speaker === 'player';
  const user = useCurrentUser();

  return (
    <li
      className={cx('turn', isPlayer ? 'turn--player' : 'turn--opponent', pending && 'turn--pending')}
    >
      {isPlayer ? (
        // Oyuncu, başlıktaki hesap avatarıyla görünür (baş harf); kullanıcı bilinmiyorsa avatar yok.
        user && (
          <span className="avatar avatar--user" aria-hidden="true">
            {initialOf(user.username)}
          </span>
        )
      ) : (
        <span className="avatar avatar--opponent" aria-hidden="true">
          YZ
        </span>
      )}
      <div className="turn__content">
        <div className="turn__meta">
          <span>{SPEAKER_LABELS[turn.speaker]}</span>
          <span>{pending ? 'Gönderiliyor…' : `Konuşma ${roman(number)}`}</span>
        </div>
        <p className="turn__bubble">{turn.text}</p>
        {note && <p className="turn__note">{note}</p>}
        {turn.citations.length > 0 && (
          <ul className="citations" aria-label="Kaynak konuşmalar (ParlaMint-TR)">
            {turn.citations.map((citation) => (
              <li key={citation.speech_id}>
                <q>{citation.excerpt}</q>
                <span className="citations__meta">
                  {[citation.speaker, citation.date, citation.speech_id].filter(Boolean).join(' · ')}
                </span>
              </li>
            ))}
          </ul>
        )}
      </div>
    </li>
  );
}
