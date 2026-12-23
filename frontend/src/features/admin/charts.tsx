import { useId, useState, type KeyboardEvent, type PointerEvent, type ReactNode } from 'react';
import { cx } from '../../lib/cx';

/*
 * Yönetim panelinin grafikleri. Kütüphane yok: işaretler SVG ya da düz HTML, eksen yazıları HTML
 * (SVG `preserveAspectRatio="none"` ile esner, yazılar esnemez). Boyut ölçülmez, her şey yüzde
 * ile yerleşir; jsdom'da da çizilir. Her grafiğin tablo görünümü vardır, değer yalnızca ipucunda
 * kalmaz.
 */

export type Tone = 'ok' | 'warn' | 'bad' | undefined;

/** 0'dan `max`'a 3-5 "yuvarlak" çizgi değeri (0, 10, 20 / 0, 250, 500…). */
export function niceTicks(max: number, count = 4): number[] {
  if (!(max > 0)) return [0, 1];
  const rough = max / count;
  const power = 10 ** Math.floor(Math.log10(rough));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * power).find((s) => s >= rough) ?? 10 * power;
  const ticks: number[] = [];
  for (let v = 0; v < max + step * 0.999; v += step) ticks.push(Number(v.toFixed(6)));
  return ticks;
}

const clock = (iso: string) =>
  new Date(iso).toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' });

export interface MinutePoint {
  /** Dakikanın başı, ISO. */
  minute: string;
  /** Bu dakikada ölçüm yoksa null: çizgi kopar, çubuk çizilmez. */
  value: number | null;
  /** O dakikadaki 5xx sayısı; yalnızca istek grafiğinde. */
  errors?: number;
}

interface TimeChartProps {
  title: string;
  /** Başlığın yanında duran kısa özet (en yüksek, ortalama…). */
  summary?: ReactNode;
  points: MinutePoint[];
  kind: 'columns' | 'line';
  format: (v: number) => string;
  /** Tablo başlığı ve ipucu satırı için değerin adı. */
  valueLabel: string;
  /** Hedef çizgisi: adı ve değeri ucunda yazar. */
  target?: { value: number; label: string };
}

/**
 * Son bir saatin dakikalık grafiği: gerçek zaman ekseni (boş dakikalar boş kalır), yatay kılavuz
 * çizgileri, isteğe bağlı hedef çizgisi, fareyle ve klavyeyle (← →) dakika dakika okunur.
 */
