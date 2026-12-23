import { matchRoutes } from 'react-router-dom';
import { UI_CLICKS, UI_PAGES, type UiEvent, type UiEventKind } from '../types/api';
import { env } from './env';

/*
 * Sayfa görüntüleme ve buton tıklama sayaçları (sözleşme 0.12.0, ADR 0026). Olaylar biriktirilir
 * ve toplu olarak POST /events'e gider: 10 sn'de bir, 50 olay dolunca ve sekme gizlenince.
 * Sunucu yalnızca ad başına günlük toplamı tutar; kim olduğu gönderilmez. Sayfalar route
 * şablonuyla adlandırılır (/games/:gameId), URL'deki id hiçbir zaman gitmez. Mock modda kapalıdır.
 */

export const FLUSH_MS = 10_000;
/** Sözleşmedeki UiEventBatch.maxItems. */
export const MAX_BATCH = 50;

const PAGE_ROUTES = UI_PAGES.filter((name) => name.startsWith('/')).map((path) => ({ path }));
const KNOWN_CLICKS: ReadonlySet<string> = new Set(UI_CLICKS);

/** Adresin sayılan sayfa adı: eşleşen route şablonu, yoksa "not-found". */
export function pageName(pathname: string): string {
  return matchRoutes(PAGE_ROUTES, pathname)?.[0]?.route.path ?? 'not-found';
}

type Send = (events: UiEvent[]) => void;

export class Tracker {
  private queue: UiEvent[] = [];

  constructor(private readonly send: Send) {}

  track(kind: UiEventKind, name: string): void {
    this.queue.push({ kind, name });
    if (this.queue.length >= MAX_BATCH) this.flush();
  }

  /** Bir tıklamanın en yakın data-track atasını sayar; bilinmeyen adlar gönderilmez. */
  trackClick(target: EventTarget | null): void {
    const element = target instanceof Element ? target.closest('[data-track]') : null;
    const name = element?.getAttribute('data-track');
    if (name && KNOWN_CLICKS.has(name)) this.track('click', name);
  }

  flush(): void {
    while (this.queue.length > 0) this.send(this.queue.splice(0, MAX_BATCH));
  }

  get pending(): number {
    return this.queue.length;
  }
}

/** Sekme kapanırken de gidebilsin diye sendBeacon; olmazsa keepalive ile fetch. Hata sessizdir. */
function beacon(events: UiEvent[]): void {
  const url = `${env.apiBaseUrl}/events`;
  const body = JSON.stringify({ events });
  try {
    if (navigator.sendBeacon?.(url, new Blob([body], { type: 'application/json' }))) return;
  } catch {
    /* Aşağıdaki fetch denenir. */
  }
  void fetch(url, {
    method: 'POST',
    body,
    headers: { 'Content-Type': 'application/json' },
    keepalive: true,
  }).catch(() => undefined);
}

const tracker = new Tracker(beacon);
const enabled = !env.useMocks;

export function trackPage(pathname: string): void {
  if (enabled) tracker.track('page', pageName(pathname));
}

/**
 * Tıklama dinleyicisini ve düzenli gönderimi başlatır; dönen fonksiyon durdurur. Bir butonu saymak
 * için ona data-track="<UiClickName>" vermek yeterlidir.
 */
export function startAnalytics(): () => void {
  if (!enabled) return () => undefined;
  const onClick = (event: MouseEvent) => tracker.trackClick(event.target);
  const onHide = () => {
    if (document.visibilityState === 'hidden') tracker.flush();
  };
  const onPageHide = () => tracker.flush();
  document.addEventListener('click', onClick, { capture: true });
  document.addEventListener('visibilitychange', onHide);
  window.addEventListener('pagehide', onPageHide);
  const timer = window.setInterval(() => tracker.flush(), FLUSH_MS);
  return () => {
    tracker.flush();
    window.clearInterval(timer);
    document.removeEventListener('click', onClick, { capture: true });
    document.removeEventListener('visibilitychange', onHide);
    window.removeEventListener('pagehide', onPageHide);
  };
}
