import { describe, expect, it } from 'vitest';
import { MOCK_TOPICS } from '../../../mocks/mockData';
import type { Session } from '../../../types/api';
import { buildSeats, createFrameGate, holdMsFor, isLit, metricFill, shotFor, turnOrder, turnRole } from './stageModel';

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

describe('createFrameGate', () => {
  /** `hz` tazelemeli bir ekranda `seconds` boyunca kaç kare çizilir; zamanlar mikrosaniyeye yuvarlanır. */
  function framesAt(hz: number, seconds: number, jitterMs = 0) {
    const gate = createFrameGate(60);
    let drawn = 0;
    const ticks = Math.round(hz * seconds);
    for (let i = 0; i < ticks; i++) {
      const jitter = jitterMs * Math.sin(i * 1.7);
      const now = Math.round((1000 + (i * 1000) / hz + jitter) * 1000) / 1000;
      if (gate(now)) drawn++;
    }
    return { drawn, ticks };
  }

  it.each([120, 144, 165, 240])('draws about 60 frames a second on a %i Hz display', (hz) => {
    const { drawn } = framesAt(hz, 10);
    expect(drawn).toBeGreaterThanOrEqual(590);
    expect(drawn).toBeLessThanOrEqual(601);
  });

  it('draws every frame on a 60 Hz display, also with timing jitter', () => {
    expect(framesAt(60, 10).drawn).toBe(600);
    expect(framesAt(60, 10, 0.6).drawn).toBe(600);
  });

  it('does not catch up on missed frames after a long gap', () => {
    const gate = createFrameGate(60);
    expect(gate(0)).toBe(true);
    expect(gate(5000)).toBe(true);
    expect(gate(5004)).toBe(false);
    expect(gate(5016.7)).toBe(true);
  });
});