export function TimeChart({ title, summary, points, kind, format, valueLabel, target }: TimeChartProps) {
  const [active, setActive] = useState<number | null>(null);
  const titleId = useId();
  const values = points.map((p) => p.value ?? 0);
  const peak = Math.max(0, ...values);
  // Hedef ancak değerler ona yaklaşınca çizilir; yoksa her şey tabanda ezilirdi.
  const showTarget = target !== undefined && peak >= target.value / 2;
  const ticks = niceTicks(Math.max(showTarget ? target.value : 0, peak, kind === 'columns' ? 4 : 1));
  const top = ticks[ticks.length - 1];
  const n = points.length;
  const yPct = (v: number) => 100 - (v / top) * 100;
  const xPct = (i: number) => ((i + 0.5) / n) * 100;
  // Saat etiketleri yuvarlak dakikalarda (…:00, :15, :30); her dakika kaymazlar.
  const labelEvery = n > 40 ? 15 : n > 20 ? 10 : 5;
  const onTick = (iso: string) => Math.floor(Date.parse(iso) / 60_000) % labelEvery === 0;

  const pick = (event: PointerEvent<HTMLDivElement>) => {
    const box = event.currentTarget.getBoundingClientRect();
    if (!box.width) return;
    const i = Math.floor(((event.clientX - box.left) / box.width) * n);
    setActive(Math.min(n - 1, Math.max(0, i)));
  };
  const onKey = (event: KeyboardEvent<HTMLDivElement>) => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    const from = active ?? n - 1;
    setActive(Math.min(n - 1, Math.max(0, from + (event.key === 'ArrowRight' ? 1 : -1))));
  };

  // Çizgi: ölçümü olan ardışık dakikalar tek parça, aradaki boşlukta kopar.
  const segments: string[] = [];
  if (kind === 'line') {
    let current: string[] = [];
    points.forEach((p, i) => {
      if (p.value === null) {
        if (current.length) segments.push(current.join(' '));
        current = [];
      } else current.push(`${xPct(i).toFixed(2)},${yPct(p.value).toFixed(2)}`);
    });
    if (current.length) segments.push(current.join(' '));
  }
  const lastIndex = points.map((p) => p.value !== null).lastIndexOf(true);
  const errorMinutes = points.filter((p) => (p.errors ?? 0) > 0);
  const shown = active !== null ? points[active] : null;
  const empty = points.every((p) => p.value === null || (kind === 'columns' && p.value === 0));

  if (empty) {
    return (
      <figure className="tchart" aria-labelledby={titleId}>
        <figcaption className="tchart__head">
          <span id={titleId} className="tchart__title">
            {title}
          </span>
        </figcaption>
        <p className="tchart__empty">Bu aralıkta ölçüm yok.</p>
      </figure>
    );
  }

  return (
    <figure className="tchart" aria-labelledby={titleId}>
      <figcaption className="tchart__head">
        <span id={titleId} className="tchart__title">
          {title}
        </span>
        {summary && <span className="tchart__summary">{summary}</span>}
      </figcaption>

      <div className="tchart__frame">
        <div className="tchart__yaxis" aria-hidden="true">
          {ticks.map((t) => (
            <span key={t} style={{ top: `${yPct(t)}%` }}>
              {format(t)}
            </span>
          ))}
        </div>

        <div
          className="tchart__plot"
          role="img"
          aria-label={`${title}: ${valueLabel} dakika dakika; ok tuşlarıyla okunur, değerler aşağıdaki tabloda`}
          tabIndex={0}
          onPointerMove={pick}
          onPointerDown={pick}
          onPointerLeave={() => setActive(null)}
          onFocus={() => setActive(lastIndex >= 0 ? lastIndex : n - 1)}
          onBlur={() => setActive(null)}
          onKeyDown={onKey}
        >
          {ticks.map((t) => (
            <i key={t} className="tchart__grid" style={{ top: `${yPct(t)}%` }} />
          ))}

          {kind === 'columns' && (
            <div className="tchart__columns">
              {points.map((p, i) => (
                <span key={p.minute} className={cx('tchart__slot', active === i && 'is-active')}>
                  {p.value !== null && p.value > 0 && (
                    <span className="tchart__col" style={{ height: `${(p.value / top) * 100}%` }} />
                  )}
                </span>
              ))}
            </div>
          )}

          {kind === 'line' && (
            <svg className="tchart__svg" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
              {segments.map((s) => (
                <polyline key={s} points={s} />
              ))}
            </svg>
          )}
          {kind === 'line' &&
            lastIndex >= 0 &&
            active === null &&
            points[lastIndex].value !== null && (
              <span
                className="tchart__dot"
                style={{ left: `${xPct(lastIndex)}%`, top: `${yPct(points[lastIndex].value as number)}%` }}
              />
            )}

          {showTarget && target && (
            <span className="tchart__target" style={{ top: `${yPct(target.value)}%` }}>
              <em>
                {target.label} {format(target.value)}
              </em>
            </span>
          )}

          {errorMinutes.map((p) => {
            const i = points.indexOf(p);
            return (
              <span key={p.minute} className="tchart__error" style={{ left: `${xPct(i)}%` }} aria-hidden="true">
                ▲
              </span>
            );
          })}

          {shown && active !== null && (
            <>
              <i className="tchart__cross" style={{ left: `${xPct(active)}%` }} />
              {kind === 'line' && shown.value !== null && (
                <span className="tchart__dot" style={{ left: `${xPct(active)}%`, top: `${yPct(shown.value)}%` }} />
              )}
              <span
                className={cx('tchart__tip', active > n * 0.6 && 'is-left')}
                style={{ left: `${xPct(active)}%` }}
                aria-hidden="true"
              >
                <strong>{shown.value === null ? 'ölçüm yok' : format(shown.value)}</strong>
                <span>
                  {valueLabel} · {clock(shown.minute)}
                </span>
                {(shown.errors ?? 0) > 0 && <span className="tchart__tip-bad">▲ {shown.errors} sunucu hatası</span>}
              </span>
            </>
          )}
        </div>

        {/* Klavyeyle gezerken okunan dakika ekran okuyucuya da söylenir. */}
        <span className="visually-hidden" aria-live="polite">
          {shown
            ? `${clock(shown.minute)}: ${shown.value === null ? 'ölçüm yok' : format(shown.value)}${
                (shown.errors ?? 0) > 0 ? `, ${shown.errors} sunucu hatası` : ''
              }`
            : ''}
        </span>

        <div className="tchart__xaxis" aria-hidden="true">
          {points.map((p, i) =>
            onTick(p.minute) ? (
              <span key={p.minute} style={{ left: `${xPct(i)}%` }}>
                {clock(p.minute)}
              </span>
            ) : null,
          )}
        </div>
      </div>

      {errorMinutes.length > 0 && (
        <p className="tchart__legend">
          <span className="tchart__legend-error" aria-hidden="true">
            ▲
          </span>{' '}
          sunucu hatası (5xx) olan dakika
        </p>
      )}

      <details className="tchart__table">
        <summary>Tablo olarak göster</summary>
        <table className="admin-table">
          <thead>
            <tr>
              <th scope="col">Dakika</th>
              <th scope="col">{valueLabel}</th>
              {points.some((p) => p.errors !== undefined) && <th scope="col">5xx</th>}
            </tr>
          </thead>
          <tbody>
            {points
              .filter((p) => p.value !== null && (kind === 'line' || p.value > 0))
              .map((p) => (
                <tr key={p.minute}>
                  <td>{clock(p.minute)}</td>
                  <td>{format(p.value as number)}</td>
                  {p.errors !== undefined && <td>{p.errors}</td>}
                </tr>
              ))}
          </tbody>
        </table>
      </details>
    </figure>
  );
}

