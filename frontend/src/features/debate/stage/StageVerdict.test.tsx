import { render, screen, within } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import type { Metric, Verdict } from '../../../types/api';
import { StageVerdict, tidyQuote } from './StageVerdict';

const METRICS: Metric[] = [
  { id: 'budget', name: 'Bütçe', value: 44, min: 0, max: 100 },
  { id: 'debate_performance', name: 'Münazara performansı', value: 35, min: 0, max: 100 },
];

const VERDICT = {
  session_no: 1,
  qualitative: {
    winner: 'opponent',
    victory_strength: 'decisive',
    narrative: 'Rakibin savunması daha tutarlıydı.',
    categories: [{ category_id: 'main_benefit', choice_id: 'budget', explanation: null }],
    evidence: [{ turn_id: 't1', quote: 'Uzun vadeli etkileri yeterince değerlendirmiyor' }],
  },
  result_kind: 'full',
  adopted_side: 'against',
  rejection_reason: null,
  metric_changes: [
    { metric_id: 'budget', name: 'Bütçe', before: 50, proposed_delta: -6, applied_delta: -6, after: 44, capped: false },
    {
      metric_id: 'debate_performance',
      name: 'Münazara performansı',
      before: 50,
      proposed_delta: -15,
      applied_delta: -15,
      after: 35,
      capped: false,
    },
  ],
  judge_model: 'mock-judge',
} as unknown as Verdict;

describe('StageVerdict', () => {
  it('shows the result, the reasoning, the metric bars and the next step', () => {
    render(
      <StageVerdict
        verdict={VERDICT}
        topicTitle="Yenilenebilir enerji"
        playerSide="for"
        metrics={METRICS}
        next={{ note: 'Sıradaki: II. oturum', action: <button type="button">Sonraki oturuma geç</button> }}
      />,
    );
    expect(screen.getByRole('heading', { name: 'Rakip kazandı' })).toBeInTheDocument();
    expect(screen.getByText('Oturum I · Yenilenebilir enerji · Tarafınız: Lehinde')).toBeInTheDocument();
    expect(screen.getByText('Kabul edilen politika: Aleyhinde')).toBeInTheDocument();
    // Kesik alıntı "…" ile biter.
    expect(screen.getByText('Uzun vadeli etkileri yeterince değerlendirmiyor…')).toBeInTheDocument();

    const country = screen.getByRole('list', { name: 'Metrik değişimleri' });
    const budget = within(country).getByRole('listitem');
    expect(budget).toHaveTextContent('Bütçe');
    expect(budget).toHaveTextContent('50 → 44');
    expect(budget).toHaveTextContent('-6');
    expect(budget).toHaveClass('is-down');
    expect(budget.style.getPropertyValue('--from')).toBe('50.0%');
    expect(budget.style.getPropertyValue('--to')).toBe('44.0%');

    const performance = screen.getByRole('list', { name: 'Münazara performansı' });
    expect(performance).toHaveTextContent('50 → 35');
    expect(screen.getByRole('button', { name: 'Sonraki oturuma geç' })).toBeInTheDocument();
  });

  it('shows a Turkish sentence, not the English rejection reason', () => {
    const reason = "Change -1.0 for 'budget' goes against the 'for' side's policy: propose 0 or less";
    const { container } = render(
      <StageVerdict
        verdict={{ ...VERDICT, result_kind: 'narrative_only', rejection_reason: reason }}
        topicTitle="Yenilenebilir enerji"
        playerSide="for"
        metrics={METRICS}
        next={{ note: '', action: null }}
      />,
    );
    expect(
      screen.getByText('Hakem geçerli bir metrik değişimi öneremedi; ülke metrikleri bu oturumda değişmedi.'),
    ).toBeInTheDocument();
    expect(container).not.toHaveTextContent(reason);
    expect(container).not.toHaveTextContent('Öneri uygulanmadı');
  });

  it('marks only cut quotes', () => {
    expect(tidyQuote('Tam bir cümle.')).toBe('Tam bir cümle.');
    expect(tidyQuote('«Alıntı»')).toBe('«Alıntı»');
    expect(tidyQuote('yarım kalan bir ')).toBe('yarım kalan bir…');
  });
});
