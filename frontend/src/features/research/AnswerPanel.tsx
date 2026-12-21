import { useEffect, useState } from 'react';
import { Button } from '../../components/ui/Button';
import { cx } from '../../lib/cx';
import { isApiError, toUserMessage } from '../../lib/errors';
import { longDate, speakerLabel, speakerName, type StudyQuery } from '../../lib/research';
import { api } from '../../services';
import type { AnswerProblem, ResearchAnswer, ResearchHit } from '../../types/api';
import { copyText } from './HitCard';

const PROBLEM_LABELS: Record<AnswerProblem, string> = {
  no_source: 'Bu cümleye kaynak gösterilmedi.',
  invalid_source: 'Var olmayan bir kaynak numarası çıkarıldı.',
  unverified_quote: 'Alıntı, gösterilen konuşmada birebir bulunamadı.',
  one_side: 'İki taraftan konuşma bulundu ama özet yalnızca birine dayanıyor.',
};

export const REFUSAL_TEXT = 'Kaynaklarda bu konuda yeterli bilgi bulunamadı.';

type State =
  | { status: 'loading' }
  | { status: 'done'; answer: ResearchAnswer }
  | { status: 'error'; message: string; retry: boolean }
  | { status: 'hidden' };

interface AnswerPanelProps {
  query: StudyQuery;
  /** Aynı sorgu için arama sonuçlarının anahtarı; değişince cevap yeniden istenir. */
  queryKey: string;
  onOpenSource: (hit: ResearchHit, opener: HTMLButtonElement) => void;
}

/**
 * Soruya kısa, kaynaklı cevap (ADR 0013): yalnızca bulunan konuşmalardan yazılır; her cümlenin
 * kaynak numaraları konuşmayı açar. Sunucunun denetiminden geçmeyen ifadeler işaretli gelir.
 */
