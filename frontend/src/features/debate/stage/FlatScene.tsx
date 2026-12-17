import { useEffect, useMemo, useRef, useState } from 'react';
import { cx } from '../../../lib/cx';
import { buildSeats, isLit, type CameraShot } from './stageModel';

/** Dünya koordinatları: sahne 1600x900'lük bir çizim, kamera bunun üzerinde gezinir. */
const WORLD_W = 1600;
const WORLD_H = 900;
const CAMERAS: Record<CameraShot, { x: number; y: number; z: number }> = {
  wide: { x: 800, y: 470, z: 1 },
  player: { x: 400, y: 520, z: 1.9 },
  opponent: { x: 1200, y: 520, z: 1.9 },
  judge: { x: 800, y: 560, z: 1.6 },
  dome: { x: 800, y: 300, z: 1.35 },
  sweep: { x: 800, y: 430, z: 1.15 },
  left: { x: 470, y: 420, z: 1.55 },
  right: { x: 1130, y: 420, z: 1.55 },
};
const COLUMNS = [160, 320, 480, 640, 960, 1120, 1280, 1440];
const CX = 800;
const CY = 660;
const ROWS = Array.from({ length: 8 }, (_, row) => 250 + row * 40);

export interface SceneProps {
  shot: CameraShot;
  /** Ülke göstergelerinin doluluğu (0..1), salonun sektörleri soldan sağa. */
  fills: number[];
  /** Rakip konuşurken kürsüsünde ses dalgası görünür. */
  speaking: boolean;
  /** Çekmece açıkken sahne durur (yalnızca 3B sahne kullanır). */
  paused?: boolean;
  /** Oturum girişi: kamera daha yavaş, sinematik hareket eder (yalnızca 3B sahne). */
  cinematic?: boolean;
  /** Oyuncu okurken ya da yazarken kendiliğinden salınım durur; fare izleme sürer (yalnızca 3B). */
  still?: boolean;
  /** Sözü olan: salonun ışıkları kısılır, ışık bu konuşmacının üstünde kalır ("söz sizde" hissi). */
  focus?: 'player' | 'opponent' | null;
}

/**
 * Düz sahne: 3B salon yüklenirken, WebGL yoksa ya da kullanıcı 3B'yi kapattıysa görünür.
 * Kamera, büyük bir SVG çizimin üzerinde ölçek ve kaydırmayla gezinir.
 */
export function FlatScene({ shot, fills, speaking, focus = null }: SceneProps) {
  const viewRef = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState({ w: 0, h: 0 });

  useEffect(() => {
    const el = viewRef.current;
    if (!el || typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(() => setSize({ w: el.clientWidth, h: el.clientHeight }));
    observer.observe(el);
    return () => observer.disconnect();
  }, []);

  const transform = useMemo(() => {
    if (!size.w) return undefined;
    const cam = CAMERAS[shot];
    const scale = Math.max(size.w / WORLD_W, size.h / WORLD_H) * cam.z;
    const tx = Math.min(0, Math.max(size.w - WORLD_W * scale, size.w / 2 - cam.x * scale));
    const ty = Math.min(0, Math.max(size.h - WORLD_H * scale, size.h / 2 - cam.y * scale));
    return `translate(${tx}px, ${ty}px) scale(${scale})`;
  }, [shot, size]);

  const seats = useMemo(
    () =>
      buildSeats(
        ROWS.map((radius) => Math.round(radius / 24) + 1),
        Math.max(fills.length, 1),
      ).map((seat) => {
        const radius = ROWS[seat.row];
        const rad = ((182 + 176 * seat.t) * Math.PI) / 180;
        return { ...seat, x: CX + radius * Math.cos(rad), y: CY + radius * Math.sin(rad) * 0.78 };
      }),
    [fills.length],
  );

  return (
    <div
      ref={viewRef}
      className={cx('dstage__scene dstage__scene--flat', focus && `is-focus is-focus-${focus}`)}
      aria-hidden="true"
    >
      <div className="dstage__world" style={{ transform }}>
        <svg viewBox={`0 0 ${WORLD_W} ${WORLD_H}`} focusable="false">
          <g className="dstage__colonnade">
            <path d="M640 230 C640 120 960 120 960 230" />
            <path d="M670 230 C670 150 930 150 930 230" />
            <rect x="620" y="230" width="360" height="26" />
            <path d="M80 330 L800 250 L1520 330 Z" />
            <rect x="60" y="330" width="1480" height="20" />
            {COLUMNS.map((x) => (
              <g key={x}>
                <rect x={x - 18} y="350" width="36" height="12" />
                <line x1={x - 10} y1="362" x2={x - 10} y2="470" />
                <line x1={x} y1="362" x2={x} y2="470" />
                <line x1={x + 10} y1="362" x2={x + 10} y2="470" />
              </g>
            ))}
          </g>
          {seats.map((s, i) => (
            <circle
              key={i}
              className={cx('dstage__seat', isLit(s, fills) && 'is-lit')}
              style={{ transitionDelay: `${(s.rank * 0.8).toFixed(2)}s` }}
              cx={s.x.toFixed(1)}
              cy={s.y.toFixed(1)}
              r="6.5"
            />
          ))}
        </svg>

        <div className={cx('dstage__spot', shot === 'player' && 'is-on')} style={{ left: 400 }} />
        <div className={cx('dstage__spot', shot === 'opponent' && 'is-on')} style={{ left: 1200 }} />
        <div className={cx('dstage__spot', shot === 'judge' && 'is-on')} style={{ left: 800 }} />

        <Podium x={400} label="Siz" active={shot === 'player'} />
        <div className={cx('dstage__pod dstage__pod--judge', shot === 'judge' && 'is-on')}>
          <div className="dstage__chair" />
          <div className="dstage__desk">
            <span className="dstage__plate">Hakem</span>
          </div>
        </div>
        <Podium x={1200} label="YZ" opponent active={shot === 'opponent'} speaking={speaking} />
      </div>
    </div>
  );
}

function Podium({
  x,
  label,
  active,
  opponent = false,
  speaking = false,
}: {
  x: number;
  label: string;
  active: boolean;
  opponent?: boolean;
  speaking?: boolean;
}) {
  return (
    <div
      className={cx('dstage__pod', opponent && 'dstage__pod--opponent', active && 'is-on')}
      style={{ left: x }}
    >
      {/* İki taraf da milletvekili: yüzsüz bir büst silueti. */}
      <svg className="dstage__person" viewBox="0 0 120 120" focusable="false">
        <circle cx="60" cy="30" r="20" />
        <path d="M10 122 Q12 80 36 72 L52 68 L60 84 L68 68 L84 72 Q108 80 110 122 Z" />
      </svg>
      <div className="dstage__desk">
        <span className="dstage__plate">{label}</span>
        {speaking && (
          <span className="dstage__voice">
            {Array.from({ length: 7 }, (_, i) => (
              <i key={i} />
            ))}
          </span>
        )}
      </div>
    </div>
  );
}
