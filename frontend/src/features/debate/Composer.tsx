import { useEffect, useId, useLayoutEffect, useRef, useState, type FormEvent, type KeyboardEvent } from 'react';
import { Link } from 'react-router-dom';
import { cx } from '../../lib/cx';
import { SIDE_LABELS, formatDate } from '../../lib/labels';
import { roman } from '../../lib/roman';
import type { EvidenceCard } from '../../services/evidenceCards';
import type { ResearchTopic, Side } from '../../types/api';

interface ComposerProps {
  draft: string;
  onDraft: (text: string) => void;
  onSubmit: () => void;
  sending: boolean;
  maxLength: number;
  side: Side | null;
  /** Oyuncunun savunduğu tez. */
  thesis?: string;
  /** Tartışılan önerge: yazarken sahne başlığında gizlidir, bu yüzden burada durur. */
  motion?: string;
  /** Oturumdaki konuşma sırası (1'den) ve yeri: "Açılış", "II. tur", "Kapanış". */
  turnNumber: number;
  turnRole: string;
  maxRounds: number;
  /** Oyuncunun kalan konuşma hakkı (bu konuşma dahil). */
  remaining: number;
  /** Rakibin son konuşması (tam metin, yeri, kaynağı); yazarken yanda açık durur. Açılışta yoktur. */
  opponentLast?: { text: string; note: string; source?: string };
  /** Oyuncunun Çalışma Salonu'nda sakladığı kanıt kartları. */
  cards: EvidenceCard[];
  /** Bu oyun konusunun Meclis kaydındaki konusu; eşleşen kartlar önce gösterilir. */
  researchTopic?: ResearchTopic | null;
  /** Kart yoksa gidilecek yer: bu tezin kaynakları. */
  prepareUrl: string;
}

/** Yazılmakta olan argüman bu tarayıcıda saklanır: sayfa yenilenince ya da Çalışma Salonu'na
 * gidip dönünce kaybolmaz. Boş taslak silinir. */
export function readDraft(key: string): string {
  try {
    return window.localStorage.getItem(key) ?? '';
  } catch {
    return '';
  }
}

export function writeDraft(key: string, text: string): void {
  try {
    if (text) window.localStorage.setItem(key, text);
    else window.localStorage.removeItem(key);
  } catch {
    // Depolama kapalıysa taslak yalnızca bu sayfada kalır.
  }
}

const MIN_ROWS_PX = 112;
const MAX_ROWS_PX = 480;
/** Bu genişliğin altında yazı masası tek sütundur; başvuru bölümü açılır kapanır. */
const NARROW_DESK = '(max-width: 1099px)';
const QUOTE_LIMIT = 320;

/** Kartın konuşmaya eklenecek hali: «alıntı» (konuşmacı, parti, tarih). */
export function quoteOf(card: EvidenceCard): string {
  const hit = card.hit;
  let text = (hit.excerpt || hit.passage).replace(/\s+/g, ' ').trim();
  if (text.length > QUOTE_LIMIT) text = `${text.slice(0, QUOTE_LIMIT).replace(/\s+\S*$/, '')}…`;
  const source = [hit.speaker_name, hit.party, hit.date ? formatDate(hit.date) : null].filter(Boolean).join(', ');
  return source ? `«${text}» (${source})` : `«${text}»`;
}

/**
 * Oyuncunun konuşma alanı, sahnedeki konuşma paneliyle aynı dilde: kim, hangi tez, kaçıncı konuşma.
 * Yazı alanı metinle büyür; kaydedilmiş kanıt kartları imlecin olduğu yere alıntı olarak eklenir.
 */
