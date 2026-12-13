import { useCallback, useEffect, useState } from 'react';
import { toUserMessage } from '../../lib/errors';
import { api } from '../../services';
import { evidenceCards, type EvidenceCard } from '../../services/evidenceCards';
import type { ResearchHit, ResearchOverview } from '../../types/api';
import { useAuth } from '../auth/AuthContext';

let overviewCache: Promise<ResearchOverview> | null = null;

/** Kapak, arama ve kart sayfalarının ortak verisi; sayfa başına bir kez yüklenir. */
export function useResearchOverview() {
  const [overview, setOverview] = useState<ResearchOverview | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    let active = true;
    overviewCache ??= api.getResearchOverview();
    overviewCache.then(
      (data) => active && setOverview(data),
      (err: unknown) => {
        overviewCache = null;
        if (active) setError(toUserMessage(err));
      },
    );
    return () => {
      active = false;
    };
  }, [attempt]);

  const retry = useCallback(() => {
    setError(null);
    setAttempt((n) => n + 1);
  }, []);

  return { overview, error, retry };
}

/** Testler arasında önbelleği boşaltmak için. */
export function resetResearchOverviewCache() {
  overviewCache = null;
}

/** Oturumdaki oyuncunun kartları. Kartların nerede saklandığını yalnızca services bilir. */
export function useEvidenceCards() {
  const { user } = useAuth();
  const ownerId = user?.id ?? null;
  const [cards, setCards] = useState<EvidenceCard[]>([]);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    if (!ownerId) return;
    let active = true;
    void evidenceCards.list(ownerId).then((list) => {
      if (active) {
        setCards(list);
        setLoaded(true);
      }
    });
    return () => {
      active = false;
    };
  }, [ownerId]);

  const save = useCallback(
    async (hit: ResearchHit, query: string) => {
      if (!ownerId) return;
      const card = await evidenceCards.save(ownerId, hit, query);
      setCards((list) => (list.some((c) => c.id === card.id) ? list : [card, ...list]));
    },
    [ownerId],
  );

  const remove = useCallback(
    async (cardId: string) => {
      if (!ownerId) return;
      await evidenceCards.remove(ownerId, cardId);
      setCards((list) => list.filter((c) => c.id !== cardId));
    },
    [ownerId],
  );

  const savedPassages = new Set(cards.map((c) => c.hit.passage_id));
  return { cards, loaded, save, remove, isSaved: (passageId: string) => savedPassages.has(passageId) };
}
