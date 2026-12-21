import { useEffect, useMemo, useState, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { EmptyState } from '../../components/ui/EmptyState';
import { RevealTitle } from '../../components/ui/Reveal';
import { ErrorState, LoadingState } from '../../components/ui/StateViews';
import { useAsync } from '../../hooks/useAsync';
import { cx } from '../../lib/cx';
import { api } from '../../services';
import type { AdminStats, Latency, MinuteStats, NameCount, RequestKind } from '../../types/api';
import { useAuth } from '../auth/AuthContext';

/** Panel bu aralıkla yenilenir. */
export const REFRESH_MS = 15_000;
/** NFR-11: model çağırmayan isteklerin %95'i 1 sn içinde. */
export const TARGET_P95_MS = 1000;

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

/** 850 → "850 ms", 12400 → "12,4 sn"; ölçüm yoksa "–". */
export function formatMs(ms: number | null | undefined): string {
  if (ms === null || ms === undefined) return '–';
  if (ms >= 1000) return `${(ms / 1000).toLocaleString('tr-TR', { maximumFractionDigits: 1 })} sn`;
  return `${Math.round(ms).toLocaleString('tr-TR')} ms`;
}

function percent(part: number, whole: number): string {
  if (!whole) return '–';
  return `%${((100 * part) / whole).toLocaleString('tr-TR', { maximumFractionDigits: 1 })}`;
}

type Tone = 'ok' | 'warn' | 'bad' | undefined;

export function p95Tone(ms: number | null): Tone {
  if (ms === null) return undefined;
  if (ms > TARGET_P95_MS) return 'bad';
  return ms > TARGET_P95_MS / 2 ? 'warn' : 'ok';
}

function Tile({ label, value, note, tone }: { label: string; value: string; note?: string; tone?: Tone }) {
  return (
    <div className={cx('admin-tile', tone && `admin-tile--${tone}`)}>
      <span className="admin-tile__label">{label}</span>
      <strong className="admin-tile__value">{value}</strong>
      {note && <span className="admin-tile__note">{note}</span>}
    </div>
  );
}

function Section({ title, note, children }: { title: string; note?: string; children: ReactNode }) {
  return (
    <section className="admin-section" aria-label={title}>
      <header className="admin-section__head">
        <h2>{title}</h2>
        {note && <p className="muted">{note}</p>}
      </header>
      {children}
    </section>
  );
}

function MinuteBars({
  rows,
  value,
  label,
  format,
  target,
}: {
  rows: MinuteStats[];
  value: (row: MinuteStats) => number | null;
  label: string;
  format: (v: number) => string;
  target?: number;
}) {
  const values = rows.map(value);
  const peak = Math.max(1, ...values.map((v) => v ?? 0));
  // Hedef çizgisi ancak değerler ona yaklaşınca çizilir; yoksa çubuklar ezilirdi.
  const showTarget = target !== undefined && peak >= target / 2;
  const top = showTarget ? Math.max(peak, target) : peak;
  const width = 600;
  const height = 110;
  const step = rows.length ? width / rows.length : width;
  return (
    <figure className="admin-chart">
      <figcaption>
        {label} <span className="muted">· en yüksek {format(peak)}</span>
      </figcaption>
      {rows.length === 0 ? (
        <p className="muted">Bu aralıkta istek yok.</p>
      ) : (
        <svg viewBox={`0 0 ${width} ${height}`} role="img" aria-label={label} preserveAspectRatio="none">
          {values.map((v, i) => {
            const h = v ? Math.max(2, (v / top) * (height - 6)) : 0;
            return (
              <rect key={rows[i].minute} x={i * step + 1} y={height - h} width={Math.max(1, step - 2)} height={h}>
                <title>
                  {new Date(rows[i].minute).toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' })}:{' '}
                  {v === null ? '–' : format(v)}
                </title>
              </rect>
            );
          })}
          {showTarget && (
            <line
              className="admin-chart__target"
              x1={0}
              x2={width}
              y1={height - (target / top) * (height - 6)}
              y2={height - (target / top) * (height - 6)}
            />
          )}
        </svg>
      )}
    </figure>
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

function latencyNote(latency: Latency): string {
  return `${number(latency.count)} istek · p50 ${formatMs(latency.p50_ms)} · 5xx ${number(latency.errors)}`;
}

function Dashboard({ stats, topicTitles }: { stats: AdminStats; topicTitles: Map<string, string> }) {
  const [period, setPeriod] = useState<'today' | 'last_7_days'>('today');
  const { users, games, funnel, requests, server, database } = stats;
  const counted = requests.routes.filter((r) => r.kind !== 'admin');
  const total = counted.reduce((n, r) => n + r.count, 0);
  const errors = counted.reduce((n, r) => n + r.errors, 0);
  const memoryUsed =
    server.memory_total_mb !== null && server.memory_available_mb !== null
      ? server.memory_total_mb - server.memory_available_mb
      : null;
  const routes = [...requests.routes].sort((a, b) => (b.p95_ms ?? -1) - (a.p95_ms ?? -1));
  const steps: [string, number][] = [
    ['Kayıt oldu', funnel.registered],
    ['E-postasını doğruladı', funnel.verified],
    ['Oyun başlattı', funnel.started_game],
    ['Hakem kararı aldı', funnel.got_verdict],
    ['Oyun bitirdi', funnel.finished_game],
  ];
  const ui = stats.ui[period];

  return (
    <>
      <div className="admin-tiles">
        <Tile label="Çevrimiçi" value={number(users.online)} note="son 5 dakikada istek atan" />
        <Tile label="Oynayan" value={number(users.playing)} note="son 10 dakikada tur yazan" />
        <Tile
          label="Normal istek p95"
          value={formatMs(requests.ordinary.p95_ms)}
          note={`hedef ${formatMs(TARGET_P95_MS)} (NFR-11)`}
          tone={p95Tone(requests.ordinary.p95_ms)}
        />
        <Tile
          label="Sunucu hatası (5xx)"
          value={percent(errors, total)}
          note={`${number(errors)} / ${number(total)} istek`}
          tone={errors ? 'warn' : total ? 'ok' : undefined}
        />
        <Tile
          label="CPU"
          value={server.cpu_percent === null ? '–' : `%${server.cpu_percent.toLocaleString('tr-TR')}`}
          note={`${server.cpu_count} çekirdek · yük ${server.load_1m ?? '–'}`}
          tone={server.cpu_percent === null ? undefined : server.cpu_percent > 85 ? 'bad' : server.cpu_percent > 60 ? 'warn' : 'ok'}
        />
        <Tile
          label="Bellek"
          value={memoryUsed === null ? '–' : `${number(Math.round(memoryUsed))} MB`}
          note={server.memory_total_mb === null ? 'yalnızca Linux' : `toplam ${number(Math.round(server.memory_total_mb))} MB`}
        />
        <Tile
          label="Disk boş"
          value={`${server.disk_free_gb.toLocaleString('tr-TR')} GB`}
          note={`toplam ${server.disk_total_gb.toLocaleString('tr-TR')} GB`}
          tone={server.disk_free_gb / server.disk_total_gb < 0.15 ? 'bad' : 'ok'}
        />
        <Tile
          label="Veritabanı yanıtı"
          value={formatMs(database.ping_ms)}
          note={
            database.pool_size === null
              ? database.dialect
              : `havuz ${database.pool_checked_out}/${database.pool_size} kullanımda`
          }
          tone={database.ping_ms > 200 ? 'warn' : 'ok'}
        />
      </div>

      <Section title="İstekler" note={`Son ${stats.window_minutes} dakika, panelin kendi istekleri hariç.`}>
        <div className="admin-tiles admin-tiles--compact">
          <Tile label="Normal" value={formatMs(requests.ordinary.p95_ms)} note={latencyNote(requests.ordinary)} />
          <Tile label="Model bekleyen" value={formatMs(requests.model.p95_ms)} note={latencyNote(requests.model)} />
          <Tile label="Çalışma Salonu araması" value={formatMs(requests.search.p95_ms)} note={latencyNote(requests.search)} />
        </div>
        <div className="admin-charts">
          <MinuteBars rows={requests.per_minute} value={(r) => r.requests} label="Dakikada istek" format={number} />
          <MinuteBars
            rows={requests.per_minute}
            value={(r) => r.ordinary_p95_ms}
            label="Normal isteklerin p95'i"
            format={formatMs}
            target={TARGET_P95_MS}
          />
        </div>
        <div className="admin-table-wrap">
          <table className="admin-table">
            <caption className="visually-hidden">Endpoint'ler, en yavaştan</caption>
            <thead>
              <tr>
                <th scope="col">Endpoint</th>
                <th scope="col">Tür</th>
                <th scope="col">İstek</th>
                <th scope="col">5xx</th>
                <th scope="col">4xx</th>
                <th scope="col">p50</th>
                <th scope="col">p95</th>
                <th scope="col">p99</th>
              </tr>
            </thead>
            <tbody>
              {routes.map((r) => (
                <tr key={`${r.method} ${r.route}`}>
                  <td className="admin-table__route">
                    <code>
                      {r.method} {r.route}
                    </code>
                  </td>
                  <td>{KIND_LABELS[r.kind]}</td>
                  <td>{number(r.count)}</td>
                  <td className={cx(r.errors > 0 && 'admin-table__bad')}>{number(r.errors)}</td>
                  <td>{number(r.client_errors)}</td>
                  <td>{formatMs(r.p50_ms)}</td>
                  <td className={cx(r.kind === 'ordinary' && p95Tone(r.p95_ms) === 'bad' && 'admin-table__bad')}>
                    {formatMs(r.p95_ms)}
                  </td>
                  <td>{formatMs(r.p99_ms)}</td>
                </tr>
              ))}
              {routes.length === 0 && (
                <tr>
                  <td colSpan={8} className="muted">
                    Bu aralıkta istek yok.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </Section>

      <div className="admin-columns">
        <Section title="Model çağrıları" note="Deneme başına süre; başarısızlar zaman aşımı ve hatalardır.">
          <table className="admin-table">
            <thead>
              <tr>
                <th scope="col">Çağrı</th>
                <th scope="col">Sayı</th>
                <th scope="col">Başarısız</th>
                <th scope="col">p50</th>
                <th scope="col">p95</th>
              </tr>
            </thead>
            <tbody>
              {stats.models.map((m) => (
                <tr key={m.kind}>
                  <td>{MODEL_LABELS[m.kind] ?? m.kind}</td>
                  <td>{number(m.count)}</td>
                  <td className={cx(m.failures > 0 && 'admin-table__bad')}>{number(m.failures)}</td>
                  <td>{formatMs(m.p50_ms)}</td>
                  <td>{formatMs(m.p95_ms)}</td>
                </tr>
              ))}
              {stats.models.length === 0 && (
                <tr>
                  <td colSpan={5} className="muted">
                    Bu aralıkta model çağrısı yok.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </Section>

        <Section title="Kapasite" note="Meşgul: süreç başladığından beri 503 SERVER_BUSY ile dönen istek (ADR 0025).">
          <table className="admin-table">
            <thead>
              <tr>
                <th scope="col">Kapı</th>
                <th scope="col">Kullanımda</th>
                <th scope="col">Bekleyen</th>
                <th scope="col">Meşgul</th>
              </tr>
            </thead>
            <tbody>
              {stats.capacity.map((g) => (
                <tr key={g.kind}>
                  <td>{GATE_LABELS[g.kind] ?? g.kind}</td>
                  <td>
                    {g.in_use} / {g.limit}
                  </td>
                  <td>
                    {g.waiting} / {g.max_waiting}
                  </td>
                  <td className={cx(g.busy > 0 && 'admin-table__bad')}>{number(g.busy)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </Section>
      </div>

      <Section title="Oyunlar" note="Veritabanından; deploy'da sıfırlanmaz.">
        <div className="admin-tiles admin-tiles--compact">
          <Tile label="Başlayan (24 saat)" value={number(games.started_24h)} />
          <Tile label="Biten (24 saat)" value={number(games.finished_24h)} />
          <Tile label="Son 1 saatte aktif" value={number(games.active_1h)} />
          <Tile label="Hakem kararı (24 saat)" value={number(games.verdicts_24h)} note={`yalnız anlatı ${games.narrative_only_24h} · inceleme ${games.needs_review_24h}`} />
          <Tile label="Değerlendirme bekleyen" value={number(games.waiting_for_evaluation)} />
          <Tile
            label="Değerlendirmesi başarısız"
            value={number(games.evaluation_failed)}
            tone={games.evaluation_failed > 0 ? 'warn' : undefined}
          />
          <Tile
            label="Ortalama oyun"
            value={games.average_game_minutes === null ? '–' : `${games.average_game_minutes.toLocaleString('tr-TR')} dk`}
            note="son 30 günde bitenler"
          />
          <Tile label="Hesaplar" value={number(users.total)} note={`${number(users.registered_24h)} yeni (24 saat)`} />
        </div>
        <div className="admin-columns">
          <div className="admin-funnel">
            <h3>Huni</h3>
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

      <Section title="Sayfalar ve butonlar" note="Ad başına günlük toplam; kim olduğu tutulmaz.">
        <div className="admin-toggle" role="group" aria-label="Dönem">
          <button type="button" aria-pressed={period === 'today'} onClick={() => setPeriod('today')}>
            Bugün
          </button>
          <button type="button" aria-pressed={period === 'last_7_days'} onClick={() => setPeriod('last_7_days')}>
            Son 7 gün
          </button>
        </div>
        <div className="admin-columns">
          <Ranking title="En çok açılan sayfalar" rows={ui.pages} labels={PAGE_LABELS} />
          <Ranking title="En çok tıklanan butonlar" rows={ui.clicks} labels={CLICK_LABELS} />
        </div>
      </Section>

      <Section title="Sunucu ve veritabanı">
        <dl className="admin-facts">
          <dt>Yük ortalaması (1 / 5 / 15 dk)</dt>
          <dd>
            {server.load_1m ?? '–'} / {server.load_5m ?? '–'} / {server.load_15m ?? '–'}
          </dd>
          <dt>Swap kullanımı</dt>
          <dd>{server.swap_used_mb === null ? '–' : `${number(Math.round(server.swap_used_mb))} MB`}</dd>
          <dt>Backend süreci belleği</dt>
          <dd>{server.process_memory_mb === null ? '–' : `${number(Math.round(server.process_memory_mb))} MB`}</dd>
          <dt>Veritabanı</dt>
          <dd>{database.dialect}</dd>
          <dt>Açık bağlantı</dt>
          <dd>{database.connections ?? '–'}</dd>
          <dt>Havuz taşması</dt>
          <dd>{database.pool_overflow ?? '–'}</dd>
          <dt>Veritabanı boyutu</dt>
          <dd>{database.size_mb === null ? '–' : `${database.size_mb.toLocaleString('tr-TR')} MB`}</dd>
        </dl>
      </Section>
    </>
  );
}

/** Yönetim paneli (ADR 0026): yalnızca ADMIN_EMAILS'teki hesaplar; diğerlerine sayfa yok gibi görünür. */
export default function AdminPage() {
  const { user } = useAuth();
  const isAdmin = Boolean(user?.is_admin);
  const { data, error, loading, reload } = useAsync(
    () => (isAdmin ? api.getAdminStats() : Promise.resolve(null)),
    [isAdmin],
  );
  const topics = useAsync(() => (isAdmin ? api.listTopics() : Promise.resolve([])), [isAdmin]);
  const topicTitles = useMemo(
    () => new Map((topics.data ?? []).map((t) => [t.id, t.title] as [string, string])),
    [topics.data],
  );

  useEffect(() => {
    if (!isAdmin) return undefined;
    const timer = window.setInterval(reload, REFRESH_MS);
    return () => window.clearInterval(timer);
  }, [isAdmin, reload]);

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

  return (
    <div className="page admin">
      <section className="admin__band bleed surface-dark chamber-band chamber-band--plain" aria-labelledby="admin-title">
        <div className="admin__head">
          <p className="eyebrow eyebrow--gold">Yönetim</p>
          <RevealTitle id="admin-title" className="display" text="Sunucu ve oyun durumu" />
          <p className="lead">
            {data
              ? `Süreç ${new Date(data.started_at).toLocaleString('tr-TR')} başladı · ${new Date(
                  data.generated_at,
                ).toLocaleTimeString('tr-TR')} itibarıyla · ${REFRESH_MS / 1000} sn'de bir yenilenir`
              : 'İstekler, oyunlar, sunucu ve sayfa kullanımı.'}
          </p>
        </div>
      </section>

      <div className="admin__body">
        {!data && loading && <LoadingState label="Sayılar yükleniyor…" />}
        {error && <ErrorState message={error} onRetry={reload} />}
        {data && <Dashboard stats={data} topicTitles={topicTitles} />}
      </div>
    </div>
  );
}
