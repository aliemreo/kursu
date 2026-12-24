import type { Metric, Session, Side, Speaker, Turn } from '../../../types/api';
import { roman } from '../../../lib/roman';

/** Kameranın baktığı yer; düz ve 3B sahne aynı planları kullanır. */
export type Shot = 'wide' | 'player' | 'opponent' | 'judge';
export type Busy = 'side' | 'send' | 'opponent' | 'evaluate' | null;
/** Sahnenin kamera planları: dört oyun planı ve oturum girişinin planları (kubbe, salon, iki kanat). */
export type CameraShot = Shot | 'dome' | 'sweep' | 'left' | 'right';

export const SHOTS: Shot[] = ['wide', 'player', 'opponent', 'judge'];
export const SHOT_LABELS: Record<Shot, string> = {
  wide: 'Geniş',
  player: 'Siz',
  opponent: 'Rakip',
  judge: 'Hakem',
};

export const EVALUATION_STATUSES = ['awaiting_evaluation', 'evaluation_failed', 'evaluated'];

/** Oturumun durumundan kameranın kime bakacağını çıkarır. */
export function shotFor(session: Session, busy: Busy, pendingText: string | null): Shot {
  if (session.status === 'choosing_side') return 'wide';
  if (busy === 'evaluate' || EVALUATION_STATUSES.includes(session.status)) return 'judge';
  if (pendingText) return 'player';
  if (busy === 'opponent' || session.status === 'awaiting_opponent') return 'opponent';
  if (session.status === 'awaiting_player') return 'player';
  return 'wide';
}

/**
 * Rakibin yeni konuşması geldiğinde kameranın onda kalacağı süre: okunacak metin uzadıkça artar
 * (dakikada ~1000 karakter), 7 ile 30 saniye arasında.
 */
export function holdMsFor(text: string): number {
  return Math.min(30_000, Math.max(7_000, Math.round((text.length / 17) * 1000)));
}

/** Konuşma sırası: lehindeki taraf açar; konuşmalar sırayla değişir. */
export function turnOrder(maxRounds: number, playerSide: Side | null): Speaker[] {
  return Array.from({ length: maxRounds * 2 }, (_, i) =>
    (playerSide === 'against') === (i % 2 === 0) ? 'opponent' : 'player',
  );
}

/** Konuşmanın oturumdaki yeri: açılış, ara söz ya da kapanış. */
export function turnRole(index: number, slots: number): string {
  if (index < 2) return 'Açılış';
  if (index >= slots - 2) return 'Kapanış';
  return `${roman(Math.floor(index / 2) + 1)}. tur`;
}

/** Metriğin aralığı içindeki yeri, 0..1. */
export function metricFill(metric: Metric): number {
  if (metric.max <= metric.min) return 0;
  return Math.min(1, Math.max(0, (metric.value - metric.min) / (metric.max - metric.min)));
}

export interface Seat {
  row: number;
  /** Yay boyunca konum: 0 soldaki uç, 1 sağdaki uç. */
  t: number;
  /** Koltuğun ait olduğu metrik (ülke göstergesi) sektörü. */
  sector: number;
  /** Sektör içinde koltuğun yanma sırası, 0..1; sektör dolulukla bu sıraya göre yanar. */
  rank: number;
}

/**
 * Yarım daire salonun koltukları. Her sıradaki koltuk sayısı verilir; yay eşit sektörlere bölünür
 * ve her sektörde koltuklar karışık bir sırayla yanar, yanan oran metrik değerini izler.
 */
export function buildSeats(rowCounts: number[], sectorCount: number): Seat[] {
  const sectors = Math.max(sectorCount, 1);
  const seats: Seat[] = [];
  rowCounts.forEach((count, row) => {
    for (let i = 0; i < count; i++) {
      const t = count > 1 ? i / (count - 1) : 0.5;
      seats.push({ row, t, sector: Math.min(sectors - 1, Math.floor(t * sectors)), rank: 0 });
    }
  });
  for (let k = 0; k < sectors; k++) {
    const own = seats.filter((s) => s.sector === k);
    own.forEach((s, i) => (s.rank = ((i * 7919) % own.length) / own.length));
  }
  return seats;
}

/** Koltuk yanık mı: sektördeki sırası, sektörün metrik doluluğunun altındaysa. */
export function isLit(seat: Seat, fills: number[]): boolean {
  return seat.rank < (fills[seat.sector] ?? 0);
}

/** Konuşmanın ilk kaynağı, tek satır: "Kaynak konuşma · ParlaMint-TR · konuşmacı · tarih". */
export function citationOf(turn: Turn): string | undefined {
  const cite = turn.citations[0];
  if (!cite) return undefined;
  return ['Kaynak konuşma · ParlaMint-TR', cite.speaker, cite.date].filter(Boolean).join(' · ');
}

/**
 * Sahnenin hâli: sinematik (kamera hareket eder, hafifçe salınır), okuma (rakibin konuşması okunurken
 * kamera sabit) ya da yazma (oyuncu yazarken kamera sabit, odak yuvası yazı masası).
 */
export type SceneMode = 'cinematic' | 'reading' | 'writing';

/**
 * Kare kapısı: en fazla `fps` kez "çiz" der (3B salon, yüksek tazelemeli ekranlar). Her çizimde
 * sıradaki an tam bir aralık ilerler, 1 ms pay ile: 60 Hz'de her kare, 120 Hz'de her ikinci, 240 Hz'de
 * her dördüncü kare çizilir, 144 Hz'de ortalama yine 60. Bir aralıktan fazla geride kalınırsa (sekme
 * döndü, makine takıldı) sıradaki an şimdiden sayılır; birikmiş kareler art arda çizilmez.
 */
export function createFrameGate(fps: number): (now: number) => boolean {
  const interval = 1000 / fps;
  let next = Number.NEGATIVE_INFINITY;
  return (now) => {
    if (now < next - 1) return false;
    next = now - next > interval ? now + interval : next + interval;
    return true;
  };
}
