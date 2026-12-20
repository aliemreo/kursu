import { useCallback, useEffect, useState } from 'react';
import { useCurrentUser } from '../auth/AuthContext';
import { isSeen, markSeen, ONBOARDING_RESET_EVENT, type OnboardingId } from './onboardingStorage';

/**
 * Bir tur ya da ipucu bu kullanıcıya gösterilmeli mi. `guest`: oturum açmamış ziyaretçiye de
 * gösterilir (Çalışma Salonu herkese açık); değilse kullanıcı bilinene kadar beklenir.
 */
export function useOnboarding(id: OnboardingId, { guest = false }: { guest?: boolean } = {}) {
  const user = useCurrentUser();
  const owner = user?.id ?? 'guest';
  const [resets, setResets] = useState(0);
  const [seen, setSeen] = useState(() => isSeen(owner, id));

  useEffect(() => {
    const onReset = () => setResets((n) => n + 1);
    window.addEventListener(ONBOARDING_RESET_EVENT, onReset);
    return () => window.removeEventListener(ONBOARDING_RESET_EVENT, onReset);
  }, []);

  useEffect(() => setSeen(isSeen(owner, id)), [owner, id, resets]);

  const finish = useCallback(() => {
    markSeen(owner, id);
    setSeen(true);
  }, [owner, id]);

  return { due: !seen && (guest || user !== null), finish };
}