export function Composer({
  draft,
  onDraft,
  onSubmit,
  sending,
  maxLength,
  side,
  thesis,
  motion,
  turnNumber,
  turnRole,
  maxRounds,
  remaining,
  opponentLast,
  cards,
  researchTopic,
  prepareUrl,
}: ComposerProps) {
  const inputRef = useRef<HTMLTextAreaElement>(null);
  const refBodyId = useId();
  const [refOpen, setRefOpen] = useState(() => !window.matchMedia?.(NARROW_DESK).matches);
  const used = maxRounds - remaining;
  const nearLimit = draft.length > maxLength * 0.9;
  const overLimit = draft.length > maxLength;
  const empty = !draft.trim();

  // Yazı alanı metinle büyür, sınırdan sonra kendi içinde kayar.
  useLayoutEffect(() => {
    const input = inputRef.current;
    if (!input) return;
    input.style.height = 'auto';
    input.style.height = `${Math.min(MAX_ROWS_PX, Math.max(MIN_ROWS_PX, input.scrollHeight))}px`;
  }, [draft]);

  function insert(text: string) {
    const input = inputRef.current;
    const start = input?.selectionStart ?? draft.length;
    const end = input?.selectionEnd ?? draft.length;
    const before = draft.slice(0, start);
    const after = draft.slice(end);
    const lead = before && !/\s$/.test(before) ? ' ' : '';
    const tail = after && !/^\s/.test(after) ? ' ' : '';
    const next = `${before}${lead}${text}${tail}${after}`;
    onDraft(next);
    const caret = before.length + lead.length + text.length + tail.length;
    requestAnimationFrame(() => {
      input?.focus();
      input?.setSelectionRange(caret, caret);
    });
  }

  function handleKeyDown(event: KeyboardEvent<HTMLTextAreaElement>) {
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
      event.preventDefault();
      onSubmit();
    }
  }

  return (
    // Açılış konuşmasında yan sütun yoktur: yazı alanı tek başına, ortada durur.
    <div className={cx('desk', !opponentLast && 'desk--solo')}>
      {opponentLast && (
        <aside className="desk__ref" aria-label="Rakibin son konuşması">
          <button
            type="button"
            className="desk__ref-toggle"
            aria-expanded={refOpen}
            aria-controls={refBodyId}
            onClick={() => setRefOpen(!refOpen)}
          >
            Rakibin son konuşması
            <i aria-hidden="true" />
          </button>
          <div id={refBodyId} className="desk__ref-body" hidden={!refOpen}>
            <p className="desk__eyebrow">
              Rakibin son konuşması <span>{opponentLast.note}</span>
            </p>
            <div className="desk__speech" tabIndex={0}>
              {opponentLast.text.split(/\n{2,}/).map((paragraph, i) => (
                <p key={i}>{paragraph}</p>
              ))}
            </div>
            {opponentLast.source && <small className="desk__source">{opponentLast.source}</small>}
          </div>
        </aside>
      )}
      <form
        className="composer composer--glass"
        onSubmit={(event: FormEvent<HTMLFormElement>) => {
          event.preventDefault();
          onSubmit();
        }}
      >
        <header className="composer__head">
          <span className="composer__who">
            <label htmlFor="turn-input">Sizin konuşmanız</label>
            {side && <span className="caption__side">{SIDE_LABELS[side]}</span>}
          </span>
          <span className="composer__turn">
            {roman(turnNumber)}. konuşma · {turnRole}
          </span>
        </header>

        {motion && (
          <p className="composer__motion">
            <strong>Önerge:</strong> {motion}
          </p>
        )}
        {thesis && <p className="composer__thesis">{thesis}</p>}

        <div className={cx('composer__rounds', remaining === 1 && 'is-last')}>
          <span className="composer__pips" aria-hidden="true">
            {Array.from({ length: maxRounds }, (_, i) => (
              <i key={i} className={cx(i < used && 'is-used', i === used && 'is-now')} />
            ))}
          </span>
          {remaining === 1 ? 'Kapanış konuşmanız' : `${remaining} konuşma hakkınız kaldı`}
        </div>

        <textarea
          ref={inputRef}
          id="turn-input"
          className="composer__input"
          rows={4}
          maxLength={maxLength}
          value={draft}
          onChange={(event) => onDraft(event.target.value)}
          onKeyDown={handleKeyDown}
          disabled={sending}
          aria-describedby="turn-help"
          placeholder="İddianız, gerekçeniz ve rakibin argümanına yanıtınız…"
        />

        <div className="composer__bar">
          <EvidencePicker cards={cards} researchTopic={researchTopic} prepareUrl={prepareUrl} onPick={insert} />
          <span
            id="turn-help"
            className={cx('composer__count', nearLimit && 'is-near', overLimit && 'is-over')}
          >
            {draft.length} / {maxLength}{' '}
            <span className="composer__hint">
              · <kbd>Ctrl</kbd>+<kbd>Enter</kbd> ile gönderin
            </span>
          </span>
          <button
            type="submit"
            className="composer__send"
            disabled={empty || sending || overLimit}
            aria-busy={sending}
            data-track="turn-send"
          >
            {sending ? 'Gönderiliyor…' : 'Gönder'}
            {!sending && <span aria-hidden="true">↵</span>}
          </button>
        </div>
      </form>
    </div>
  );
}

