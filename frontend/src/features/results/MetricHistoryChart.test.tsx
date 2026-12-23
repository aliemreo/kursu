import { render, screen, within } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import type { Metric, MetricChange, SessionResult } from '../../types/api';
import { MetricHistoryChart } from './MetricHistoryChart';

const metrics: Metric[] = [
  { id: 'health', name: 'Sağlık', value: 58, min: 0, max: 100 },
  { id: 'budget', name: 'Bütçe', value: 46, min: 0, max: 100 },
  { id: 'freedom', name: 'Özgürlük', value: 50, min: 0, max: 100 },
];

function change(metric_id: string, before: number, delta: number, capped = false): MetricChange {
  return {
    metric_id,
    name: metric_id,
    before,
    proposed_delta: capped ? delta * 2 : delta,
    applied_delta: delta,
    after: before + delta,
    capped,
  };
}

function session(no: number, topic: string, changes: MetricChange[]): SessionResult {
  return {
    session_no: no,
    topic_title: topic,
    player_side: 'for',
    winner: no === 1 ? 'player' : 'opponent',
    victory_strength: 'clear',
    result_kind: 'full',
    adopted_side: 'for',
    metric_changes: changes,
  };
}

describe('MetricHistoryChart', () => {
  it('shows what a single session changed, named by its topic', () => {
    render(
      <MetricHistoryChart
        metrics={[
          { ...metrics[0], value: 56 },
          { ...metrics[1], value: 46 },
          metrics[2],
        ]}
        sessions={[
          session(1, 'Okul kantini', [
            change('health', 50, 6),
            change('budget', 50, -4, true),
            change('freedom', 50, 0),
          ]),
        ]}
      />,
    );

    const table = screen.getByRole('table');
    expect(within(table).getByRole('columnheader', { name: /^I\. oturum.*Okul kantini/ })).toBeInTheDocument();
    const health = within(table).getByRole('row', { name: /Sağlık/ });
    expect(within(health).getAllByText('+6')).toHaveLength(2); // the session's cell and the net
    const budget = within(table).getByRole('row', { name: /Bütçe/ });
    expect(within(budget).getAllByText('-4')).toHaveLength(2); // the session's cell and the net
    expect(within(budget).getByText('sınır')).toBeInTheDocument();
    // A metric no session moved is shown, but as unchanged.
    expect(within(table).getByRole('row', { name: /Özgürlük/ })).toHaveClass('is-still');
    // One session has no trend to draw.
    expect(table.querySelector('.impact__trend')).toBeNull();
  });

  it('draws a trend per metric from the second session on', () => {
    render(
      <MetricHistoryChart
        metrics={metrics}
        sessions={[
          session(1, 'Okul kantini', [
            change('health', 50, 6),
            change('budget', 50, -4),
            change('freedom', 50, 0),
          ]),
          session(2, 'Toplu taşıma', [
            change('health', 56, 2),
            change('budget', 46, 0),
            change('freedom', 50, 0),
          ]),
        ]}
      />,
    );

    expect(screen.getAllByRole('columnheader', { name: /oturum/ })).toHaveLength(2);
    expect(document.querySelectorAll('.impact__trend')).toHaveLength(metrics.length);
    const health = screen.getByRole('row', { name: /Sağlık/ });
    expect(within(health).getByText('+8')).toBeInTheDocument(); // net: 50 → 58
  });

  it('explains that there is nothing to show before a session ends', () => {
    render(<MetricHistoryChart metrics={metrics} sessions={[]} />);
    expect(screen.getByText('Grafik için veri yok')).toBeInTheDocument();
  });
});
