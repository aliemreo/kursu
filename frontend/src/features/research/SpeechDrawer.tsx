import { useEffect, useRef, useState, type KeyboardEvent } from 'react';
import { createPortal } from 'react-dom';
import { ErrorState } from '../../components/ui/StateViews';
import { cx } from '../../lib/cx';
import { toUserMessage } from '../../lib/errors';
import {
  PARLIAMENT_SIDE_LABELS,
  highlight,
  longDate,
  SOURCE_LINE,
  speakerLabel,
  type SpeechSource,
} from '../../lib/research';
import { api, isMockMode } from '../../services';
import type { ResearchSpeech } from '../../types/api';

interface SpeechDrawerProps {
  hit: SpeechSource;
  /** Aramanın kelimeleri konuşmada da işaretlenir. */
  query: string;
  topicLabel?: string;
  onClose: () => void;
}

/**
 * "Konuşmanın tamamını oku": konuşmanın tamamı yan panelde, bulunan bölümün paragrafları işaretli.
 * Esc kapatır; odak panelin içinde kalır ve kapanınca açan düğmeye döner (açan sayfa yapar).
 * Sayfa içeriği kendi katmanında olduğu için panel doğrudan body'ye çizilir; başlık çubuğunun
 * da üstünde kalır.
 */
export function SpeechDrawer({ hit, query, topicLabel, onClose }: SpeechDrawerProps) {
  const [speech, setSpeech] = useState<ResearchSpeech | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const panelRef = useRef<HTMLDivElement>(null);
  const closeRef = useRef<HTMLButtonElement>(null);
  const markRef = useRef<HTMLParagraphElement | null>(null);

  useEffect(() => {
    let active = true;
    setError(null);
    api.getResearchSpeech(hit.speech_id).then(
      (data) => active && setSpeech(data),
      (err: unknown) => active && setError(toUserMessage(err)),
    );
    return () => {
      active = false;
    };
  }, [hit.speech_id, attempt]);

  useEffect(() => {
    closeRef.current?.focus();
    const overflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => {
      document.body.style.overflow = overflow;
    };
  }, []);

  useEffect(() => {
    markRef.current?.scrollIntoView?.({ block: 'center' });
  }, [speech]);

  function handleKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (event.key === 'Escape') {
      event.stopPropagation();
      onClose();
      return;
    }
    if (event.key !== 'Tab' || !panelRef.current) return;
    const focusable = panelRef.current.querySelectorAll<HTMLElement>(
      'button:not([disabled]), a[href], [tabindex]:not([tabindex="-1"])',
    );
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last?.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first?.focus();
    }
  }

  // Konuşmacı ve taraf yüklenen konuşmadan gelir: oyunun seçtiği alıntılarda bunlar yoktur.
  const who = speech ?? hit;
  const matched = new Set(hit.para_ids);
  const several = (speech?.paragraphs.length ?? 0) > 1;
  let firstMarked = false;

  return createPortal(
    <div className="speech-drawer" onKeyDown={handleKeyDown}>
      <div className="speech-drawer__backdrop" onClick={onClose} aria-hidden="true" />
      <div
        ref={panelRef}
        className="speech-drawer__panel"
        role="dialog"
        aria-modal="true"
        aria-labelledby="speech-drawer-title"
      >
        <header className="speech-drawer__head">
          <div>
            <p className="eyebrow">Konuşmanın tamamı</p>
            <h2 id="speech-drawer-title">{speakerLabel(who)}</h2>
            {who.side && (
              <span className={`side-pill is-${who.side}`}>{PARLIAMENT_SIDE_LABELS[who.side]}</span>
            )}
            <p className="muted">
              TBMM Genel Kurulu{who.date && ` · ${longDate(who.date)}`}
              {topicLabel && ` · ${topicLabel}`}
            </p>
          </div>
          <button ref={closeRef} type="button" className="pill-btn pill-btn--on-dark" onClick={onClose}>
            Kapat <span aria-hidden="true">✕</span>
          </button>
        </header>

        <div className="speech-drawer__body" tabIndex={0} aria-label="Konuşma metni">
          {!speech && !error && (
            <div className="speech-drawer__loading" role="status">
              <span className="visually-hidden">Konuşma yükleniyor…</span>
              {Array.from({ length: 6 }, (_, i) => (
                <span key={i} className={cx('skeleton', i % 3 === 2 && 'skeleton--mid')} />
              ))}
            </div>
          )}
          {error && <ErrorState message={error} onRetry={() => setAttempt((n) => n + 1)} />}
          {speech?.paragraphs.map((p) => {
            const mark = several && matched.has(p.id);
            const ref = mark && !firstMarked ? (firstMarked = true) : false;
            return (
              <p
                key={p.id}
                ref={ref ? (el) => (markRef.current = el) : undefined}
                className={cx('speech-drawer__para', mark && 'is-match')}
              >
                {highlight(p.text, query).map((piece, i) =>
                  piece.match ? <mark key={i}>{piece.text}</mark> : <span key={i}>{piece.text}</span>,
                )}
              </p>
            );
          })}
          {speech && isMockMode && (
            <p className="speech-drawer__note">Mock modda konuşmanın yalnızca bulunan bölümü vardır.</p>
          )}
        </div>

        <footer className="speech-drawer__foot">
          <span>{SOURCE_LINE}</span>
          <code>{hit.speech_id}</code>
        </footer>
      </div>
    </div>,
    document.body,
  );
}
