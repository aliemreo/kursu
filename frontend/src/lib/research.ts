import type {
  ParliamentSide,
  ResearchHit,
  ResearchSearchParams,
  ResearchSpeech,
  ResearchTopic,
  Side,
} from '../types/api';

/*
 * Çalışma Salonu yardımcıları: etiketler, alıntı satırı, eşleşen kelimelerin vurgulanması ve
 * aramanın adres çubuğundaki hâli. Ekranlardan bağımsızdır, birim testleri lib.test.ts'dedir.
 */

export const PARLIAMENT_SIDE_LABELS: Record<ParliamentSide, string> = {
  government: 'İktidar',
  opposition: 'Muhalefet',
  other: 'Diğer',
};

export const SOURCE_LINE = 'Kaynak: ParlaMint-TR 5.0, CC BY 4.0';
export const COVERAGE_LINE = "Kayıtlar Kasım 2022'de biter";
export const FICTION_LINE =
  'Kürsü kurgusal bir eğitim simülasyonudur; buradaki konuşmalar oyunun rakibine veya hakemine verilmez.';
export const TRANSPARENCY_LINE =
  'Metinler tutanaktaki gibidir, kısaltılmaz ve düzeltilmez. Sonuçlar her taraftan eşit sayıda gösterilir; kayıtların çoğu muhalefete aittir.';

/** Kayıttaki parti değeri ekranda: "BDP;DBP" → "BDP/DBP". */
export function partyLabel(party: string | null): string | null {
  return party ? party.split(';').join('/') : null;
}

type Speakerish = Pick<ResearchHit, 'speaker'> & Partial<Pick<ResearchHit, 'speaker_name' | 'party'>>;

/** "Naci Ağbal (AKP)", isim yoksa yalnızca rol: "Milletvekili". */
export function speakerName(hit: Speakerish): string {
  if (!hit.speaker_name) return hit.speaker;
  const party = partyLabel(hit.party ?? null);
  return party ? `${hit.speaker_name} (${party})` : hit.speaker_name;
}

/** "Naci Ağbal (AKP) · Bakan · İktidar"; isim yoksa "Bakan · İktidar"; taraf bilinmiyorsa yazılmaz. */
export function speakerLabel(hit: Speakerish & { side?: ParliamentSide }): string {
  const parts = hit.speaker_name ? [speakerName(hit), hit.speaker] : [hit.speaker];
  return [...parts, ...(hit.side ? [PARLIAMENT_SIDE_LABELS[hit.side]] : [])].join(' · ');
}

/** Paragraf kimliğinden konuşmanınki: "tbmm-2022-10-05sit01spe0168par0863" → "…spe0168". */
export function speechIdOf(paragraphId: string): string {
  return paragraphId.split('par', 1)[0];
}

/**
 * Konuşma panelinin açılması için gereken: bir arama sonucu ya da oyunun seçtiği bir alıntı.
 * Alıntıda konuşmacının adı, partisi ve tarafı yoktur; panel bunları konuşmanın kendisinden alır.
 */
export type SpeechSource = Pick<ResearchHit, 'speech_id' | 'para_ids' | 'speaker'> &
  Partial<Pick<ResearchHit, 'date' | 'speaker_name' | 'party' | 'side' | 'topic'>>;

