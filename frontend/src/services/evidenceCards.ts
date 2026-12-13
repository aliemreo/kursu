import { ApiError } from '../lib/errors';
import { newUuid } from '../lib/uuid';
import type { ResearchHit } from '../types/api';

/**
 * Kartlarım: oyuncunun sakladığı kanıtlar. Şimdilik bu tarayıcıda, kullanıcıya göre ayrı
 * tutulur (sözleşmede endpoint yok). Ekranlar yalnızca bu arayüzü bilir; kartlar veritabanına
 * taşındığında yalnızca `evidenceCards` uygulaması değişir.
 */
export interface EvidenceCard {
  id: string;
  saved_at: string;
  /** Kartı bulduran arama. */
  query: string;
  /** Kaydedildiği andaki bölüm; metin tutanaktaki gibidir. */
  hit: ResearchHit;
}

export interface EvidenceCardStore {
  list(ownerId: string): Promise<EvidenceCard[]>;
  /** Aynı bölüm ikinci kez kaydedilmez; mevcut kart döner. */
  save(ownerId: string, hit: ResearchHit, query: string): Promise<EvidenceCard>;
  remove(ownerId: string, cardId: string): Promise<void>;
}

export const CARD_LIMIT = 200;
const KEY_PREFIX = 'kursu.evidenceCards.v1.';

function read(ownerId: string): EvidenceCard[] {
  try {
    const raw = window.localStorage.getItem(KEY_PREFIX + ownerId);
    const cards = raw ? (JSON.parse(raw) as unknown) : [];
    return Array.isArray(cards) ? (cards as EvidenceCard[]) : [];
  } catch {
    return [];
  }
}

function write(ownerId: string, cards: EvidenceCard[]): void {
  try {
    window.localStorage.setItem(KEY_PREFIX + ownerId, JSON.stringify(cards));
  } catch {
    throw new ApiError(0, 'STORAGE_FULL', 'Kart kaydedilemedi: tarayıcı depolaması dolu veya kapalı.');
  }
}

export const localEvidenceCards: EvidenceCardStore = {
  async list(ownerId) {
    return read(ownerId);
  },
  async save(ownerId, hit, query) {
    const cards = read(ownerId);
    const existing = cards.find((c) => c.hit.passage_id === hit.passage_id);
    if (existing) return existing;
    if (cards.length >= CARD_LIMIT) {
      throw new ApiError(
        409,
        'CARD_LIMIT',
        `En fazla ${CARD_LIMIT} kart saklanabilir. Yer açmak için eski kartlardan birini kaldırın.`,
      );
    }
    const card: EvidenceCard = { id: newUuid(), saved_at: new Date().toISOString(), query, hit };
    write(ownerId, [card, ...cards]);
    return card;
  },
  async remove(ownerId, cardId) {
    write(
      ownerId,
      read(ownerId).filter((c) => c.id !== cardId),
    );
  },
};

export const evidenceCards: EvidenceCardStore = localEvidenceCards;
