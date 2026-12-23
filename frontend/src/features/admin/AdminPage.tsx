import { useEffect, useMemo, useState, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { EmptyState } from '../../components/ui/EmptyState';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { toUserMessage } from '../../lib/errors';
import { api } from '../../services';
import type { AdminStats, NameCount, RequestKind, RouteStats } from '../../types/api';
import { useAuth } from '../auth/AuthContext';
import { LatencyScale, LatencyStrip, Meter, Sparkline, TimeChart, type Tone } from './charts';
import {
  TARGET_P95_MS,
  cpuTone,
  errorTone,
  healthChecks,
  minuteTimeline,
  p95Points,
  p95Tone,
  requestPoints,
  usageTone,
  worst,
  type Check,
} from './health';

export { TARGET_P95_MS, p95Tone };

/** Panel bu aralıkla yenilenir; sekme arka plandayken yenilenmez. */
export const REFRESH_MS = 15_000;
/** Sayfa açıkken biriken anlık değerler (CPU, çevrimiçi): 15 sn'de bir, en fazla 30 dk. */
const HISTORY_POINTS = 120;

const KIND_LABELS: Record<RequestKind, string> = {
  ordinary: 'Normal',
  model: 'Model',
  search: 'Arama',
  admin: 'Panel',
};

const MODEL_LABELS: Record<string, string> = {
  opponent: 'Rakip (deneme başına)',
  opponent_first_piece: 'Rakibin ilk kelimesi',
  judge: 'Hakem (aşama başına)',
  side_check: 'Rakibin taraf kontrolü',
  answer: 'Çalışma Salonu cevabı',
};

const GATE_LABELS: Record<string, string> = {
  password: 'Şifre kontrolü',
  opponent: 'Rakip',
  judge: 'Hakem',
  answer: 'Çalışma Salonu cevabı',
};

const PAGE_LABELS: Record<string, string> = {
  '/': 'Panel',
  '/login': 'Giriş',
  '/register': 'Kayıt',
  '/verify-email': 'E-posta doğrulama',
  '/forgot-password': 'Şifremi unuttum',
  '/reset-password': 'Şifre yenileme',
  '/calisma': 'Çalışma Salonu',
  '/calisma/ara': 'Çalışma Salonu araması',
  '/calisma/kartlar': 'Kanıt kartları',
  '/games/new': 'Yeni oyun',
  '/games/:gameId': 'Münazara',
  '/games/:gameId/results': 'Sonuçlar',
  '/leaderboard': 'Sıralama',
  '/profile': 'Profil',
  '/admin': 'Yönetim paneli',
  'not-found': 'Bulunamayan sayfa',
};

const CLICK_LABELS: Record<string, string> = {
  'topics-random': 'Konular: Rastgele',
  'topics-choose': 'Konular: Kendim seçeyim',
  'game-start': 'Oyunu başlat',
  'side-for': 'Taraf: lehte',
  'side-against': 'Taraf: aleyhte',
  'turn-send': 'Argüman gönder',
  'opponent-retry': 'Rakibi tekrar dene',
  'evaluation-retry': 'Değerlendirmeyi tekrar dene',
  'results-open': 'Sonuçları aç',
  'next-session': 'Sonraki oturum',
  'game-new': 'Yeni oyun',
  'game-rename': 'Oyunu adlandır',
  'game-delete': 'Oyunu sil',
  'study-search': 'Çalışma Salonu: ara',
  'study-answer': 'Çalışma Salonu: özeti tekrar dene',
  'study-open-cards': 'Kanıt kartlarını aç',
  'study-from-debate': 'Münazaradan Çalışma Salonu',
  'onboarding-skip': 'Tanıtımı atla',
  'onboarding-finish': 'Tanıtımı bitir',
  'password-change': 'Şifre değiştir',
  'username-change': 'Kullanıcı adı değiştir',
  'account-delete': 'Hesabı sil',
  logout: 'Çıkış',
};

const number = (value: number) => value.toLocaleString('tr-TR');
const decimal = (value: number, digits = 1) => value.toLocaleString('tr-TR', { maximumFractionDigits: digits });

/** 6,8 → "6,8 ms", 850 → "850 ms", 12400 → "12,4 sn"; ölçüm yoksa "–". */
export function formatMs(ms: number | null | undefined): string {
  if (ms === null || ms === undefined) return '–';
  if (ms >= 1000) return `${(ms / 1000).toLocaleString('tr-TR', { maximumFractionDigits: 1 })} sn`;
  if (ms < 10) return `${ms.toLocaleString('tr-TR', { maximumFractionDigits: 1 })} ms`;
  return `${Math.round(ms).toLocaleString('tr-TR')} ms`;
}

function percent(part: number, whole: number): string {
  if (!whole) return '–';
  return `%${((100 * part) / whole).toLocaleString('tr-TR', { maximumFractionDigits: 1 })}`;
}

/** İki an arası: "45 dk", "3 sa 12 dk", "2 gün 4 sa". */
function duration(fromIso: string, toIso: string): string {
  const minutes = Math.max(0, Math.round((Date.parse(toIso) - Date.parse(fromIso)) / 60_000));
  const days = Math.floor(minutes / 1440);
  const hours = Math.floor((minutes % 1440) / 60);
  if (days) return `${days} gün ${hours} sa`;
  if (hours) return `${hours} sa ${minutes % 60} dk`;
  return `${minutes} dk`;
}

const clockTime = (iso: string) => new Date(iso).toLocaleTimeString('tr-TR');

/** "a · b · c", ölçülmeyen (null) parçalar atlanır. */
const facts = (...parts: (string | null | false)[]) => parts.filter(Boolean).join(' · ');

const TONE_WORDS = { ok: 'Yolunda', warn: 'Dikkat', bad: 'Sorun' } as const;

/** Durum hiçbir yerde yalnızca renkle anlatılmaz: simge + (ekran okuyucuya) sözcük. */
function StatusIcon({ tone }: { tone: Check['tone'] }) {
  return (
    <span className={cx('status-icon', `status-icon--${tone}`)}>
      <svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">
        {tone === 'ok' && <path d="M4 8.5l2.6 2.5L12 5.5" />}
        {tone === 'warn' && <path d="M8 4.2v4.6M8 11.3v.2" />}
        {tone === 'bad' && <path d="M5.2 5.2l5.6 5.6M10.8 5.2l-5.6 5.6" />}
      </svg>
      <span className="visually-hidden">{TONE_WORDS[tone]}</span>
    </span>
  );
}

function Tile({
  label,
  value,
  note,
  tone,
  trend,
}: {
  label: string;
  value: string;
  note?: ReactNode;
  tone?: Tone;
  trend?: number[];
}) {
  return (
    <div className={cx('admin-tile', tone && `admin-tile--${tone}`)}>
      <span className="admin-tile__label">
        {tone && <StatusIcon tone={tone} />}
        {label}
      </span>
      <strong className="admin-tile__value">{value}</strong>
      {note && <span className="admin-tile__note">{note}</span>}
      {trend && trend.length >= 2 && (
        <span className="admin-tile__trend">
          <Sparkline values={trend} />
        </span>
      )}
    </div>
  );
}

function Section({
  title,
  note,
  actions,
  children,
  className,
}: {
  title: string;
  note?: ReactNode;
  actions?: ReactNode;
  children: ReactNode;
  className?: string;
}) {
  return (
    <section className={cx('admin-section', className)} aria-label={title}>
      <header className="admin-section__head">
        <div>
          <h2>{title}</h2>
          {note && <p className="muted">{note}</p>}
        </div>
        {actions}
      </header>
      {children}
    </section>
  );
}

function StatusBar({ checks }: { checks: Check[] }) {
  const overall = worst(checks);
  const flagged = checks.filter((c) => c.tone !== 'ok').length;
  const headline =
    overall === 'ok'
      ? 'Her şey yolunda'
      : overall === 'bad'
        ? `${checks.filter((c) => c.tone === 'bad').length} sorun var`
        : `${flagged} konu dikkat istiyor`;
  return (
    <section className={cx('admin-status', `admin-status--${overall}`)} aria-label="Genel durum">
      <p className="admin-status__headline">
        <StatusIcon tone={overall} />
        <strong>{headline}</strong>
      </p>
      <ul className="admin-checks">
        {checks.map((c) => (
          <li key={c.id} className={cx('admin-check', `admin-check--${c.tone}`)}>
            <StatusIcon tone={c.tone} />
            <span className="admin-check__label">{c.label}</span>
            <span className="admin-check__detail">{c.detail}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Ranking({ title, rows, labels }: { title: string; rows: NameCount[]; labels: Record<string, string> }) {
  const peak = Math.max(1, ...rows.map((r) => r.count));
  return (
    <div className="admin-ranking">
      <h3>{title}</h3>
      {rows.length === 0 ? (
        <p className="muted">Henüz kayıt yok.</p>
      ) : (
        <ol>
          {rows.map((row) => (
            <li key={row.name}>
              <span className="admin-ranking__name" title={row.name}>
                {labels[row.name] ?? row.name}
              </span>
              <span className="admin-ranking__bar" aria-hidden="true">
                <span style={{ width: `${(row.count / peak) * 100}%` }} />
              </span>
              <span className="admin-ranking__count">{number(row.count)}</span>
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}

const KIND_ORDER: RequestKind[] = ['ordinary', 'model', 'search', 'admin'];
const KIND_NOTES: Record<RequestKind, string> = {
  ordinary: `hedef: p95 ≤ ${formatMs(TARGET_P95_MS)} (NFR-11)`,
  model: 'model yanıtını bekler, hedef dışı',
  search: 'Çalışma Salonu araması',
  admin: 'bu panelin kendi istekleri, toplamlara katılmaz',
};

function RouteTable({ routes }: { routes: RouteStats[] }) {
  const groups = KIND_ORDER.map((kind) => ({
    kind,
    rows: routes.filter((r) => r.kind === kind).sort((a, b) => (b.p95_ms ?? -1) - (a.p95_ms ?? -1)),
  })).filter((g) => g.rows.length > 0);

  return (
    <div className="admin-table-wrap">
      <table className="admin-table admin-table--latency">
        <caption className="visually-hidden">Endpoint'lerin süreleri, türe göre, en yavaştan</caption>
        <thead>
          <tr>
            <th scope="col">Endpoint</th>
            <th scope="col">İstek</th>
            <th scope="col">5xx</th>
            <th scope="col">4xx</th>
            <th scope="col" className="admin-table__strip">
              <span className="visually-hidden">Süre dağılımı</span>
              <LatencyScale format={formatMs} />
            </th>
            <th scope="col">p50</th>
            <th scope="col">p95</th>
            <th scope="col">p99</th>
          </tr>
        </thead>
        {groups.map((g) => (
          <tbody key={g.kind}>
            <tr className="admin-table__group">
              <th scope="rowgroup" colSpan={8}>
                {KIND_LABELS[g.kind]} <span className="muted">· {KIND_NOTES[g.kind]}</span>
              </th>
            </tr>
            {g.rows.map((r) => {
              const tone = g.kind === 'ordinary' ? p95Tone(r.p95_ms) : undefined;
              return (
                <tr key={`${r.method} ${r.route}`}>
                  <td className="admin-table__route">
                    <code>{`${r.method} ${r.route}`}</code>
                  </td>
                  <td>{number(r.count)}</td>
                  <td className={cx(r.errors > 0 && 'admin-table__bad')}>{number(r.errors)}</td>
                  <td>{number(r.client_errors)}</td>
                  <td className="admin-table__strip">
                    <LatencyStrip
                      p50={r.p50_ms}
                      p95={r.p95_ms}
                      p99={r.p99_ms}
                      target={g.kind === 'ordinary' ? TARGET_P95_MS : undefined}
                      tone={tone === 'bad' ? 'bad' : undefined}
                    />
                  </td>
                  <td>{formatMs(r.p50_ms)}</td>
                  <td className={cx(tone === 'bad' && 'admin-table__bad')}>{formatMs(r.p95_ms)}</td>
                  <td>{formatMs(r.p99_ms)}</td>
                </tr>
              );
            })}
          </tbody>
        ))}
        {groups.length === 0 && (
          <tbody>
            <tr>
              <td colSpan={8} className="muted">
                Bu aralıkta istek yok.
              </td>
            </tr>
          </tbody>
        )}
      </table>
    </div>
  );
}

function StripLegend({ target }: { target?: boolean }) {
  return (
    <p className="strip-legend muted">
      <span className="strip-legend__p50" aria-hidden="true" /> p50
      <span className="strip-legend__range" aria-hidden="true" /> p50–p95
      <span className="strip-legend__p99" aria-hidden="true" /> p99
      {target && (
        <>
          <span className="strip-legend__target" aria-hidden="true" /> {formatMs(TARGET_P95_MS)} hedefi (normal
          istekler)
        </>
      )}
      <span className="strip-legend__note">· ölçek logaritmik</span>
    </p>
  );
}

interface Snapshot {
  at: string;
  cpu: number | null;
  online: number;
}

function Dashboard({
  stats,
  history,
  topicTitles,
}: {
  stats: AdminStats;
  history: Snapshot[];
  topicTitles: Map<string, string>;
}) {
  const [period, setPeriod] = useState<'today' | 'last_7_days'>('today');
  const { users, games, funnel, requests, server, database } = stats;

  const counted = requests.routes.filter((r) => r.kind !== 'admin');
  const total = counted.reduce((n, r) => n + r.count, 0);
  const errors = counted.reduce((n, r) => n + r.errors, 0);
  const timeline = minuteTimeline(requests.per_minute, stats.window_minutes, stats.generated_at);
  const reqPoints = requestPoints(timeline);
  const latPoints = p95Points(timeline);
  const perMinute = reqPoints.map((p) => p.value ?? 0);
  const peakRequests = Math.max(0, ...perMinute);
  const measuredP95 = latPoints.flatMap((p) => (p.value === null ? [] : [p.value]));
  const peakP95 = measuredP95.length ? Math.max(...measuredP95) : null;
  const checks = healthChecks(stats, formatMs);

  const memoryUsed =
    server.memory_total_mb !== null && server.memory_available_mb !== null
      ? server.memory_total_mb - server.memory_available_mb
      : null;
  const diskUsed = server.disk_total_gb - server.disk_free_gb;
  const freeRatio = server.disk_free_gb / server.disk_total_gb;
  const cpuTrend = history.flatMap((h) => (h.cpu === null ? [] : [h.cpu]));
  const steps: [string, number][] = [
    ['Kayıt oldu', funnel.registered],
    ['E-postasını doğruladı', funnel.verified],
    ['Oyun başlattı', funnel.started_game],
    ['Hakem kararı aldı', funnel.got_verdict],
    ['Oyun bitirdi', funnel.finished_game],
  ];
  const ui = stats.ui[period];
  const load =
    server.load_1m === null
      ? null
      : `yük ${[server.load_1m, server.load_5m, server.load_15m].map((v) => (v === null ? '–' : decimal(v, 2))).join(' / ')}`;

  return (
    <>
      <StatusBar checks={checks} />

      <div className="admin-tiles">
        <Tile
          label="Çevrimiçi"
          value={number(users.online)}
          note={`son 5 dk · ${number(users.playing)} oynuyor (son 10 dk tur yazan)`}
          trend={history.length >= 2 ? history.map((h) => h.online) : undefined}
        />
        <Tile
          label={`İstek, son ${stats.window_minutes} dk`}
          value={number(total)}
          note={`dakikada en çok ${number(peakRequests)}`}
          trend={perMinute}
        />
        <Tile
          label="Normal istek p95"
          value={formatMs(requests.ordinary.p95_ms)}
          note={`hedef ${formatMs(TARGET_P95_MS)} (NFR-11) · p50 ${formatMs(requests.ordinary.p50_ms)}`}
          tone={p95Tone(requests.ordinary.p95_ms)}
          trend={measuredP95.length >= 2 ? measuredP95 : undefined}
        />
        <Tile
          label="Sunucu hatası (5xx)"
          value={percent(errors, total)}
          note={`${number(errors)} / ${number(total)} istek`}
          tone={errorTone(errors, total)}
        />
        <Tile
          label="Model bekleyen p95"
          value={formatMs(requests.model.p95_ms)}
          note={`${number(requests.model.count)} istek · p50 ${formatMs(requests.model.p50_ms)}`}
        />
      </div>

      <Section title="Trafik" note={`Son ${stats.window_minutes} dakika, dakika dakika; panelin kendi istekleri hariç.`}>
        <div className="admin-charts">
          <TimeChart
            title="Dakikada istek"
            summary={`en yüksek ${number(peakRequests)} / dk`}
            points={reqPoints}
            kind="columns"
            format={number}
            valueLabel="istek"
          />
          <TimeChart
            title="Normal isteklerin p95'i"
            summary={
              peakP95 === null
                ? 'ölçüm yok'
                : peakP95 < TARGET_P95_MS / 2
                  ? `en yüksek ${formatMs(peakP95)} · ${formatMs(TARGET_P95_MS)} hedefinin çok altında`
                  : `en yüksek ${formatMs(peakP95)}`
            }
            points={latPoints}
            kind="line"
            format={formatMs}
            valueLabel="p95"
            target={{ value: TARGET_P95_MS, label: 'hedef' }}
          />
        </div>
      </Section>

      <Section title="İstek süreleri" note="Endpoint başına, türe göre gruplu ve en yavaştan.">
        <RouteTable routes={requests.routes} />
        <StripLegend target />
      </Section>

      <Section title="Model çağrıları" note="Deneme başına süre; başarısızlar zaman aşımı ve hatalardır.">
        <div className="admin-table-wrap">
          <table className="admin-table admin-table--latency">
            <thead>
              <tr>
                <th scope="col">Çağrı</th>
                <th scope="col">Sayı</th>
                <th scope="col">Başarısız</th>
                <th scope="col" className="admin-table__strip">
                  <span className="visually-hidden">Süre dağılımı</span>
                  <LatencyScale format={formatMs} />
                </th>
                <th scope="col">p50</th>
                <th scope="col">p95</th>
              </tr>
            </thead>
            <tbody>
              {[...stats.models]
                .sort((a, b) => (b.p95_ms ?? -1) - (a.p95_ms ?? -1))
                .map((m) => (
                  <tr key={m.kind}>
                    <td>{MODEL_LABELS[m.kind] ?? m.kind}</td>
                    <td>{number(m.count)}</td>
                    <td className={cx(m.failures > 0 && 'admin-table__bad')}>{number(m.failures)}</td>
                    <td className="admin-table__strip">
                      <LatencyStrip p50={m.p50_ms} p95={m.p95_ms} />
                    </td>
                    <td>{formatMs(m.p50_ms)}</td>
                    <td>{formatMs(m.p95_ms)}</td>
                  </tr>
                ))}
              {stats.models.length === 0 && (
                <tr>
                  <td colSpan={6} className="muted">
                    Bu aralıkta model çağrısı yok.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
        <StripLegend />
      </Section>

      <div className="admin-columns">
        <Section title="Kaynaklar" note="Anlık değerler; CPU eğrisi bu sayfa açıkken toplanır.">
          <div className="meters">
            <Meter
              label="CPU"
              value={server.cpu_percent}
              max={100}
              display={server.cpu_percent === null ? '–' : `%${decimal(server.cpu_percent)}`}
              tone={cpuTone(server.cpu_percent)}
              note={
                <>
                  {facts(`${server.cpu_count} çekirdek`, load)}
                  {cpuTrend.length >= 2 && (
                    <span className="meter__trend">
                      <Sparkline values={cpuTrend} />
                    </span>
                  )}
                </>
              }
            />
            <Meter
              label="Bellek"
              value={memoryUsed}
              max={server.memory_total_mb}
              display={
                memoryUsed === null || server.memory_total_mb === null
                  ? '–'
                  : `${number(Math.round(memoryUsed))} / ${number(Math.round(server.memory_total_mb))} MB`
              }
              tone={usageTone(memoryUsed, server.memory_total_mb)}
              note={
                server.memory_total_mb === null
                  ? 'yalnızca Linux’ta ölçülür'
                  : facts(
                      server.process_memory_mb !== null &&
                        `backend süreci ${number(Math.round(server.process_memory_mb))} MB`,
                      server.swap_used_mb !== null && `swap ${number(Math.round(server.swap_used_mb))} MB`,
                    )
              }
            />
            <Meter
              label="Disk"
              value={diskUsed}
              max={server.disk_total_gb}
              display={`${decimal(diskUsed)} / ${decimal(server.disk_total_gb)} GB`}
              tone={freeRatio < 0.15 ? 'bad' : freeRatio < 0.25 ? 'warn' : 'ok'}
              note={`${decimal(server.disk_free_gb)} GB boş`}
            />
            <Meter
              label={`Veritabanı havuzu (${database.dialect})`}
              value={database.pool_checked_out}
              max={database.pool_size}
              display={
                database.pool_size === null ? '–' : `${database.pool_checked_out ?? 0} / ${database.pool_size}`
              }
              tone={database.ping_ms > 200 ? 'warn' : 'ok'}
              note={facts(
                `yanıt ${formatMs(database.ping_ms)}`,
                database.connections !== null && `${database.connections} açık bağlantı`,
                database.pool_overflow !== null && `taşma ${database.pool_overflow}`,
                database.size_mb !== null && `${decimal(database.size_mb)} MB`,
              )}
            />
          </div>

        </Section>

        <Section
          title="Kapasite"
          note="Aynı anda çalışan işler. Meşgul: süreç başladığından beri 503 SERVER_BUSY dönen istek (ADR 0025)."
        >
          <div className="meters">
            {stats.capacity.map((g) => (
              <Meter
                key={g.kind}
                label={GATE_LABELS[g.kind] ?? g.kind}
                value={g.in_use}
                max={g.limit}
                display={`${g.in_use} / ${g.limit}`}
                tone={
                  g.max_waiting > 0 && g.waiting >= g.max_waiting
                    ? 'bad'
                    : g.busy > 0 || g.in_use >= g.limit
                      ? 'warn'
                      : 'ok'
                }
                note={`kuyruk ${g.waiting} / ${g.max_waiting} · ${number(g.busy)} meşgul`}
              />
            ))}
          </div>
        </Section>
      </div>

      <Section title="Oyunlar ve oyuncular" note="Veritabanından; deploy'da sıfırlanmaz.">
        <dl className="admin-stats">
          <div>
            <dt>Başlayan oyun (24 saat)</dt>
            <dd>{number(games.started_24h)}</dd>
          </div>
          <div>
            <dt>Biten oyun (24 saat)</dt>
            <dd>{number(games.finished_24h)}</dd>
          </div>
          <div>
            <dt>Son 1 saatte aktif</dt>
            <dd>{number(games.active_1h)}</dd>
          </div>
          <div>
            <dt>Hakem kararı (24 saat)</dt>
            <dd>
              {number(games.verdicts_24h)}
              <small>
                yalnız anlatı {games.narrative_only_24h} · inceleme {games.needs_review_24h}
              </small>
            </dd>
          </div>
          <div>
            <dt>Değerlendirme bekleyen</dt>
            <dd>{number(games.waiting_for_evaluation)}</dd>
          </div>
          <div className={cx(games.evaluation_failed > 0 && 'is-warn')}>
            <dt>Değerlendirmesi başarısız</dt>
            <dd>
              {games.evaluation_failed > 0 && <StatusIcon tone="warn" />}
              {number(games.evaluation_failed)}
            </dd>
          </div>
          <div>
            <dt>Ortalama oyun</dt>
            <dd>
              {games.average_game_minutes === null ? '–' : `${decimal(games.average_game_minutes)} dk`}
              <small>son 30 günde bitenler</small>
            </dd>
          </div>
          <div>
            <dt>Hesap</dt>
            <dd>
              {number(users.total)}
              <small>{number(users.registered_24h)} yeni (24 saat)</small>
            </dd>
          </div>
        </dl>
        <div className="admin-columns">
          <div className="admin-funnel">
            <h3>Huni</h3>
            <p className="muted admin-subnote">Tüm zamanlar; kayıt olanların yüzdesi.</p>
            <ol>
              {steps.map(([label, count]) => (
                <li key={label}>
                  <span className="admin-ranking__name">{label}</span>
                  <span className="admin-ranking__bar" aria-hidden="true">
                    <span style={{ width: `${funnel.registered ? (count / funnel.registered) * 100 : 0}%` }} />
                  </span>
                  <span className="admin-ranking__count">
                    {number(count)} <span className="muted">{percent(count, funnel.registered)}</span>
                  </span>
                </li>
              ))}
            </ol>
          </div>
          <Ranking
            title="En çok oynanan konular"
            rows={games.top_topics.map((t) => ({ name: t.topic_id, count: t.sessions }))}
            labels={Object.fromEntries(topicTitles)}
          />
        </div>
      </Section>

      <Section
        title="Sayfalar ve butonlar"
        note="Ad başına günlük toplam; kim olduğu tutulmaz."
        actions={
          <div className="admin-toggle" role="group" aria-label="Dönem">
            <button type="button" aria-pressed={period === 'today'} onClick={() => setPeriod('today')}>
              Bugün
            </button>
            <button type="button" aria-pressed={period === 'last_7_days'} onClick={() => setPeriod('last_7_days')}>
              Son 7 gün
            </button>
          </div>
        }
      >
        <div className="admin-columns">
          <Ranking title="En çok açılan sayfalar" rows={ui.pages} labels={PAGE_LABELS} />
          <Ranking title="En çok tıklanan butonlar" rows={ui.clicks} labels={CLICK_LABELS} />
        </div>
      </Section>
    </>
  );
}

/** Yönetim paneli (ADR 0026): yalnızca ADMIN_EMAILS'teki hesaplar; diğerlerine sayfa yok gibi görünür. */
export default function AdminPage() {
  const { user } = useAuth();
  const isAdmin = Boolean(user?.is_admin);
  const [stats, setStats] = useState<AdminStats | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [history, setHistory] = useState<Snapshot[]>([]);
  const [attempt, setAttempt] = useState(0);
  const topics = useAsync(() => (isAdmin ? api.listTopics() : Promise.resolve([])), [isAdmin]);
  const topicTitles = useMemo(
    () => new Map((topics.data ?? []).map((t) => [t.id, t.title] as [string, string])),
    [topics.data],
  );

  // Yenileme başarısız olursa son iyi sayılar ekranda kalır; üstte bir uyarı çıkar.
  useEffect(() => {
    if (!isAdmin) return undefined;
    let active = true;
    api
      .getAdminStats()
      .then((next) => {
        if (!active) return;
        setStats(next);
        setError(null);
        setHistory((list) =>
          list.length && list[list.length - 1].at === next.generated_at
            ? list
            : [...list, { at: next.generated_at, cpu: next.server.cpu_percent, online: next.users.online }].slice(
                -HISTORY_POINTS,
              ),
        );
      })
      .catch((err: unknown) => {
        if (active) setError(toUserMessage(err));
      });
    return () => {
      active = false;
    };
  }, [isAdmin, attempt]);

  useEffect(() => {
    if (!isAdmin) return undefined;
    const timer = window.setInterval(() => {
      if (!document.hidden) setAttempt((n) => n + 1);
    }, REFRESH_MS);
    return () => window.clearInterval(timer);
  }, [isAdmin]);

  if (!isAdmin) {
    return (
      <EmptyState
        title="Sayfa bulunamadı"
        description="Aradığınız sayfa yok ya da taşınmış olabilir."
        action={
          <Link to="/" className="btn btn--primary">
            Panele dön
          </Link>
        }
      />
    );
  }

  const reload = () => setAttempt((n) => n + 1);

  return (
    <div className="page admin">
      <header className="admin__head">
        <div>
          <p className="eyebrow">Yönetim</p>
          <h1 id="admin-title" className="admin__title">
            Sistem durumu
          </h1>
        </div>
        <div className="admin__meta">
          {stats && (
            <p>
              <span className={cx('live', error && 'live--stale')}>
                <i aria-hidden="true" />
                {error ? 'Yenilenemedi' : 'Canlı'}
              </span>
              <span>Son güncelleme {clockTime(stats.generated_at)}</span>
              <span>Süreç {duration(stats.started_at, stats.generated_at)} önce başladı</span>
              <span>{REFRESH_MS / 1000} sn'de bir yenilenir</span>
            </p>
          )}
          <button type="button" className="btn btn--secondary btn--sm" onClick={reload}>
            Şimdi yenile
          </button>
        </div>
      </header>

      {!stats && !error && <LoadingState label="Sayılar yükleniyor…" />}
      {!stats && error && <ErrorState message={error} onRetry={reload} />}
      {stats && error && (
        <p className="admin-stale" role="alert">
          <StatusIcon tone="warn" />
          Son yenileme başarısız: {error} Aşağıdaki sayılar {clockTime(stats.generated_at)} itibarıyla.
        </p>
      )}
      {stats && <Dashboard stats={stats} history={history} topicTitles={topicTitles} />}
    </div>
  );
}
