import { describe, expect, it, vi } from 'vitest';
import { UI_CLICKS, UI_PAGES, type UiEvent } from '../types/api';
import { MAX_BATCH, Tracker, pageName } from './analytics';

describe('pageName', () => {
  it('names a page by its route template, never by the ids in the URL', () => {
    expect(pageName('/')).toBe('/');
    expect(pageName('/games/new')).toBe('/games/new');
    expect(pageName('/games/6a1f0c2e-1b2c-4d5e-8f90-123456789abc')).toBe('/games/:gameId');
    expect(pageName('/games/6a1f0c2e-1b2c-4d5e-8f90-123456789abc/results')).toBe('/games/:gameId/results');
    expect(pageName('/calisma/ara')).toBe('/calisma/ara');
    expect(pageName('/no/such/page')).toBe('not-found');
  });

  it('only ever gives names the server counts', () => {
    for (const path of ['/', '/login', '/profile', '/admin', '/games/x', '/nope']) {
      expect(UI_PAGES).toContain(pageName(path));
    }
  });
});

describe('Tracker', () => {
  function tracker() {
    const batches: UiEvent[][] = [];
    const send = vi.fn((events: UiEvent[]) => batches.push(events));
    return { tracker: new Tracker(send), batches, send };
  }

  it('sends nothing until flushed, then everything at once', () => {
    const { tracker: t, batches } = tracker();
    t.track('page', '/');
    t.track('click', 'turn-send');
    expect(batches).toEqual([]);

    t.flush();
    expect(batches).toEqual([
      [
        { kind: 'page', name: '/' },
        { kind: 'click', name: 'turn-send' },
      ],
    ]);
    t.flush();
    expect(batches).toHaveLength(1);
  });

  it('sends a full batch on its own and never more than the contract allows', () => {
    const { tracker: t, batches } = tracker();
    for (let i = 0; i < MAX_BATCH + 3; i++) t.track('page', '/');
    expect(batches).toHaveLength(1);
    expect(batches[0]).toHaveLength(MAX_BATCH);
    expect(t.pending).toBe(3);
  });

  it('counts a click on anything inside a data-track element, and only known names', () => {
    const { tracker: t, batches } = tracker();
    document.body.innerHTML = `
      <button data-track="turn-send"><span id="inside">Gönder</span></button>
      <button data-track="made-up" id="unknown">?</button>
      <button id="plain">Düz</button>`;
    t.trackClick(document.getElementById('inside'));
    t.trackClick(document.getElementById('unknown'));
    t.trackClick(document.getElementById('plain'));
    t.trackClick(null);
    t.flush();
    expect(batches).toEqual([[{ kind: 'click', name: 'turn-send' }]]);
  });
});

describe('data-track names in the components', () => {
  const sources = import.meta.glob('../**/*.tsx', { query: '?raw', import: 'default', eager: true });
  const used = new Set<string>();
  for (const source of Object.values(sources) as string[]) {
    for (const match of source.matchAll(/data-track=(?:"([a-z-]+)"|\{[^}]*\})/g)) {
      if (match[1]) used.add(match[1]);
      // {cond ? 'a' : 'b'}: only the results of the condition are names.
      for (const quoted of match[0].matchAll(/[?:]\s*'([a-z-]+)'/g)) used.add(quoted[1]);
    }
  }

  it('are all known to the server', () => {
    expect([...used].filter((name) => !(UI_CLICKS as readonly string[]).includes(name))).toEqual([]);
  });

  it('cover every button the server counts', () => {
    expect(UI_CLICKS.filter((name) => !used.has(name))).toEqual([]);
  });
});
