import { useState } from 'react';

const STORAGE_KEY = 'kursu.stage3d';

/** Tarayıcı WebGL çizebiliyor mu. jsdom'da (testler) ve WebGL'i kapalı tarayıcılarda false. */
export function supportsWebGL(): boolean {
  if (typeof window === 'undefined' || !('WebGLRenderingContext' in window)) return false;
  try {
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl2') ?? canvas.getContext('webgl');
    // Yalnızca sınama içindi: bağlam hemen bırakılır (tarayıcı aynı anda az bağlama izin verir).
    gl?.getExtension('WEBGL_lose_context')?.loseContext();
    return !!gl;
  } catch {
    return false;
  }
}

/**
 * 3B salonun durumu: WebGL varsa açık başlar; kullanıcı kamera menüsünden kapatabilir ve seçim
 * bu tarayıcıda hatırlanır. `available` false ise seçenek hiç gösterilmez.
 */
export function useStage3D() {
  const [available] = useState(supportsWebGL);
  const [enabled, setEnabled] = useState(() => {
    try {
      return window.localStorage.getItem(STORAGE_KEY) !== 'off';
    } catch {
      return true;
    }
  });

  function set(on: boolean) {
    setEnabled(on);
    try {
      window.localStorage.setItem(STORAGE_KEY, on ? 'on' : 'off');
    } catch {
      // Depolama kapalıysa seçim yalnızca bu sayfada geçerlidir.
    }
  }

  return { available, on: available && enabled, enabled, set };
}

/** Kullanıcı az hareket istiyor mu (işletim sistemi ayarı). */
export function prefersReducedMotion(): boolean {
  return !!window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
}