export function AnswerPanel({ query, queryKey, onOpenSource }: AnswerPanelProps) {
  const [state, setState] = useState<State>({ status: 'loading' });
  const [attempt, setAttempt] = useState(0);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    let active = true;
    setState({ status: 'loading' });
    setCopied(false);
    api
      .answerResearch({
        q: query.q,
        topic: query.topic,
        side: query.side,
        date_from: query.from,
        date_to: query.to,
      })
      .then(
        (answer) => active && setState({ status: 'done', answer }),
        (err: unknown) => {
          if (!active) return;
          // Arşiv kapalıysa sonuç alanı zaten söylüyor; panel ikinci kez söylemez.
          if (isApiError(err, 'RESEARCH_UNAVAILABLE')) setState({ status: 'hidden' });
          else
            setState({
              status: 'error',
              message: toUserMessage(err),
              retry: !isApiError(err, 'ANSWER_RATE_LIMITED'),
            });
        },
      );
    return () => {
      active = false;
    };
    // queryKey sorguyu temsil eder.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [queryKey, attempt]);

  if (state.status === 'hidden') return null;

  const answer = state.status === 'done' ? state.answer : null;
  const cited = answer
    ? [...new Set(answer.sentences.flatMap((s) => s.sources))].sort((a, b) => a - b)
    : [];

  async function copy() {
    if (!answer) return;
    setCopied(await copyText(answerText(answer)));
    window.setTimeout(() => setCopied(false), 2500);
  }

  return (
    <section className="answer" aria-labelledby="answer-title" aria-busy={state.status === 'loading'}>
      <header className="answer__head">
        <p className="eyebrow">Kısa cevap</p>
        <h2 id="answer-title" className="answer__title">
          {answer?.status === 'refused' ? 'Cevap bulunamadı' : 'Bulunan konuşmalara göre'}
        </h2>
      </header>

      {state.status === 'loading' && (
        <div className="answer__loading" role="status">
          <span className="visually-hidden">Özet yazılıyor…</span>
          <span className="skeleton" />
          <span className="skeleton" />
          <span className="skeleton skeleton--mid" />
          <p className="muted">Bulunan konuşmalar okunuyor ve özet yazılıyor (birkaç saniye)…</p>
        </div>
      )}

      {state.status === 'error' && (
        <div className="answer__error">
          <p>{state.message}</p>
          {state.retry && (
            <Button
              variant="secondary"
              className="btn--sm"
              data-track="study-answer"
              onClick={() => setAttempt((n) => n + 1)}
            >
              Özeti tekrar dene
            </Button>
          )}
        </div>
      )}

      {answer?.status === 'refused' && (
        <p className="answer__refused">
          {REFUSAL_TEXT}{' '}
          <span className="muted">
            Aşağıdaki konuşmalar sorunuzdaki kelimeleri içeriyor; yine de okuyabilirsiniz.
          </span>
        </p>
      )}

      {answer?.status === 'answered' && (
        <>
          <p className="answer__text">
            {answer.sentences.map((sentence, i) => (
              <span
                key={i}
                className={cx('answer__sentence', sentence.problems.length > 0 && 'is-flagged')}
              >
                {sentence.text}
                {sentence.sources.map((n) => (
                  <button
                    key={n}
                    type="button"
                    className="answer__cite"
                    aria-label={`Kaynak ${n}: ${speakerLabel(answer.sources[n - 1])}`}
                    onClick={(e) => onOpenSource(answer.sources[n - 1], e.currentTarget)}
                  >
                    {n}
                  </button>
                ))}
                {sentence.problems.length > 0 && (
                  <span
                    className="answer__flag"
                    role="img"
                    aria-label={sentence.problems.map((p) => PROBLEM_LABELS[p]).join(' ')}
                    title={sentence.problems.map((p) => PROBLEM_LABELS[p]).join(' ')}
                  >
                    ⚠
                  </span>
                )}{' '}
              </span>
            ))}
          </p>

          {answer.problems.length > 0 && (
            <p className="answer__warning">
              {answer.problems.includes('one_side')
                ? PROBLEM_LABELS.one_side + ' '
                : ''}
              {answer.problems.some((p) => p !== 'one_side') &&
                '⚠ işaretli ifadeler kayıtla denetimden geçmedi; kaynağını açıp kontrol edin.'}
            </p>
          )}

          <ol className="answer__sources" aria-label="Özetin dayandığı konuşmalar">
            {cited.map((n) => {
              const hit = answer.sources[n - 1];
              return (
                <li key={n}>
                  <button type="button" onClick={(e) => onOpenSource(hit, e.currentTarget)}>
                    <span className="answer__cite" aria-hidden="true">
                      {n}
                    </span>
                    <span className={`answer__source-side answer__source-side--${hit.side}`}>
                      {speakerLabel(hit)}
                    </span>
                    <span className="muted"> · {longDate(hit.date)}</span>
                  </button>
                </li>
              );
            })}
          </ol>

          <div className="answer__foot">
            <p className="answer__disclosure">
              Bu özeti bir dil modeli yalnızca yukarıdaki konuşmalardan yazdı; kaynak numaraları ve
              alıntılar kayıtla karşılaştırıldı. Yine de hata olabilir: önemli bir bilgiyi kullanmadan
              önce kaynağını açın. Bulunan konuşmalar kaydın tamamı değildir.
            </p>
            <button type="button" className="pill-btn pill-btn--on-dark" onClick={copy}>
              {copied ? '✓ Kopyalandı' : 'Özeti kaynaklarıyla kopyala'}
            </button>
          </div>
        </>
      )}
    </section>
  );
}

/** Kopyalanan özet: cümleler [n] numaralarıyla, ardından kaynak satırları. */
export function answerText(answer: ResearchAnswer): string {
  const text = answer.sentences
    .map((s) => `${s.text}${s.sources.map((n) => ` [${n}]`).join('')}`)
    .join(' ');
  const cited = [...new Set(answer.sentences.flatMap((s) => s.sources))].sort((a, b) => a - b);
  const lines = cited.map((n) => {
    const hit = answer.sources[n - 1];
    const who = hit.speaker_name ? `${speakerName(hit)}, ${hit.speaker}` : hit.speaker;
    return `[${n}] ${who}, TBMM Genel Kurulu, ${longDate(hit.date)}, ${hit.speech_id}`;
  });
  return `${text}\n\n${lines.join('\n')}\nKaynak: ParlaMint-TR 5.0 (CC BY 4.0).`;
}
