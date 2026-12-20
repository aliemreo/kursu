import { useId, useState } from 'react';
import { cx } from '../../../lib/cx';
import { formatDelta } from '../../../lib/labels';
import { isCountryMetric } from '../../../lib/score';
import type { Metric } from '../../../types/api';
import { metricFill } from './stageModel';

interface MetricsPanelProps {
  metrics: Metric[];
  /** Karar sonrası metriğin değişimi; yoksa undefined. */
  deltaOf: (id: string) => number | undefined;
  /** Açık başlasın mı; verilmezse dar ekranda kapalı, genişte açık. */
  defaultOpen?: boolean;
}

const NARROW = '(max-width: 760px)';

/**
 * Ülke göstergeleri ve münazara performansı: her metrik aralığı içinde bir çubukla gösterilir,
 * karar sonrası değişim yanında durur. Dar ekranda kapalı başlar.
 */
export function MetricsPanel({ metrics, deltaOf, defaultOpen }: MetricsPanelProps) {
  const listId = useId();
  const [open, setOpen] = useState(() => defaultOpen ?? !window.matchMedia?.(NARROW).matches);
  const country = metrics.filter(isCountryMetric);
  const performance = metrics.filter((m) => !isCountryMetric(m));
  const changed = metrics.filter((m) => (deltaOf(m.id) ?? 0) !== 0).length;

  return (
    <section className={cx('mpanel', open && 'is-open')} aria-label="Metrikler" data-tour="stage-metrics">
      <button
        type="button"
        className="mpanel__toggle"
        aria-expanded={open}
        aria-controls={listId}
        onClick={() => setOpen(!open)}
      >
        <span>Ülke göstergeleri</span>
        {changed > 0 && <span className="mpanel__badge">{changed} değişim</span>}
        <i aria-hidden="true" />
      </button>
      <div id={listId} className="mpanel__body" hidden={!open}>
        <ul className="mpanel__list">
          {country.map((m) => (
            <MetricRow key={m.id} metric={m} delta={deltaOf(m.id)} />
          ))}
        </ul>
        {performance.length > 0 && (
          <ul className="mpanel__list mpanel__list--performance">
            {performance.map((m) => (
              <MetricRow key={m.id} metric={m} delta={deltaOf(m.id)} />
            ))}
          </ul>
        )}
      </div>
    </section>
  );
}

function MetricRow({ metric, delta }: { metric: Metric; delta: number | undefined }) {
  const value = Math.round(metric.value);
  return (
    <li className={cx('mrow', !!delta && (delta > 0 ? 'is-up' : 'is-down'))}>
      <span className="mrow__name">{metric.name}</span>
      <b className="mrow__value">{value}</b>
      {delta !== undefined && delta !== 0 && (
        <em className="mrow__delta" aria-label={`değişim ${formatDelta(delta)}`}>
          {formatDelta(delta)}
        </em>
      )}
      <span className="mrow__bar" aria-hidden="true">
        <i style={{ width: `${(metricFill(metric) * 100).toFixed(1)}%` }} />
      </span>
    </li>
  );
}
