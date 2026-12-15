import { render } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { CHAMBER_SIZE, ChamberSeats } from './ChamberSeats';
import { titleFor } from './LeaderboardPage';

describe('Sıralama', () => {
  it('gives the Başkanlık Divanı titles in TBMM order', () => {
    expect(titleFor(1)).toBe('Meclis Başkanı');
    expect([2, 5].map(titleFor)).toEqual(['Başkanvekili', 'Başkanvekili']);
    expect([6, 8].map(titleFor)).toEqual(['İdare Amiri', 'İdare Amiri']);
    expect([9, 15].map(titleFor)).toEqual(['Kâtip Üye', 'Kâtip Üye']);
    expect(titleFor(16)).toBe('Milletvekili');
  });

  it('seats one player per chair and marks the signed-in player', () => {
    const entries = [
      { rank: 1, username: 'a', best_score: 80 },
      { rank: 2, username: 'me', best_score: 70 },
      { rank: 3, username: 'c', best_score: 60 },
    ];
    const { container } = render(<ChamberSeats entries={entries} me="me" />);
    expect(container.querySelectorAll('.chamber-seats__seat')).toHaveLength(CHAMBER_SIZE);
    expect(container.querySelectorAll('.is-taken')).toHaveLength(3);
    expect(container.querySelector('.is-me title')?.textContent).toBe('2. me · 70');
  });
});
