import type { CSSProperties, ReactNode } from 'react';
import { cx } from '../../../lib/cx';
import {
  CATEGORY_LABELS,
  CHOICE_LABELS,
  RESULT_KIND_LABELS,
  SIDE_LABELS,
  VICTORY_LABELS,
  WINNER_LABELS,
  formatDelta,
} from '../../../lib/labels';
import { isCountryMetric } from '../../../lib/score';
import { roman } from '../../../lib/roman';
import type { Metric, MetricChange, Side, Verdict } from '../../../types/api';

interface StageVerdictProps {
  verdict: Verdict;
  topicTitle: string;
  playerSide: Side | null;
  /** Metriklerin aralıkları (çubuklar için); bulunamazsa 0–100. */
  metrics: Metric[];
  /** Kartın altındaki eylem: sonraki oturum ya da oyun sonucu. */
  next: { note: string; action: ReactNode };
}

/** Alıntı cümle ortasında bitiyorsa sonuna "…" eklenir: kesik olduğu görünür. */
export function tidyQuote(quote: string): string {
  const text = quote.trim();
  return /[.!?…»"')\]]$/.test(text) ? text : `${text}…`;
}

/**
 * Sahnedeki karar: sonuç, hakemin gerekçesi ve metriklere etkisi; sahnenin diğer panelleri gibi
 * koyu cam. Geniş ekranda iki sütun: solda gerekçe, sağda metrik çubukları (önceki değerden yeni
 * değere doğru dolar). Sonuç sayfası kendi VerdictCard'ını kullanmaya devam eder.
 */
export function StageVerdict({ verdict, topicTitle, playerSide, metrics, next }: StageVerdictProps) {
  const { qualitative } = verdict;
  const won = qualitative.winner === 'player';
  const titleId = `stage-verdict-${verdict.session_no}`;
  const country = verdict.metric_changes.filter((c) => isCountryMetric({ id: c.metric_id }));
  const performance = verdict.metric_changes.filter((c) => !isCountryMetric({ id: c.metric_id }));
  const range = (id: string) => metrics.find((m) => m.id === id) ?? { min: 0, max: 100 };

  return (
    <article className={cx('sverdict', won ? 'is-won' : 'is-lost')} aria-labelledby={titleId}>
      <header className="sverdict__head">
        <p className="sverdict__meta">
          Oturum {roman(verdict.session_no)} · {topicTitle}
          {playerSide && ` · Tarafınız: ${SIDE_LABELS[playerSide]}`}
        </p>
        <div className="sverdict__result">
          <h2 id={titleId} className="sverdict__title">
            {WINNER_LABELS[qualitative.winner]}
          </h2>
          <span className="sverdict__strength">{VICTORY_LABELS[qualitative.victory_strength]}</span>
        </div>
      </header>

      <div className="sverdict__body">
        <section className="sverdict__col" aria-label="I. aşama: hakemin değerlendirmesi">
          <p className="sverdict__step">
            <span>I</span> Hakemin değerlendirmesi
          </p>
          <p className="sverdict__narrative">{qualitative.narrative}</p>

          {qualitative.categories.length > 0 && (
            <ul className="sverdict__chips" aria-label="Sonuç kategorileri">
              {qualitative.categories.map((c) => (
                <li key={c.category_id} title={c.explanation ?? undefined}>
                  <small>{CATEGORY_LABELS[c.category_id] ?? c.category_id}</small>
                  {CHOICE_LABELS[c.choice_id] ?? c.choice_id}
                </li>
              ))}
            </ul>
          )}

          {qualitative.evidence && qualitative.evidence.length > 0 && (
            <div className="sverdict__evidence">
              <p className="sverdict__label">Hakemin dayandığı alıntılar</p>
              {qualitative.evidence.map((e) => (
                <blockquote key={e.turn_id}>{tidyQuote(e.quote)}</blockquote>
              ))}
            </div>
          )}
        </section>

        <section className="sverdict__col" aria-label="II. aşama: metrik değişimleri">
          <p className="sverdict__step">
            <span>II</span> Metriklere etkisi
          </p>
          <p className="sverdict__kind">
            {RESULT_KIND_LABELS[verdict.result_kind]}
            <span className={cx('sverdict__policy', `is-${verdict.adopted_side}`)}>
              Kabul edilen politika: {SIDE_LABELS[verdict.adopted_side]}
            </span>
          </p>
          {verdict.rejection_reason && (
            <p className="sverdict__note">Öneri uygulanmadı: {verdict.rejection_reason}</p>
          )}
          <ul className="sverdict__bars" aria-label="Metrik değişimleri" data-tour="verdict-bars">
            {country.map((change, i) => (
              <DeltaBar key={change.metric_id} change={change} range={range(change.metric_id)} index={i} />
            ))}
          </ul>
          {performance.length > 0 && (
            <ul className="sverdict__bars sverdict__bars--performance" aria-label="Münazara performansı">
              {performance.map((change) => (
                <DeltaBar
                  key={change.metric_id}
                  change={change}
                  range={range(change.metric_id)}
                  index={country.length}
                />
              ))}
            </ul>
          )}
        </section>
      </div>

      <footer className="sverdict__foot">
        <div className="sverdict__next">
          <span>{next.note}</span>
          {next.action}
        </div>
        <p className="sverdict__disclaimer">
          Kurgusal oyun sonucu; gerçek politika etkileri hakkında tahmin değildir · Hakem: {verdict.judge_model}
        </p>
      </footer>
    </article>
  );
}

/** Bir metriğin değişimi: önceki değerin izi kalır, çubuk yeni değere doğru dolar. */
function DeltaBar({
  change,
  range,
  index,
}: {
  change: MetricChange;
  range: { min: number; max: number };
  index: number;
}) {
  const span = range.max > range.min ? range.max - range.min : 100;
  const pct = (v: number) => `${Math.min(100, Math.max(0, ((v - range.min) / span) * 100)).toFixed(1)}%`;
  const delta = change.applied_delta;
  const style = {
    '--from': pct(change.before),
    '--to': pct(change.after),
    '--delay': `${(0.35 + index * 0.07).toFixed(2)}s`,
  } as CSSProperties;

  return (
    <li className={cx('dbar', delta > 0 && 'is-up', delta < 0 && 'is-down')} style={style}>
      <span className="dbar__name">
        {change.name}
        {change.capped && (
          <span className="dbar__capped" title="Metriğin sınırı önerilen değişimi kesti">
            sınırlandı
          </span>
        )}
      </span>
      <span className="dbar__values">
        {Math.round(change.before)} → <b>{Math.round(change.after)}</b>
      </span>
      <em className="dbar__delta">{delta === 0 ? '0' : formatDelta(delta)}</em>
      <span className="dbar__track" aria-hidden="true">
        <i className="dbar__before" />
        <i className="dbar__fill" />
      </span>
      {change.proposed_delta !== null && change.proposed_delta !== delta && (
        <span className="dbar__proposed">önerilen {formatDelta(change.proposed_delta)}</span>
      )}
    </li>
  );
}
