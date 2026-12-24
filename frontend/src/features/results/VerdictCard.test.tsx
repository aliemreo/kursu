import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import type { Verdict } from '../../types/api';
import { VerdictCard } from './VerdictCard';

const NOTE = 'Hakem geçerli bir metrik değişimi öneremedi; ülke metrikleri bu oturumda değişmedi.';

const VERDICT: Verdict = {
  session_no: 1,
  qualitative: {
    winner: 'player',
    victory_strength: 'clear',
    narrative: 'Savunmanız daha tutarlıydı.',
    categories: [],
    evidence: [],
  },
  quantitative: null,
  result_kind: 'narrative_only',
  adopted_side: 'for',
  rejection_reason: null,
  metric_changes: [],
  judge_model: 'mock-judge',
};

describe('VerdictCard', () => {
  it('shows a Turkish sentence, not the English rejection reason', () => {
    const reason = 'The judge is unavailable: the model call failed';
    const { container } = render(
      <VerdictCard
        verdict={{ ...VERDICT, rejection_reason: reason }}
        topicTitle="Yenilenebilir enerji"
        playerSide="for"
      />,
    );
    expect(screen.getByText(NOTE)).toBeInTheDocument();
    expect(container).not.toHaveTextContent(reason);
    expect(container).not.toHaveTextContent('Öneri uygulanmadı');
  });

  it('shows no such sentence when nothing was rejected', () => {
    render(<VerdictCard verdict={VERDICT} topicTitle="Yenilenebilir enerji" playerSide="for" />);
    expect(screen.queryByText(NOTE)).not.toBeInTheDocument();
  });
});
