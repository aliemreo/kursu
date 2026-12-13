import type { Metric } from '../types/api';

/**
 * Oyuncunun kendi metriği, ülkenin değil (sözleşme 0.7.1). Hakem önermez; her kararda kazanan
 * ve zafer gücüyle değişir. Münazara salonunda ülkenin sektörleri arasında gösterilmez.
 */
export const DEBATE_PERFORMANCE = 'debate_performance';

/** Nihai skorda münazara performansının payı; kalan pay ülke metriklerinin ortalamasıdır. */
export const PERFORMANCE_WEIGHT = 0.3;

export function isCountryMetric(metric: Pick<Metric, 'id'>): boolean {
  return metric.id !== DEBATE_PERFORMANCE;
}

/** Backend'deki content.final_score'un aynısı; yalnızca mock API kullanır. */
export function finalScore(metrics: Metric[]): number {
  const country = metrics.filter(isCountryMetric);
  const mean = country.reduce((total, m) => total + m.value, 0) / Math.max(country.length, 1);
  const performance = metrics.find((m) => m.id === DEBATE_PERFORMANCE)?.value ?? 0;
  return Math.round(((1 - PERFORMANCE_WEIGHT) * mean + PERFORMANCE_WEIGHT * performance) * 10) / 10;
}
