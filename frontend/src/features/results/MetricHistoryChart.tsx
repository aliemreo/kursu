import type { CSSProperties } from 'react';
import { EmptyState } from '../../components/ui/EmptyState';
import { cx } from '../../lib/cx';
import { formatDelta, WINNER_LABELS } from '../../lib/labels';
import { roman } from '../../lib/roman';
import { isCountryMetric } from '../../lib/score';
import type { Metric, MetricChange, SessionResult } from '../../types/api';

/**
 * Metrik gelişimi bir etki tablosudur: satırlar metrikler, sütunlar oturumlar (konusuyla). Her
 * hücre o oturumun metriği ne kadar değiştirdiğini yazar ve sıfırdan sağa (artış, yeşil) ya da
 * sola (düşüş, kırmızı) uzanan bir çubukla gösterir. On bir çizgili bir grafik birkaç oturumda
 * hiçbir şey anlatmıyordu; tablo tek oturumda bile hangi münazaranın neyi değiştirdiğini gösterir.
 * Yön metinde de işaretle yazılır, yani renk tek başına anlam taşımaz.
 */

interface MetricHistoryChartProps {
  metrics: Metric[];
  sessions: SessionResult[];
}

/** Çubuğun uzunluğu: oyundaki en büyük değişim yarım hücreyi doldurur (sıfır ortada). */
function barStyle(delta: number, largest: number): CSSProperties {
  const half = largest === 0 ? 0 : (Math.abs(delta) / largest) * 50;
  return delta >= 0
    ? { left: '50%', width: `${half}%` }
    : { right: '50%', width: `${half}%` };
}

function changeTitle(change: MetricChange): string {
  const parts = [`${change.before} → ${change.after}`];
  if (change.capped && change.proposed_delta !== null) {
    parts.push(
      `hakem ${formatDelta(change.proposed_delta)} önerdi, metriğin sınırında ${formatDelta(change.applied_delta)} uygulandı`,
    );
  }
  return parts.join(' · ');
}

