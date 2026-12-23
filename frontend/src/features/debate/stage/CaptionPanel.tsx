import { useEffect, useRef, type ReactNode } from 'react';
import { cx } from '../../../lib/cx';
import { useCurrentUser } from '../../auth/AuthContext';
import { initialOf, SIDE_LABELS, SPEAKER_LABELS } from '../../../lib/labels';
import type { Side, Speaker } from '../../../types/api';

interface CaptionPanelProps {
  speaker: Speaker;
  side: Side | null;
  /** Konuşanın savunduğu tez. */
  position?: string;
  /** Başlıktaki sağ etiket: "III. konuşma · II. tur", "Gönderiliyor…" gibi. */
  note?: string;
  /** Konuşmanın metni; yoksa children gösterilir (ör. "hazırlıyor" göstergesi). */
  text?: string;
  /** Metin hâlâ yazılıyor: imleç görünür ve panel en alta kayar. */
  streaming?: boolean;
  source?: string;
  /** Panelin altındaki eylemler (ör. "Söz sizde", "Canlıya dön"). */
  actions?: ReactNode;
  children?: ReactNode;
}

/**
 * Sahnedeki konuşmanın okunur hali: kim konuşuyor, hangi tezi savunuyor ve metnin tamamı.
 * Uzun konuşmalar panelin içinde kayar; tam döküm çekmecesine gitmek gerekmez.
 */
export function CaptionPanel({
  speaker,
  side,
  position,
  note,
  text,
  streaming = false,
  source,
  actions,
  children,
}: CaptionPanelProps) {
  const bodyRef = useRef<HTMLDivElement>(null);

  // Rakip yazarken metin büyür; panel son satırı gösterir.
  useEffect(() => {
    const body = bodyRef.current;
    if (streaming && body) body.scrollTop = body.scrollHeight;
  }, [streaming, text]);

  const user = useCurrentUser();
  const paragraphs = text ? text.split(/\n{2,}/) : [];

  return (
    <article
      className={cx('caption', `caption--${speaker}`, streaming && 'is-streaming')}
      aria-label={`${SPEAKER_LABELS[speaker]} konuşuyor`}
    >
      <header className="caption__head">
        <span className="caption__who">
          {speaker === 'opponent' ? (
            <span className="avatar avatar--sm avatar--opponent" aria-hidden="true">
              YZ
            </span>
          ) : (
            // Oyuncu, başlıktaki hesap avatarıyla görünür (baş harf).
            user && (
              <span className="avatar avatar--sm avatar--user" aria-hidden="true">
                {initialOf(user.username)}
              </span>
            )
          )}
          <b>{SPEAKER_LABELS[speaker]}</b>
          {side && <span className={cx('caption__side', `is-${side}`)}>{SIDE_LABELS[side]}</span>}
        </span>
        {note && <span className="caption__note">{note}</span>}
      </header>
      {position && <p className="caption__position">{position}</p>}
      <div ref={bodyRef} className="caption__body" tabIndex={0} aria-live={streaming ? 'off' : undefined}>
        {paragraphs.length > 0
          ? paragraphs.map((p, i) => (
              <p key={i}>
                {p}
                {streaming && i === paragraphs.length - 1 && <span className="stream-caret" aria-hidden="true" />}
              </p>
            ))
          : children}
      </div>
      {(source || actions) && (
        <footer className="caption__foot">
          {source && <small>{source}</small>}
          {actions}
        </footer>
      )}
    </article>
  );
}
