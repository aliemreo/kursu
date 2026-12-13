import { describe, expect, it } from 'vitest';
import type { ResearchHit } from '../types/api';
import {
  citationText,
  highlight,
  parseStudyQuery,
  partyLabel,
  speakerLabel,
  studySearchParams,
} from './research';

const hit: ResearchHit = {
  speech_id: 'tbmm-2016-02-03sit01spe0042',
  passage_id: 'tbmm-2016-02-03sit01spe0042-c01',
  date: '2016-02-03',
  speaker: 'Bakan',
  speaker_name: 'Naci Ağbal',
  party: 'AKP',
  side: 'government',
  topic: 'labor',
  excerpt: 'Asgari ücret net 1.300 liraya çıktı.',
  passage: 'Asgari ücret net 1.300 liraya çıktı. Devam.',
  para_ids: ['tbmm-2016-02-03sit01spe0042par0001'],
};

describe('Çalışma Salonu etiketleri', () => {
  it('shows name, party, role and side, and falls back to the role', () => {
    expect(speakerLabel(hit)).toBe('Naci Ağbal (AKP) · Bakan · İktidar');
    expect(speakerLabel({ ...hit, speaker_name: null, party: null, side: 'opposition', speaker: 'Milletvekili' })).toBe(
      'Milletvekili · Muhalefet',
    );
  });

  it('shows several parties as the record has them, joined by a slash', () => {
    expect(partyLabel('BDP;DBP')).toBe('BDP/DBP');
    expect(partyLabel(null)).toBeNull();
  });

  it('copies the quote with its source line', () => {
    expect(citationText(hit)).toBe(
      '«Asgari ücret net 1.300 liraya çıktı.» — Naci Ağbal (AKP), Bakan, TBMM Genel Kurulu, 3 Şubat 2016.\n' +
        'Kaynak: ParlaMint-TR 5.0 (CC BY 4.0), tbmm-2016-02-03sit01spe0042.',
    );
    expect(citationText({ ...hit, speaker_name: null, party: null, speaker: 'Milletvekili' })).toMatch(
      /^«.*» — Milletvekili, TBMM Genel Kurulu, 3 Şubat 2016\./,
    );
  });

  it('marks inflected matches of the search words, Turkish i included', () => {
    const pieces = highlight('İSTANBUL Sözleşmesi’nden çekilme kararı', 'istanbul sözleşmesi');
    expect(pieces.filter((p) => p.match).map((p) => p.text)).toEqual(['İSTANBUL', 'Sözleşmesi']);
    expect(pieces.map((p) => p.text).join('')).toBe('İSTANBUL Sözleşmesi’nden çekilme kararı');
  });
});

describe('aramanın adresi', () => {
  const topics = ['labor', 'energy'];

  it('round-trips through the address bar', () => {
    const query = {
      q: 'asgari ücret',
      topic: 'labor' as const,
      side: 'opposition' as const,
      from: '2016-01-01',
      to: '2016-12-31',
    };
    expect(parseStudyQuery(studySearchParams(query), topics)).toEqual(query);
  });

  it('drops unknown topics, bad dates and a game id that is not a UUID', () => {
    const params = new URLSearchParams('q= kanal &konu=mix&bas=2016-1-1&taraf=x&oyun_id=//evil.example&tez=maybe');
    const query = parseStudyQuery(params, topics);
    expect(query).toMatchObject({ q: 'kanal', topic: undefined, from: undefined, side: undefined });
    expect(query.gameId).toBeUndefined();
    expect(query.thesis).toBeUndefined();
  });
});
