import { describe, expect, it } from 'vitest';
import { mockAdminStats } from '../../mocks/mockAdmin';
import type { AdminStats } from '../../types/api';
import { niceTicks } from './charts';
import { healthChecks, minuteTimeline, p95Points, requestPoints, worst } from './health';

const ms = (v: number | null) => (v === null ? '–' : `${v} ms`);

function stats(patch: (s: AdminStats) => void = () => {}): AdminStats {
  const s = mockAdminStats({ users: 4, verified: 3, games: [] });
  // Örnek veride iki model hatası ve bir 5xx var; temiz bir başlangıç için sıfırlanır.
  s.models = s.models.map((m) => ({ ...m, failures: 0 }));
  s.requests.routes = s.requests.routes.map((r) => ({ ...r, errors: 0 }));
  patch(s);
  return s;
}

describe('healthChecks', () => {
  it('is all green on a quiet, healthy server', () => {
    const checks = healthChecks(stats(), ms);
    expect(worst(checks)).toBe('ok');
    expect(checks.map((c) => c.id)).toEqual(['p95', 'errors', 'models', 'cpu', 'memory', 'disk', 'database', 'capacity']);
  });

  it('flags a slow p95, server errors and a nearly full disk, worst first in the summary', () => {
    const checks = healthChecks(
      stats((s) => {
        s.requests.ordinary.p95_ms = 1500;
        s.requests.routes[0].errors = 3;
        s.server.disk_free_gb = 2;
      }),
      ms,
    );
    const tone = Object.fromEntries(checks.map((c) => [c.id, c.tone]));
    expect(tone).toMatchObject({ p95: 'bad', errors: 'warn', disk: 'bad' });
    expect(worst(checks)).toBe('bad');
  });

  it('leaves out what the server cannot measure and adds failed evaluations', () => {
    const checks = healthChecks(
      stats((s) => {
        s.server.memory_total_mb = null;
        s.server.memory_available_mb = null;
        s.server.cpu_percent = null;
        s.games.evaluation_failed = 2;
      }),
      ms,
    );
    const ids = checks.map((c) => c.id);
    expect(ids).not.toContain('memory');
    expect(ids).not.toContain('cpu');
    expect(checks.find((c) => c.id === 'evaluation')).toMatchObject({ tone: 'warn', detail: '2 oturum başarısız' });
  });

  it('calls a full queue a problem and a past busy reply a warning', () => {
    const full = healthChecks(
      stats((s) => {
        s.capacity[1] = { ...s.capacity[1], waiting: 8, max_waiting: 8 };
      }),
      ms,
    );
    expect(full.find((c) => c.id === 'capacity')?.tone).toBe('bad');
    const busy = healthChecks(
      stats((s) => {
        s.capacity[1] = { ...s.capacity[1], busy: 4 };
      }),
      ms,
    );
    expect(busy.find((c) => c.id === 'capacity')?.tone).toBe('warn');
  });
});

describe('minuteTimeline', () => {
  it('puts every minute of the window on the axis, empty minutes as 0 requests and no p95', () => {
    const rows = [
      { minute: '2026-12-23T10:57:00Z', requests: 4, errors: 1, ordinary_p95_ms: 40 },
      { minute: '2026-12-23T10:59:00Z', requests: 2, errors: 0, ordinary_p95_ms: null },
    ];
    const timeline = minuteTimeline(rows, 4, '2026-12-23T10:59:30Z');
    expect(timeline.map((t) => t.minute.slice(11, 16))).toEqual(['10:56', '10:57', '10:58', '10:59']);
    expect(requestPoints(timeline).map((p) => p.value)).toEqual([0, 4, 0, 2]);
    expect(requestPoints(timeline).map((p) => p.errors)).toEqual([0, 1, 0, 0]);
    expect(p95Points(timeline).map((p) => p.value)).toEqual([null, 40, null, null]);
  });
});

describe('niceTicks', () => {
  it('rounds the top of the axis up to a clean step', () => {
    expect(niceTicks(30)).toEqual([0, 10, 20, 30]);
    expect(niceTicks(69)).toEqual([0, 20, 40, 60, 80]);
    expect(niceTicks(1000)).toEqual([0, 250, 500, 750, 1000]);
    expect(niceTicks(0)).toEqual([0, 1]);
  });
});
