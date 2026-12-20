/**
 * İlk kullanım tanıtımının "görüldü" işaretleri: kullanıcı başına, bu tarayıcıda (localStorage).
 * Her tur ve ipucu bir kez gösterilir; hesap menüsündeki "Tanıtımı yeniden göster" hepsini siler.
 *
 * Testlerde kapalıdır (her test localStorage'ı boşaltır; tur her sayfanın önüne geçerdi). Tanıtımın
 * kendi testleri setOnboardingEnabled(true) ile açar.
 */

export type OnboardingId = 'site' | 'stage' | 'verdict' | 'hint-new-game' | 'hint-study';

const IDS: OnboardingId[] = ['site', 'stage', 'verdict', 'hint-new-game', 'hint-study'];

/** Sıfırlanınca açık sayfalar haberdar olur (aynı sayfada yeniden gösterebilmek için). */
export const ONBOARDING_RESET_EVENT = 'kursu:onboarding-reset';

let enabled = import.meta.env.MODE !== 'test';

export function setOnboardingEnabled(on: boolean): void {
  enabled = on;
}

const key = (owner: string, id: OnboardingId) => `kursu.onboarding.${owner}.${id}`;

export function isSeen(owner: string, id: OnboardingId): boolean {
  if (!enabled) return true;
  try {
    return window.localStorage.getItem(key(owner, id)) === 'seen';
  } catch {
    // Depolama kapalıysa her sayfada yeniden göstermektense hiç göstermemek daha az rahatsız eder.
    return true;
  }
}

export function markSeen(owner: string, id: OnboardingId): void {
  try {
    window.localStorage.setItem(key(owner, id), 'seen');
  } catch {
    /* yoksay */
  }
}

export function resetOnboarding(owner: string): void {
  try {
    for (const id of IDS) window.localStorage.removeItem(key(owner, id));
  } catch {
    /* yoksay */
  }
  window.dispatchEvent(new Event(ONBOARDING_RESET_EVENT));
}
