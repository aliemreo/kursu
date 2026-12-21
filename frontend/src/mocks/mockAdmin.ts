import type { AdminStats, Game, Latency, RouteStats } from '../types/api';

/*
 * MOCK: yönetim panelinin sayıları. Oyuncu ve oyun sayıları bu tarayıcıdaki mock verisinden,
 * istek, sunucu ve veritabanı sayıları sabit ama gerçekçi örneklerden gelir (backend'de
 * app/api/admin.py ve app/monitoring.py).
 */

const WINDOW_MINUTES = 60;

function latency(count: number, p50: number, p95: number, errors = 0): Latency {
  return {
    count,
    errors,
    client_errors: Math.round(count * 0.02),
    p50_ms: count ? p50 : null,
    p95_ms: count ? p95 : null,
    p99_ms: count ? Math.round(p95 * 1.4) : null,
  };
}

function route(
  method: string,
  path: string,
  kind: RouteStats['kind'],
  count: number,
  p50: number,
  p95: number,
  errors = 0,
): RouteStats {
  return { method, route: path, kind, ...latency(count, p50, p95, errors) };
}

interface MockCounts {
  users: number;
  verified: number;
  games: Game[];
}

export function mockAdminStats({ users, verified, games }: MockCounts): AdminStats {
  const now = Date.now();
  const finished = games.filter((g) => g.status === 'finished');
  const sessions = games.flatMap((g) => g.sessions);
  const played = new Map<string, number>();
  for (const session of sessions) {
    if (session.player_side) played.set(session.topic.id, (played.get(session.topic.id) ?? 0) + 1);
  }
  const routes = [
    route('GET', '/games', 'ordinary', 412, 9, 41),
    route('GET', '/auth/me', 'ordinary', 388, 4, 12),
    route('POST', '/games/{game_id}/sessions/{session_no}/turns', 'ordinary', 96, 18, 64),
    route('GET', '/leaderboard', 'ordinary', 74, 11, 33),
    route('POST', '/games/{game_id}/sessions/{session_no}/opponent-turn/stream', 'model', 48, 6100, 11800, 1),
    route('POST', '/games/{game_id}/sessions/{session_no}/evaluation', 'model', 14, 15200, 27400),
    route('GET', '/research/search', 'search', 22, 1300, 4100),
    route('POST', '/auth/login', 'ordinary', 19, 380, 620),
    route('GET', '/admin/stats', 'admin', 60, 22, 48),
  ];
  const sum = (kind: RouteStats['kind']) => routes.filter((r) => r.kind === kind);
  const group = (kind: RouteStats['kind'], p50: number, p95: number) => {
    const list = sum(kind);
    return latency(
      list.reduce((n, r) => n + r.count, 0),
      p50,
      p95,
      list.reduce((n, r) => n + r.errors, 0),
    );
  };

  return {
    generated_at: new Date(now).toISOString(),
    started_at: new Date(now - 3 * 3600_000).toISOString(),
    window_minutes: WINDOW_MINUTES,
    users: {
      online: Math.min(users, 3),
      playing: Math.min(users, 1),
      total: users,
      verified,
      registered_24h: Math.min(users, 1),
    },
    games: {
      started_24h: games.length,
      finished_24h: finished.length,
      active_1h: Math.min(games.length, 1),
      waiting_for_evaluation: sessions.filter((s) => s.status === 'awaiting_evaluation').length,
      evaluation_failed: sessions.filter((s) => s.status === 'evaluation_failed').length,
      verdicts_24h: sessions.filter((s) => s.verdict_available).length,
      narrative_only_24h: 0,
      needs_review_24h: 0,
      average_game_minutes: finished.length ? 18.5 : null,
      top_topics: [...played.entries()]
        .sort((a, b) => b[1] - a[1])
        .slice(0, 5)
        .map(([topic_id, count]) => ({ topic_id, sessions: count })),
    },
    funnel: {
      registered: users,
      verified,
      started_game: games.length ? 1 : 0,
      got_verdict: sessions.some((s) => s.verdict_available) ? 1 : 0,
      finished_game: finished.length ? 1 : 0,
    },
    requests: {
      ordinary: group('ordinary', 8, 46),
      model: group('model', 6900, 18600),
      search: group('search', 1300, 4100),
      per_minute: Array.from({ length: 30 }, (_, i) => {
        const minute = new Date(Math.floor(now / 60_000 - 29 + i) * 60_000).toISOString();
        const wave = Math.round(14 + 10 * Math.sin(i / 4) + (i % 7));
        return {
          minute,
          requests: wave,
          errors: i === 21 ? 1 : 0,
          ordinary_p95_ms: 30 + ((i * 13) % 40),
        };
      }),
      routes,
    },
    models: [
      { kind: 'answer', count: 6, failures: 0, p50_ms: 4200, p95_ms: 7900 },
      { kind: 'judge', count: 28, failures: 2, p50_ms: 7400, p95_ms: 13900 },
      { kind: 'opponent', count: 50, failures: 1, p50_ms: 5600, p95_ms: 10400 },
      { kind: 'opponent_first_piece', count: 49, failures: 0, p50_ms: 900, p95_ms: 2300 },
      { kind: 'side_check', count: 49, failures: 0, p50_ms: 1100, p95_ms: 2600 },
    ],
    capacity: [
      { kind: 'password', limit: 2, max_waiting: 64, in_use: 0, waiting: 0, busy: 0 },
      { kind: 'opponent', limit: 8, max_waiting: 8, in_use: 1, waiting: 0, busy: 0 },
      { kind: 'judge', limit: 8, max_waiting: 8, in_use: 0, waiting: 0, busy: 0 },
      { kind: 'answer', limit: 8, max_waiting: 8, in_use: 0, waiting: 0, busy: 0 },
    ],
    server: {
      cpu_count: 2,
      cpu_percent: 23.5,
      load_1m: 0.41,
      load_5m: 0.36,
      load_15m: 0.3,
      memory_total_mb: 11_960,
      memory_available_mb: 7_420,
      swap_used_mb: 0,
      disk_total_gb: 44.6,
      disk_free_gb: 29.1,
      process_memory_mb: 212.4,
    },
    database: {
      dialect: 'postgresql',
      ping_ms: 6.8,
      pool_size: 5,
      pool_checked_out: 1,
      pool_overflow: 0,
      connections: 4,
      size_mb: 11.3,
    },
    ui: {
      today: {
        pages: [
          { name: '/games/:gameId', count: 142 },
          { name: '/', count: 88 },
          { name: '/games/new', count: 41 },
          { name: '/leaderboard', count: 27 },
          { name: '/calisma', count: 12 },
        ],
        clicks: [
          { name: 'turn-send', count: 96 },
          { name: 'side-for', count: 21 },
          { name: 'topics-random', count: 19 },
          { name: 'side-against', count: 17 },
          { name: 'next-session', count: 11 },
        ],
      },
      last_7_days: {
        pages: [
          { name: '/games/:gameId', count: 904 },
          { name: '/', count: 611 },
          { name: '/games/new', count: 280 },
          { name: '/leaderboard', count: 190 },
          { name: '/games/:gameId/results', count: 132 },
        ],
        clicks: [
          { name: 'turn-send', count: 640 },
          { name: 'topics-random', count: 131 },
          { name: 'side-for', count: 128 },
          { name: 'side-against', count: 119 },
          { name: 'onboarding-skip', count: 40 },
        ],
      },
    },
  };
}