/** Gecikme şeridinin logaritmik ölçeği: 1 ms – 100 sn. */
const LOG_MIN = 0; // 10^0 = 1 ms
const LOG_MAX = 5; // 10^5 = 100 sn
export const LATENCY_TICKS = [10, 100, 1_000, 10_000];

export function logPct(ms: number): number {
  const v = Math.log10(Math.max(1, ms));
  return Math.min(100, Math.max(0, ((v - LOG_MIN) / (LOG_MAX - LOG_MIN)) * 100));
}

/** Tablo başlığındaki ölçek: 10 ms · 100 ms · 1 sn · 10 sn. */
export function LatencyScale({ format }: { format: (ms: number) => string }) {
  return (
    <span className="lstrip lstrip--scale" aria-hidden="true">
      {LATENCY_TICKS.map((t) => (
        <span key={t} style={{ left: `${logPct(t)}%` }}>
          {format(t)}
        </span>
      ))}
    </span>
  );
}

/**
 * Bir isteğin süre dağılımı tek satırda: p50'de nokta, p50'den p95'e çubuk, p99'da ince çentik.
 * Ölçek logaritmik; 12 ms ile 27 sn aynı satırda okunur. Hedef verilirse kesikli dikey çizgi.
 */
export function LatencyStrip({
  p50,
  p95,
  p99,
  target,
  tone,
}: {
  p50: number | null;
  p95: number | null;
  p99?: number | null;
  target?: number;
  tone?: Tone;
}) {
  return (
    <span className={cx('lstrip', tone && `lstrip--${tone}`)} aria-hidden="true">
      {LATENCY_TICKS.map((t) => (
        <i key={t} className="lstrip__grid" style={{ left: `${logPct(t)}%` }} />
      ))}
      {target !== undefined && <i className="lstrip__target" style={{ left: `${logPct(target)}%` }} />}
      {p50 !== null && p95 !== null && (
        <span
          className="lstrip__range"
          style={{ left: `${logPct(p50)}%`, width: `${Math.max(0.8, logPct(p95) - logPct(p50))}%` }}
        />
      )}
      {p99 != null && <i className="lstrip__p99" style={{ left: `${logPct(p99)}%` }} />}
      {p50 !== null && <span className="lstrip__p50" style={{ left: `${logPct(p50)}%` }} />}
    </span>
  );
}

/** Dolu/kapasite göstergesi: dolgu durumu taşır, iz aynı rengin açığıdır. */
export function Meter({
  label,
  value,
  max,
  display,
  note,
  tone,
}: {
  label: string;
  value: number | null;
  max: number | null;
  display: string;
  note?: ReactNode;
  tone?: Tone;
}) {
  const ratio = value === null || !max ? null : Math.min(1, Math.max(0, value / max));
  return (
    <div className={cx('meter', tone && `meter--${tone}`)}>
      <div className="meter__row">
        <span className="meter__label">{label}</span>
        <span className="meter__value">{display}</span>
      </div>
      <span
        className="meter__track"
        role="meter"
        aria-label={label}
        aria-valuemin={0}
        aria-valuemax={max ?? 0}
        aria-valuenow={value ?? 0}
        aria-valuetext={display}
      >
        {ratio !== null && <span className="meter__fill" style={{ width: `${ratio * 100}%` }} />}
      </span>
      {note && <span className="meter__note">{note}</span>}
    </div>
  );
}

/** Küçük eğilim çizgisi; sayılar başka yerde yazdığı için yalnızca görsel. */
export function Sparkline({ values, min = 0 }: { values: number[]; min?: number }) {
  if (values.length < 2 || values.every((v) => v === 0)) return null;
  const hi = Math.max(min + 1, ...values);
  const x = (i: number) => (i / (values.length - 1)) * 100;
  const y = (v: number) => 92 - ((v - min) / (hi - min)) * 84;
  const points = values.map((v, i) => `${x(i).toFixed(2)},${y(v).toFixed(2)}`).join(' ');
  return (
    <svg className="spark" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false">
      <polyline points={points} className="spark__line" />
    </svg>
  );
}
