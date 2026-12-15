import type { LeaderboardEntry } from '../../types/api';

/**
 * Sıralamanın meclis düzeni: yarım daire sıralar, ortada kürsü. Birinci kürsüye en yakın ön sırada
 * oturur, sonrakiler ön sıradan dışa ve arkaya doğru yerleşir; boş sandalyeler yalnızca çizgidir.
 * Logodaki meclisle aynı dil. Veriler tabloda da var; çizim görsel bir özettir.
 */
const ROWS = [8, 10, 12, 14, 16];
const R0 = 120;
const ROW_STEP = 34;

interface Seat {
  x: number;
  y: number;
  r: number;
  order: number;
}

function buildSeats(): Seat[] {
  const seats: Omit<Seat, 'order'>[] = [];
  const keyed: { seat: Omit<Seat, 'order'>; row: number; off: number }[] = [];
  ROWS.forEach((count, row) => {
    const radius = R0 + row * ROW_STEP;
    const r = 9 + row * 0.9;
    for (let i = 0; i < count; i++) {
      const angle = Math.PI - ((i + 0.5) / count) * Math.PI; // soldan sağa
      const seat = { x: Math.cos(angle) * radius, y: -Math.sin(angle) * radius, r };
      seats.push(seat);
      keyed.push({ seat, row, off: Math.abs(angle - Math.PI / 2) });
    }
  });
  // Yerleşme sırası: ön sıra önce, her sırada kürsünün tam karşısından iki yana doğru.
  keyed.sort((a, b) => a.row - b.row || a.off - b.off);
  return keyed.map((k, order) => ({ ...k.seat, order }));
}

const SEATS = buildSeats();
export const CHAMBER_SIZE = SEATS.length;

interface ChamberSeatsProps {
  entries: LeaderboardEntry[];
  me?: string;
}

export function ChamberSeats({ entries, me }: ChamberSeatsProps) {
  const extent = R0 + (ROWS.length - 1) * ROW_STEP + 16;
  return (
    <svg
      className="chamber-seats"
      viewBox={`${-extent} ${-extent} ${extent * 2} ${extent + 10}`}
      aria-hidden="true"
      focusable="false"
    >
      {SEATS.map((seat) => {
        const entry = entries[seat.order];
        const className = !entry
          ? 'chamber-seats__seat'
          : entry.username === me
            ? 'chamber-seats__seat is-taken is-me'
            : entry.rank <= 5
              ? 'chamber-seats__seat is-taken is-divan'
              : 'chamber-seats__seat is-taken';
        return (
          <circle
            key={seat.order}
            className={className}
            cx={seat.x}
            cy={seat.y}
            r={seat.r}
            style={{ animationDelay: `${seat.order * 18}ms` }}
          >
            {entry && <title>{`${entry.rank}. ${entry.username} · ${entry.best_score}`}</title>}
          </circle>
        );
      })}
      <g className="chamber-seats__podium">
        <path d="M-34 -62 H34 L28 -51 H-28 Z" />
        <path d="M-21 -51 H21 L18.5 -9 H-18.5 Z" />
        <rect x="-26" y="-9" width="52" height="4.6" />
        <rect x="-35" y="-3" width="70" height="4" rx="1.2" />
      </g>
    </svg>
  );
}
