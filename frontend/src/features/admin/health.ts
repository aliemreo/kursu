import type { AdminStats, MinuteStats } from '../../types/api';
import type { MinutePoint, Tone } from './charts';

/** NFR-11: model çağırmayan isteklerin %95'i 1 sn içinde. */
export const TARGET_P95_MS = 1000;

export function p95Tone(ms: number | null): Tone {
  if (ms === null) return undefined;
  if (ms > TARGET_P95_MS) return 'bad';
  return ms > TARGET_P95_MS / 2 ? 'warn' : 'ok';
}

export function cpuTone(percent: number | null): Tone {
  if (percent === null) return undefined;
  return percent > 85 ? 'bad' : percent > 60 ? 'warn' : 'ok';
}

/** 5xx: hiç yoksa yolunda, varsa dikkat, isteklerin %5'i ve üstü sorun. Kutu ve durum satırı aynı. */
export function errorTone(errors: number, total: number): Tone {
  if (!total) return undefined;
  return errors / total >= 0.05 ? 'bad' : errors > 0 ? 'warn' : 'ok';
}

/** Kullanılan / toplam oranı: %85 üstü dikkat, %95 üstü sorun. */
export function usageTone(used: number | null, total: number | null): Tone {
  if (used === null || !total) return undefined;
  const ratio = used / total;
  return ratio > 0.95 ? 'bad' : ratio > 0.85 ? 'warn' : 'ok';
}

export interface Check {
  id: string;
  label: string;
  tone: Exclude<Tone, undefined>;
  /** Kısa durum: "46 ms", "%0,1", "2 başarısız". */
  detail: string;
}

const RANK = { ok: 0, warn: 1, bad: 2 } as const;

export function worst(checks: Check[]): Check['tone'] {
  return checks.reduce<Check['tone']>((w, c) => (RANK[c.tone] > RANK[w] ? c.tone : w), 'ok');
}

const pct = (part: number, whole: number) =>
  `%${((100 * part) / whole).toLocaleString('tr-TR', { maximumFractionDigits: 1 })}`;

/**
 * Panelin üstündeki durum satırı; ölçülemeyen (Linux dışı bellek gibi) kontrol listeye girmez.
 * Önceki kutulardan gelen eşikler: p95 hedefi (yarısı dikkat), CPU %60 / %85, disk %15'ten az boş
 * sorun, veritabanı 200 ms üstü dikkat. Bu panelle eklenenler: 5xx %5 ve üstü sorun; model
 * çağrısında herhangi bir hata dikkat, %10 ve üstü sorun; disk %25'ten az boş dikkat; bellek %85
 * dikkat, %95 sorun; dolu bir kuyruk sorun, meşgul yanıtı dikkat; başarısız değerlendirme dikkat.
 */
export function healthChecks(stats: AdminStats, formatMs: (ms: number | null) => string): Check[] {
  const { requests, server, database, capacity, models, games } = stats;
  const checks: Check[] = [];

  const p95 = requests.ordinary.p95_ms;
  const p95State = p95Tone(p95);
  if (p95State) checks.push({ id: 'p95', label: 'İstek süresi', tone: p95State, detail: `p95 ${formatMs(p95)}` });

  const counted = requests.routes.filter((r) => r.kind !== 'admin');
  const total = counted.reduce((n, r) => n + r.count, 0);
  const errors = counted.reduce((n, r) => n + r.errors, 0);
  const errorState = errorTone(errors, total);
  if (errorState) {
    checks.push({
      id: 'errors',
      label: 'Sunucu hataları',
      tone: errorState,
      detail: errors ? `${errors} istek, ${pct(errors, total)}` : 'yok',
    });
  }

  // "opponent_first_piece" ayrı bir çağrı değil, rakip çağrısının ilk parçasına kadar geçen süre.
  const separate = models.filter((m) => m.kind !== 'opponent_first_piece');
  const failures = separate.reduce((n, m) => n + m.failures, 0);
  const calls = separate.reduce((n, m) => n + m.count, 0);
  if (calls) {
    checks.push({
      id: 'models',
      label: 'Model çağrıları',
      tone: failures / calls >= 0.1 ? 'bad' : failures > 0 ? 'warn' : 'ok',
      detail: failures ? `${failures} başarısız / ${calls}` : `${calls} çağrı, hatasız`,
    });
  }

  const cpu = cpuTone(server.cpu_percent);
  if (cpu && server.cpu_percent !== null) {
    checks.push({ id: 'cpu', label: 'CPU', tone: cpu, detail: `%${server.cpu_percent.toLocaleString('tr-TR')}` });
  }

  if (server.memory_total_mb !== null && server.memory_available_mb !== null) {
    const used = server.memory_total_mb - server.memory_available_mb;
    checks.push({
      id: 'memory',
      label: 'Bellek',
      tone: usageTone(used, server.memory_total_mb) ?? 'ok',
      detail: pct(used, server.memory_total_mb),
    });
  }

  const freeRatio = server.disk_free_gb / server.disk_total_gb;
  checks.push({
    id: 'disk',
    label: 'Disk',
    tone: freeRatio < 0.15 ? 'bad' : freeRatio < 0.25 ? 'warn' : 'ok',
    detail: `${server.disk_free_gb.toLocaleString('tr-TR')} GB boş`,
  });

  checks.push({
    id: 'database',
    label: 'Veritabanı',
    tone: database.ping_ms > 200 ? 'warn' : 'ok',
    detail: formatMs(database.ping_ms),
  });

  const busy = capacity.reduce((n, g) => n + g.busy, 0);
  const full = capacity.filter((g) => g.waiting >= g.max_waiting && g.max_waiting > 0).length;
  checks.push({
    id: 'capacity',
    label: 'Kapasite',
    tone: full > 0 ? 'bad' : busy > 0 ? 'warn' : 'ok',
    detail: full ? `${full} kuyruk dolu` : busy ? `${busy} meşgul yanıtı` : 'boşta yer var',
  });

  if (games.evaluation_failed > 0) {
    checks.push({
      id: 'evaluation',
      label: 'Değerlendirme',
      tone: 'warn',
      detail: `${games.evaluation_failed} oturum başarısız`,
    });
  }

  return checks;
}

/**
 * Backend istek olmayan dakikaları göndermez: pencerenin her dakikası için bir nokta üretilir,
 * boş dakikada istek 0, süre null (çizgi kopar).
 */
export function minuteTimeline(
  rows: MinuteStats[],
  windowMinutes: number,
  generatedAt: string,
): { minute: string; row: MinuteStats | undefined }[] {
  const byMinute = new Map(rows.map((r) => [Math.floor(Date.parse(r.minute) / 60_000), r]));
  const end = Math.floor(Date.parse(generatedAt) / 60_000);
  return Array.from({ length: windowMinutes }, (_, i) => {
    const m = end - windowMinutes + 1 + i;
    return { minute: new Date(m * 60_000).toISOString(), row: byMinute.get(m) };
  });
}

export function requestPoints(timeline: ReturnType<typeof minuteTimeline>): MinutePoint[] {
  return timeline.map(({ minute, row }) => ({ minute, value: row?.requests ?? 0, errors: row?.errors ?? 0 }));
}

export function p95Points(timeline: ReturnType<typeof minuteTimeline>): MinutePoint[] {
  return timeline.map(({ minute, row }) => ({ minute, value: row?.ordinary_p95_ms ?? null }));
}
