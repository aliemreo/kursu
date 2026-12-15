import { useInView } from '../../hooks/useInView';
import { cx } from '../../lib/cx';

interface PodiumMarkProps {
  /** Çizim tamamlanınca yanında beliren kısa söz, ör. "Söz sende". */
  caption?: string;
  tone?: 'gold' | 'ivory' | 'wine';
  size?: 'sm' | 'md' | 'lg';
  className?: string;
}

/**
 * Kürsü'nün imza motifi: oyuna adını veren kürsü, mikrofonuyla birlikte tek bir kalem
 * iziyle çizilir ve ekrana girince kendini çizer. "Söz sende" fikrini taşır.
 * Yalnızca birkaç anlamlı anda kullanılır (giriş, alt bilgi).
 */
export function PodiumMark({ caption, tone = 'gold', size = 'md', className }: PodiumMarkProps) {
  const [ref, inView] = useInView<HTMLSpanElement>();

  return (
    <span
      ref={ref}
      className={cx(
        'podium-mark',
        `podium-mark--${tone}`,
        `podium-mark--${size}`,
        inView && 'is-drawn',
        className,
      )}
    >
      <svg viewBox="0 0 120 140" aria-hidden="true" focusable="false">
        {/* Mikrofon kavisle kürsünün tablasına iner; çizgi tabla, gövde ve kaideyi dolaşıp
            başladığı yerde kapanır. */}
        <path
          className="podium-mark__stroke"
          pathLength={1}
          d="M80 18 C70 22 66 32 64 46 L14 46 L18 56 L30 56 L26 114 L20 114 L20 124 L100 124 L100 114 L94 114 L90 56 L102 56 L106 46 L64 46"
        />
      </svg>
      {caption && <span className="podium-mark__caption">{caption}</span>}
    </span>
  );
}