export function longDate(iso: string): string {
  // Tarih saat dilimine göre kaymasın diye öğle saatiyle okunur.
  return new Date(`${iso}T12:00:00`).toLocaleDateString('tr-TR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  });
}

/**
 * Panoya kopyalanan alıntı:
 * «…» — Ad Soyad (Parti), Milletvekili, TBMM Genel Kurulu, 3 Şubat 2016.
 * Kaynak: ParlaMint-TR 5.0 (CC BY 4.0), tbmm-2016-02-03sit01spe0042.
 */
export function citationText(hit: Pick<ResearchHit, 'excerpt' | 'date' | 'speech_id'> & Speakerish): string {
  const who = hit.speaker_name ? `${speakerName(hit)}, ${hit.speaker}` : hit.speaker;
  return (
    `«${hit.excerpt}» — ${who}, TBMM Genel Kurulu, ${longDate(hit.date)}.\n` +
    `Kaynak: ParlaMint-TR 5.0 (CC BY 4.0), ${hit.speech_id}.`
  );
}

/* ---------- Kelime vurgulama ---------- */

const fold = (text: string) => text.replace(/İ/g, 'i').replace(/I/g, 'ı').toLocaleLowerCase('tr');
const STOPWORDS = new Set(
  've ile bir bu şu o da de ki mi mı mu mü için gibi kadar daha çok en ama fakat ancak veya ya hem ne nasıl neden hangi olan olarak var yok değil her tüm ise diye sonra önce göre karşı'.split(
    ' ',
  ),
);

/** Aramadaki içerik kelimelerinin ilk beş harfi; arşivin BM25 eşleşmesiyle aynı kural. */
export function queryStems(query: string): Set<string> {
  const words = fold(query).match(/[\p{L}\p{N}]+/gu) ?? [];
  return new Set(words.filter((w) => w.length >= 3 && !STOPWORDS.has(w)).map((w) => w.slice(0, 5)));
}

export interface TextPiece {
  text: string;
  match: boolean;
}

/** Metni, aramayla eşleşen kelimeler işaretli parçalara böler. */
export function highlight(text: string, query: string): TextPiece[] {
  const stems = queryStems(query);
  if (stems.size === 0) return [{ text, match: false }];
  const pieces: TextPiece[] = [];
  let last = 0;
  for (const m of text.matchAll(/[\p{L}\p{N}]+/gu)) {
    if (!stems.has(fold(m[0]).slice(0, 5))) continue;
    if (m.index > last) pieces.push({ text: text.slice(last, m.index), match: false });
    pieces.push({ text: m[0], match: true });
    last = m.index + m[0].length;
  }
  if (last < text.length) pieces.push({ text: text.slice(last), match: false });
  return pieces;
}

/* ---------- Adres çubuğu ---------- */

/** Aramanın adresteki hâli: geri tuşu ve paylaşılan bağlantı aynı sonucu açar. */
export interface StudyQuery {
  q: string;
  topic?: ResearchTopic;
  side?: ParliamentSide;
  from?: string;
  to?: string;
  /** Oyundan gelindiyse oyun konusu, seçilen tez ve dönülecek oyun. */
  gameTopic?: string;
  thesis?: Side;
  gameId?: string;
}

const SIDE_PARAMS: Record<string, ParliamentSide> = {
  iktidar: 'government',
  muhalefet: 'opposition',
  diger: 'other',
};
const SIDE_SLUGS: Record<ParliamentSide, string> = {
  government: 'iktidar',
  opposition: 'muhalefet',
  other: 'diger',
};
const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export function parseStudyQuery(params: URLSearchParams, topics: readonly string[]): StudyQuery {
  const date = (key: string) => {
    const value = params.get(key) ?? '';
    return ISO_DATE.test(value) ? value : undefined;
  };
  const topic = params.get('konu') ?? '';
  const thesis = params.get('tez');
  const gameId = params.get('oyun_id') ?? '';
  return {
    q: (params.get('q') ?? '').trim(),
    topic: topics.includes(topic) ? (topic as ResearchTopic) : undefined,
    side: SIDE_PARAMS[params.get('taraf') ?? ''],
    from: date('bas'),
    to: date('bit'),
    gameTopic: params.get('oyun') ?? undefined,
    thesis: thesis === 'for' || thesis === 'against' ? thesis : undefined,
    gameId: UUID.test(gameId) ? gameId : undefined,
  };
}

export function studySearchParams(query: StudyQuery): URLSearchParams {
  const params = new URLSearchParams();
  const set = (key: string, value: string | undefined) => value && params.set(key, value);
  set('q', query.q);
  set('konu', query.topic);
  set('taraf', query.side && SIDE_SLUGS[query.side]);
  set('bas', query.from);
  set('bit', query.to);
  set('oyun', query.gameTopic);
  set('tez', query.thesis);
  set('oyun_id', query.gameId);
  return params;
}

export function studyUrl(query: StudyQuery): string {
  return `/calisma/ara?${studySearchParams(query).toString()}`;
}

export function toSearchParams(query: StudyQuery, k = 5): ResearchSearchParams {
  return {
    q: query.q,
    topic: query.topic,
    side: query.side,
    date_from: query.from,
    date_to: query.to,
    k,
  };
}

/** Konuşma görünümünde, bulunan bölümün paragrafları işaretlenir. */
export function isMatchedParagraph(speech: ResearchSpeech, paragraphId: string, paraIds: string[]) {
  return speech.paragraphs.length > 1 && paraIds.includes(paragraphId);
}
