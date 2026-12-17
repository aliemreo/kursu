import type { Metric } from '../types/api';

/**
 * Oyuncunun kendi metriği, ülkenin değil (sözleşme 0.7.1). Hakem önermez; her kararda kazanan
 * ve zafer gücüyle değişir. Münazara salonunda ülkenin sektörleri arasında gösterilmez.
 */
export const DEBATE_PERFORMANCE = 'debate_performance';

/** Nihai skorda münazara performansının payı; kalan pay ülke metriklerinindir. */
export const PERFORMANCE_WEIGHT = 0.3;

/**
 * Ülke metriklerinin denge noktası (ADR 0023): bunun üstündeki her puan ABOVE_WEIGHT, altındaki
 * her puan BELOW_WEIGHT kadar sayılır. Düşen bir metrik, yükselenin kazandırdığından fazlasını
 * götürür; dengeli bir ülke en yüksek puanı alır.
 */
export const BALANCE_POINT = 50;
export const ABOVE_WEIGHT = 0.5;
export const BELOW_WEIGHT = 3;

/** Bir ülke metriğinin nihai skorda saydığı değer (backend'deki content.country_value). */
export function countryValue(value: number): number {
  const gap = value - BALANCE_POINT;
  return BALANCE_POINT + gap * (gap >= 0 ? ABOVE_WEIGHT : BELOW_WEIGHT);
}

export function isCountryMetric(metric: Pick<Metric, 'id'>): boolean {
  return metric.id !== DEBATE_PERFORMANCE;
}

/** Backend'deki content.final_score'un aynısı; yalnızca mock API kullanır. */
export function finalScore(metrics: Metric[]): number {
  const country = metrics.filter(isCountryMetric);
  const mean =
    country.reduce((total, m) => total + countryValue(m.value), 0) / Math.max(country.length, 1);
  const performance = metrics.find((m) => m.id === DEBATE_PERFORMANCE)?.value ?? 0;
  const score = (1 - PERFORMANCE_WEIGHT) * mean + PERFORMANCE_WEIGHT * performance;
  return Math.round(Math.min(100, Math.max(0, score)) * 10) / 10;
}
