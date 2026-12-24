import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
  type CSSProperties,
  type KeyboardEvent,
} from 'react';
import { createPortal } from 'react-dom';
import type { TourStep } from './steps';
import { roman } from '../../lib/roman';

interface TourProps {
  steps: TourStep[];
  /** Ekran okuyucunun duyduğu ad, ör. "Sahne tanıtımı". */
  label: string;
  /** Tur bitti ya da geçildi; çağıran "görüldü" olarak işaretler. */
  onClose: () => void;
}

/** Vurgulanan öğenin çevresindeki boşluk ve kartın kenarlardan uzaklığı (px). */
const PAD = 8;
const GAP = 12;
const EDGE = 16;
const CARD_WIDTH = 360;
/** Kart ölçülene kadar varsayılan yüksekliği; sonra gerçek yüksekliği kullanılır. */
const CARD_SPACE = 210;

const selector = (target: string) => `[data-tour="${target}"]`;

function findTarget(step: TourStep): HTMLElement | null {
  return step.target ? document.querySelector<HTMLElement>(selector(step.target)) : null;
}

/**
 * Adım adım tanıtım: sayfanın geri kalanı kararır, sıradaki öğe vurgulanır ve yanında kısa bir
 * kart çıkar. Öğeler yerinden oynamaz; konumları ölçülür. Hedefi sayfada olmayan adım atlanır.
 * Esc ve "Geç" turu kapatır; odak kartın içinde kalır, kapanınca önceki yerine döner.
 */
export function Tour({ steps, label, onClose }: TourProps) {
  // Hedefler, sayfa çizildikten sonra aranır (tur, hedefiyle aynı anda eklenebilir).
  const [list, setList] = useState<TourStep[] | null>(null);
  const [index, setIndex] = useState(0);
  const [rect, setRect] = useState<DOMRect | null>(null);
  const [cardHeight, setCardHeight] = useState(CARD_SPACE);
  const cardRef = useRef<HTMLDivElement>(null);
  const returnTo = useRef<Element | null>(null);

  useLayoutEffect(() => {
    returnTo.current = document.activeElement;
    setList(steps.filter((step) => !step.target || findTarget(step)));
    // Adımlar tur açılırken bir kez seçilir.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const step = list?.[index] ?? null;

  // Hedefi ölç; kaydırma, yeniden boyutlanma ve giriş animasyonları bitince yeniden.
  useLayoutEffect(() => {
    if (!step) return;
    const el = findTarget(step);
    if (!el) {
      setRect(null);
      return;
    }
    el.scrollIntoView?.({ block: 'center', inline: 'nearest' });
    let frame = 0;
    const measure = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => setRect(el.getBoundingClientRect()));
    };
    setRect(el.getBoundingClientRect());
    const settle = window.setTimeout(measure, 450);
    window.addEventListener('resize', measure);
    window.addEventListener('scroll', measure, true);
    return () => {
      cancelAnimationFrame(frame);
      window.clearTimeout(settle);
      window.removeEventListener('resize', measure);
      window.removeEventListener('scroll', measure, true);
    };
  }, [step]);

  // Kartın yüksekliği metne göre değişir (göstergeler adımı uzundur); yerleşim gerçek yüksekliğe
  // göre yapılır, yoksa kart ekranın altından taşar. Genişlik konumdan bağımsız: ölçüm döngüye girmez.
  useLayoutEffect(() => {
    const height = cardRef.current?.offsetHeight;
    if (height && height !== cardHeight) setCardHeight(height);
  }, [step, rect, cardHeight]);

  useEffect(() => {
    cardRef.current?.focus();
  }, [index, list]);

  const close = useCallback(() => {
    onClose();
    if (returnTo.current instanceof HTMLElement) returnTo.current.focus();
  }, [onClose]);

  if (!list || !step) return null;
  const last = index === list.length - 1;

  function handleKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (event.key === 'Escape') {
      event.stopPropagation();
      close();
      return;
    }
    if (event.key !== 'Tab' || !cardRef.current) return;
    const focusable = cardRef.current.querySelectorAll<HTMLElement>('button:not([disabled])');
    const first = focusable[0];
    const lastButton = focusable[focusable.length - 1];
    if (event.shiftKey && (document.activeElement === first || document.activeElement === cardRef.current)) {
      event.preventDefault();
      lastButton?.focus();
    } else if (!event.shiftKey && document.activeElement === lastButton) {
      event.preventDefault();
      first?.focus();
    }
  }

  return createPortal(
    <div className="tour" onKeyDown={handleKeyDown}>
      {rect ? (
        <div className="tour__spot" style={spotStyle(rect)} aria-hidden="true" />
      ) : (
        <div className="tour__backdrop" aria-hidden="true" />
      )}
      <div
        ref={cardRef}
        className={rect ? 'tour__card' : 'tour__card tour__card--center'}
        style={rect ? cardStyle(rect, cardHeight) : undefined}
        role="dialog"
        aria-modal="true"
        aria-label={label}
        aria-describedby="tour-text"
        tabIndex={-1}
      >
        {list.length > 1 && (
          <p className="tour__count">
            {roman(index + 1)} / {roman(list.length)}
          </p>
        )}
        <h2 className="tour__title">{step.title}</h2>
        <p id="tour-text" className="tour__text">
          {step.text}
        </p>
        <div className="tour__actions">
          {!last && (
            <button type="button" className="tour__skip" data-track="onboarding-skip" onClick={close}>
              Geç
            </button>
          )}
          {index > 0 && (
            <button type="button" className="btn btn--ghost btn--sm" onClick={() => setIndex(index - 1)}>
              Geri
            </button>
          )}
          <button
            type="button"
            className="btn btn--gold btn--sm"
            data-track={last ? 'onboarding-finish' : undefined}
            onClick={() => (last ? close() : setIndex(index + 1))}
          >
            {last ? 'Anladım' : 'İleri'}
          </button>
        </div>
      </div>
    </div>,
    document.body,
  );
}

function spotStyle(rect: DOMRect): CSSProperties {
  return {
    top: rect.top - PAD,
    left: rect.left - PAD,
    width: rect.width + 2 * PAD,
    height: rect.height + 2 * PAD,
  };
}

/**
 * Kart, hedefin altına sığarsa altına, yoksa üstüne; uzun bir hedefte (ör. göstergeler paneli)
 * yanına; hiçbiri olmazsa ekranın altına. `height` kartın ölçülen yüksekliğidir.
 */
export function cardStyle(rect: DOMRect, height: number): CSSProperties {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const width = Math.min(CARD_WIDTH, vw - 2 * EDGE);
  const left = Math.min(Math.max(rect.left, EDGE), vw - width - EDGE);
  const space = height + GAP + EDGE;
  if (vh - rect.bottom - PAD >= space) return { top: rect.bottom + PAD + GAP, left, width };
  if (rect.top - PAD >= space) return { bottom: vh - rect.top + PAD + GAP, left, width };
  const top = Math.max(Math.min(rect.top, vh - height - EDGE), EDGE);
  if (rect.left - PAD - GAP - EDGE >= width) return { top, left: rect.left - PAD - GAP - width, width };
  if (vw - rect.right - PAD - GAP - EDGE >= width) return { top, left: rect.right + PAD + GAP, width };
  return { bottom: EDGE, left, width };
}
