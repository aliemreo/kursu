import { useEffect, useRef, useState } from 'react';
import { Icon } from '../../components/ui/Icon';
import { cx } from '../../lib/cx';
import { toUserMessage } from '../../lib/errors';
import { PARLIAMENT_SIDE_LABELS, citationText, highlight, longDate, speakerLabel } from '../../lib/research';
import type { ResearchHit } from '../../types/api';

interface HitCardProps {
  hit: ResearchHit;
  query: string;
  topicLabel?: string;
  saved?: boolean;
  onSave?: () => Promise<void>;
  onRemove?: () => Promise<void>;
  onOpen: (opener: HTMLButtonElement) => void;
  /** Kart sayfasında kartı bulduran arama gösterilir. */
  foundWith?: string;
}

/** Bir tutanak bölümü: tarih, konuşmacı, konu, alıntı ve üç eylem. */
export function HitCard({ hit, query, topicLabel, saved, onSave, onRemove, onOpen, foundWith }: HitCardProps) {
  const [copied, setCopied] = useState(false);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const timer = useRef<number>();

  useEffect(() => () => window.clearTimeout(timer.current), []);

  const start = hit.passage.indexOf(hit.excerpt);
  const cutBefore = start > 0;
  const cutAfter = start >= 0 && start + hit.excerpt.length < hit.passage.length;

  async function copy() {
    const ok = await copyText(citationText(hit));
    setCopied(ok);
    setMessage(ok ? 'Alıntı kaynağıyla kopyalandı.' : 'Kopyalanamadı; metni seçip kopyalayın.');
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => {
      setCopied(false);
      setMessage(null);
    }, 2500);
  }

  async function run(action?: () => Promise<void>) {
    if (!action) return;
    setBusy(true);
    try {
      await action();
    } catch (err) {
      setMessage(toUserMessage(err));
    } finally {
      setBusy(false);
    }
  }

  return (
    <article className={cx('hit', `hit--${hit.side}`)} aria-label={`${speakerLabel(hit)}, ${longDate(hit.date)}`}>
      <header className="hit__meta">
        <span className={`side-pill is-${hit.side}`}>{PARLIAMENT_SIDE_LABELS[hit.side]}</span>
        <time dateTime={hit.date}>{longDate(hit.date)}</time>
        {topicLabel && <span className="hit__topic">{topicLabel}</span>}
      </header>
      <p className="hit__speaker">{speakerLabel(hit)}</p>
      <blockquote className="hit__quote">
        <p>
          {/* Alıntı kayıttaki gibidir; kesilen yer "(…)" ile gösterilir, metne eklenmez. */}
          {cutBefore && <span className="hit__cut" title="Önceki kısım kesildi">(…) </span>}
          {highlight(hit.excerpt, query).map((piece, i) =>
            piece.match ? <mark key={i}>{piece.text}</mark> : <span key={i}>{piece.text}</span>,
          )}
          {cutAfter && <span className="hit__cut" title="Devamı kesildi"> (…)</span>}
        </p>
      </blockquote>
      {/* Alıntı konuşmanın bir bölümü: tamamı yan panelde açılır. Metinli, alıntının hemen altında;
          ikon sırasında kopyala/kaldır ile karışmasın. */}
      <button type="button" className="hit__more" onClick={(e) => onOpen(e.currentTarget)}>
        Konuşmanın tamamını oku
        <span className="hit__more-arrow" aria-hidden="true">
          →
        </span>
      </button>
      {foundWith && <p className="hit__found">Arama: “{foundWith}”</p>}
      <div className="hit__actions">
        {/* Ana eylem metinli; kopyala ve kaldır ikonlu (adları ekran okuyucuya ve ipucuna gider). */}
        {onSave && (
          <button
            type="button"
            className={cx('pill-btn', saved ? 'is-saved' : 'pill-btn--gold')}
            onClick={() => run(onSave)}
            disabled={saved || busy}
            aria-pressed={saved}
          >
            <Icon name={saved ? 'check' : 'bookmark'} />
            {saved ? 'Kartlarımda' : 'Kartlarıma ekle'}
          </button>
        )}
        {onRemove && (
          <button
            type="button"
            className="icon-btn"
            aria-label="Kaldır"
            title="Kaldır"
            onClick={() => run(onRemove)}
            disabled={busy}
          >
            <Icon name="close" />
          </button>
        )}
        <button
          type="button"
          className="icon-btn"
          aria-label="Alıntıyı kopyala"
          title={copied ? 'Kopyalandı' : 'Alıntıyı kaynağıyla kopyala'}
          onClick={copy}
        >
          <Icon name={copied ? 'check' : 'copy'} />
        </button>
      </div>
      <p className="hit__status" role="status" aria-live="polite">
        {message}
      </p>
    </article>
  );
}

export async function copyText(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    // Pano izni yoksa (ör. HTTP staging) eski yöntem denenir.
    const area = document.createElement('textarea');
    area.value = text;
    area.setAttribute('readonly', '');
    area.style.position = 'fixed';
    area.style.opacity = '0';
    document.body.appendChild(area);
    area.select();
    try {
      return document.execCommand('copy');
    } catch {
      return false;
    } finally {
      area.remove();
    }
  }
}

/** Yükleme sırasında kartın yerini tutar; yükseklik aynı olduğu için sayfa kaymaz. */
export function HitSkeleton() {
  return (
    <div className="hit hit--skeleton" aria-hidden="true">
      <span className="skeleton skeleton--short" />
      <span className="skeleton skeleton--mid" />
      <span className="skeleton" />
      <span className="skeleton" />
      <span className="skeleton skeleton--mid" />
    </div>
  );
}
