import { describe, expect, it } from 'vitest';
import { MOCK_TOPICS } from '../../../mocks/mockData';
import type { Session } from '../../../types/api';
import { buildSeats, holdMsFor, isLit, metricFill, shotFor, turnOrder, turnRole } from './stageModel';

function session(status: Session['status']): Session {
  return {
    session_no: 1,
    topic: MOCK_TOPICS[0],
    player_side: 'for',
    status,
    next_speaker: null,
    rounds_played: 0,
    max_rounds: 3,
    turns: [],
    verdict_available: false,
    adopted_side: null,
  };
}

describe('stage model', () => {
  it('points the camera at whoever has the floor', () => {
    expect(shotFor(session('choosing_side'), null, null)).toBe('wide');
    expect(shotFor(session('awaiting_player'), null, null)).toBe('player');
    expect(shotFor(session('awaiting_opponent'), null, null)).toBe('opponent');
    expect(shotFor(session('awaiting_player'), 'send', 'metin')).toBe('player');
    expect(shotFor(session('awaiting_evaluation'), null, null)).toBe('judge');
    expect(shotFor(session('awaiting_player'), 'evaluate', null)).toBe('judge');
  });

  it('lets the side "for" open and alternates turns', () => {
    expect(turnOrder(3, 'for')).toEqual(['player', 'opponent', 'player', 'opponent', 'player', 'opponent']);
    expect(turnOrder(2, 'against')).toEqual(['opponent', 'player', 'opponent', 'player']);
    expect([0, 1, 2, 3, 4, 5].map((i) => turnRole(i, 6))).toEqual([
      'Açılış',
      'Açılış',
      'II. tur',
      'II. tur',
      'Kapanış',
      'Kapanış',
    ]);
  });

  it('holds on a long answer longer, within limits', () => {
    expect(holdMsFor('kısa')).toBe(7000);
    expect(holdMsFor('a'.repeat(340))).toBe(20000);
    expect(holdMsFor('a'.repeat(5000))).toBe(30000);
  });

  it('lights the share of seats that matches each metric', () => {
    expect(metricFill({ id: 'b', name: 'B', value: 25, min: 0, max: 100 })).toBe(0.25);
    expect(metricFill({ id: 'b', name: 'B', value: 140, min: 0, max: 100 })).toBe(1);

    const seats = buildSeats([30, 40, 50], 3);
    expect(seats).toHaveLength(120);
    expect(new Set(seats.map((s) => s.sector))).toEqual(new Set([0, 1, 2]));
    const fills = [0, 0.5, 1];
    for (const [sector, fill] of fills.entries()) {
      const own = seats.filter((s) => s.sector === sector);
      const lit = own.filter((s) => isLit(s, fills)).length / own.length;
      expect(lit).toBeCloseTo(fill, 1);
    }
  });
});