/** "Kanıt ekle": saklanan kartlardan biri, alıntı olarak yazı alanına eklenir. */
function EvidencePicker({
  cards,
  researchTopic,
  prepareUrl,
  onPick,
}: {
  cards: EvidenceCard[];
  researchTopic?: ResearchTopic | null;
  prepareUrl: string;
  onPick: (text: string) => void;
}) {
  const [open, setOpen] = useState(false);
  const listId = useId();
  const rootRef = useRef<HTMLDivElement>(null);
  const buttonRef = useRef<HTMLButtonElement>(null);

  const matching = researchTopic ? cards.filter((c) => c.hit.topic === researchTopic) : [];
  const others = cards.filter((c) => !matching.includes(c));

  useEffect(() => {
    if (!open) return;
    rootRef.current?.querySelector<HTMLButtonElement>('.evidence-pick__item')?.focus();
    const onPointer = (event: PointerEvent) => {
      if (!rootRef.current?.contains(event.target as Node)) setOpen(false);
    };
    const onKey = (event: globalThis.KeyboardEvent) => {
      if (event.key === 'Escape') {
        event.stopPropagation();
        setOpen(false);
        buttonRef.current?.focus();
      }
    };
    document.addEventListener('pointerdown', onPointer);
    document.addEventListener('keydown', onKey);
    return () => {
      document.removeEventListener('pointerdown', onPointer);
      document.removeEventListener('keydown', onKey);
    };
  }, [open]);

  const item = (card: EvidenceCard) => (
    <li key={card.id}>
      <button
        type="button"
        className="evidence-pick__item"
        onClick={() => {
          setOpen(false);
          onPick(quoteOf(card));
        }}
      >
        <span className="evidence-pick__meta">
          {[card.hit.speaker_name, card.hit.party, card.hit.date ? formatDate(card.hit.date) : null]
            .filter(Boolean)
            .join(' · ')}
        </span>
        <span className="evidence-pick__text">{card.hit.excerpt || card.hit.passage}</span>
      </button>
    </li>
  );

  return (
    <div ref={rootRef} className="evidence-pick">
      <button
        ref={buttonRef}
        type="button"
        className="composer__tool"
        aria-expanded={open}
        aria-controls={listId}
        onClick={() => setOpen(!open)}
      >
        <span aria-hidden="true">❝</span> Kanıt ekle
        {matching.length > 0 && <span className="composer__badge">{matching.length}</span>}
      </button>
      <div id={listId} className="evidence-pick__menu" hidden={!open} role="group" aria-label="Kanıt kartları">
        {cards.length === 0 ? (
          <p className="evidence-pick__empty">
            Henüz kartınız yok. Çalışma Salonu'nda bir konuşmayı "Kartlarıma ekle" ile saklayın; burada alıntı
            olarak ekleyebilirsiniz. <Link to={prepareUrl}>Bu tezin kaynakları</Link>
          </p>
        ) : (
          <>
            {matching.length > 0 && (
              <>
                <p className="evidence-pick__group">Bu konu için kartlarınız</p>
                <ul>{matching.map(item)}</ul>
              </>
            )}
            {others.length > 0 && (
              <>
                <p className="evidence-pick__group">{matching.length > 0 ? 'Diğer kartlarınız' : 'Kartlarınız'}</p>
                <ul>{others.map(item)}</ul>
              </>
            )}
          </>
        )}
      </div>
    </div>
  );
}