export function MetricHistoryChart({ metrics, sessions }: MetricHistoryChartProps) {
  if (sessions.length === 0 || metrics.length === 0) {
    return (
      <EmptyState
        title="Grafik için veri yok"
        description="Metrik gelişimi, en az bir oturum tamamlandığında görünür."
      />
    );
  }

  const changes = sessions.map(
    (s) => new Map(s.metric_changes.map((c) => [c.metric_id, c] as const)),
  );
  // Münazara performansı oyuncunun kendi metriğidir ve her kararda büyük adımlarla değişir: ayrı
  // bir satır grubunda, kendi ölçeğiyle gösterilir ki ülke metriklerinin çubukları ezilmesin.
  const country = metrics.filter(isCountryMetric);
  const own = metrics.filter((m) => !isCountryMetric(m));
  const largestOf = (group: Metric[]) => {
    const ids = new Set(group.map((m) => m.id));
    return Math.max(
      0,
      ...sessions.flatMap((s) =>
        s.metric_changes.filter((c) => ids.has(c.metric_id)).map((c) => Math.abs(c.applied_delta)),
      ),
    );
  };
  const anyCapped = sessions.some((s) => s.metric_changes.some((c) => c.capped));
  const showTrend = sessions.length >= 2;

  const renderRow = (metric: Metric, largest: number) => {
    const row = changes.map((byId) => byId.get(metric.id));
    const start = row.find(Boolean)?.before ?? metric.value;
    const net = metric.value - start;
    const moved = row.some((c) => c && c.applied_delta !== 0);
    return (
      <tr key={metric.id} className={cx(!moved && 'is-still')}>
        <th scope="row" className="impact__metric">
          {metric.name}
        </th>
        <td className="impact__num">{start}</td>
        {row.map((change, index) => (
          <td
            key={sessions[index].session_no}
            className="impact__cell"
            title={change ? changeTitle(change) : undefined}
          >
            <div className="impact__cellbox">
              <span className="impact__bar" aria-hidden="true">
                {change && change.applied_delta !== 0 && (
                  <span
                    className={cx(
                      'impact__fill',
                      change.applied_delta > 0 ? 'is-up' : 'is-down',
                    )}
                    style={barStyle(change.applied_delta, largest)}
                  />
                )}
              </span>
              <span className="impact__delta">
                {!change ? '—' : change.applied_delta === 0 ? '0' : formatDelta(change.applied_delta)}
                {change?.capped && <span className="impact__capped">sınır</span>}
              </span>
            </div>
          </td>
        ))}
        <td className="impact__num impact__final">
          <span className="impact__final-value">
            {showTrend && <Trend start={start} row={row} metric={metric} />}
            <strong>{metric.value}</strong>
            <span
              className={cx('delta', net > 0 && 'delta--up', net < 0 && 'delta--down')}
            >
              {net === 0 ? '±0' : formatDelta(net)}
            </span>
          </span>
        </td>
      </tr>
    );
  };

  return (
    <div className="impact">
      <div className="impact__scroll">
        <table className="impact__table">
          <caption className="visually-hidden">
            Oyun metriklerinin oturumlara göre değişimi: başlangıç değeri, her oturumun etkisi ve
            son değer
          </caption>
          <thead>
            <tr>
              <th scope="col" className="impact__metric">
                Metrik
              </th>
              <th scope="col" className="impact__num">
                Başlangıç
              </th>
              {sessions.map((s) => (
                <th key={s.session_no} scope="col" className="impact__session">
                  <span className="impact__session-no">{roman(s.session_no)}. oturum</span>
                  <span className="impact__session-topic" title={s.topic_title}>
                    {s.topic_title}
                  </span>
                  <span
                    className={cx(
                      'impact__session-winner',
                      s.winner === 'player' ? 'is-win' : 'is-loss',
                    )}
                  >
                    {WINNER_LABELS[s.winner]}
                  </span>
                </th>
              ))}
              <th scope="col" className="impact__num impact__final">
                Son
              </th>
            </tr>
          </thead>
          <tbody>{country.map((metric) => renderRow(metric, largestOf(country)))}</tbody>
          {own.length > 0 && (
            <tbody className="impact__own">
              {own.map((metric) => renderRow(metric, largestOf(own)))}
            </tbody>
          )}
        </table>
      </div>
      <p className="impact__note muted">
        Çubuklar oturumun metriğe etkisini puan olarak gösterir: sağa yeşil artış, sola kırmızı
        düşüş; en uzun çubuk oyundaki en büyük değişimdir.
        {own.length > 0 && ' Münazara performansı sizin puanınızdır; çubukları kendi ölçeğindedir.'}
        {anyCapped && ' «sınır»: hakemin önerdiği değişim metriğin sınırında kesildi.'}
      </p>
    </div>
  );
}

/** Satırın oturumlar boyunca seyri; sayılar tabloda olduğu için yalnızca görsel bir ipucu. */
function Trend({
  start,
  row,
  metric,
}: {
  start: number;
  row: (MetricChange | undefined)[];
  metric: Metric;
}) {
  const values = [start];
  for (const change of row) values.push(change ? change.after : values[values.length - 1]);

  const width = 64;
  const height = 22;
  const pad = 3;
  // Küçük oynamalar dev bir dalga gibi görünmesin: en az 10 puanlık (ya da ölçeğin) bir aralık.
  const span = Math.min(metric.max - metric.min, 10);
  const lo = Math.min(...values);
  const hi = Math.max(...values);
  const mid = (lo + hi) / 2;
  const half = Math.max((hi - lo) / 2, span / 2) || 1;
  const x = (i: number) => pad + (i * (width - 2 * pad)) / (values.length - 1);
  const y = (v: number) => height / 2 - ((v - mid) / half) * (height / 2 - pad);
  const points = values.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(' ');
  const last = values.length - 1;

  return (
    <svg
      className="impact__trend"
      width={width}
      height={height}
      viewBox={`0 0 ${width} ${height}`}
      aria-hidden="true"
      focusable="false"
    >
      <polyline points={points} fill="none" />
      <circle cx={x(last)} cy={y(values[last])} r={2.5} />
    </svg>
  );
}
