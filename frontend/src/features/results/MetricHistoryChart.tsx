import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import { EmptyState } from '../../components/ui/EmptyState';
import type { Metric, SessionResult } from '../../types/api';

/**
 * Çizgi renkleri sitenin paletinden, CSS değişkenlerinden okunur (tek kaynak). Metrik listesi
 * yapılandırılabilir olduğu için sırayla atanır; parti çağrıştıran renkler (turuncu, mor vb.) yoktur.
 * Değişkenler okunamazsa (ör. testlerde stil yüklenmez) aynı değerler kullanılır.
 */
const METRIC_TOKENS: [string, string][] = [
  ['--wine', '#722b3c'],
  ['--gold', '#b59a68'],
  ['--side-gov', '#3d5a6c'],
  ['--side-opp', '#6b4a33'],
  ['--up-deep', '#6f8f66'],
  ['--gold-deep', '#7a6338'],
  ['--down-deep', '#a0525b'],
  ['--night-600', '#4a1f29'],
  ['--side-gov-light', '#9bb9cc'],
  ['--muted', '#7a6a5c'],
  // Katalog 3.0'da metrik sayısı arttı (main #56); on birinci çizgi de kendi rengini alır.
  ['--ink', '#252321'],
];

function tokens(): { lines: string[]; grid: string; axis: string } {
  const style = typeof window === 'undefined' ? null : getComputedStyle(document.documentElement);
  const read = (name: string, fallback: string) => style?.getPropertyValue(name).trim() || fallback;
  return {
    lines: METRIC_TOKENS.map(([name, fallback]) => read(name, fallback)),
    grid: read('--line', '#ddd1bd'),
    axis: read('--muted', '#7a6a5c'),
  };
}

interface MetricHistoryChartProps {
  metrics: Metric[];
  sessions: SessionResult[];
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

  const point = (name: string, pick: 'before' | 'after', session: SessionResult) => ({
    name,
    ...Object.fromEntries(session.metric_changes.map((c) => [c.metric_id, c[pick]])),
  });

  const data = [
    point('Başlangıç', 'before', sessions[0]),
    ...sessions.map((s) => point(`Oturum ${s.session_no}`, 'after', s)),
  ];
  const colors = tokens();
  const min = Math.min(...metrics.map((m) => m.min));
  const max = Math.max(...metrics.map((m) => m.max));

  return (
    <div
      className="chart"
      role="img"
      aria-label="Oyun metriklerinin oturumlara göre değişimini gösteren çizgi grafiği"
    >
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={data} margin={{ top: 8, right: 16, bottom: 8, left: 0 }}>
          <CartesianGrid strokeDasharray="3 3" stroke={colors.grid} />
          <XAxis dataKey="name" stroke={colors.axis} />
          <YAxis domain={[min, max]} stroke={colors.axis} />
          <Tooltip />
          <Legend />
          {metrics.map((metric, index) => (
            <Line
              key={metric.id}
              type="monotone"
              dataKey={metric.id}
              name={metric.name}
              stroke={colors.lines[index % colors.lines.length]}
              strokeWidth={2}
              dot={{ r: 4 }}
              isAnimationActive={false}
            />
          ))}
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
