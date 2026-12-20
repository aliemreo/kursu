import { useEffect, useId, useRef, useState } from 'react';
import { SHOTS, SHOT_LABELS, type Shot } from './stageModel';

interface CameraMenuProps {
  /** Elle seçilen plan; null ise kamera konuşanı kendisi izler. */
  manualShot: Shot | null;
  onShot: (shot: Shot | null) => void;
  /** 3B salon açık mı; undefined ise seçenek gösterilmez (WebGL yok). */
  threeD?: boolean;
  onThreeD?: (on: boolean) => void;
  /** Oturum girişini yeniden oynatır; undefined ise seçenek gösterilmez. */
  onReplayIntro?: () => void;
  /** Sahne tanıtımını yeniden gösterir; undefined ise seçenek gösterilmez. */
  onShowTour?: () => void;
}

/** Kamera seçimi tek bir düğmenin arkasında: otomatik, dört plan ve 3B salonu aç/kapat. */
export function CameraMenu({ manualShot, onShot, threeD, onThreeD, onReplayIntro, onShowTour }: CameraMenuProps) {
  const [open, setOpen] = useState(false);
  const menuId = useId();
  const rootRef = useRef<HTMLDivElement>(null);
  const buttonRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!open) return;
    rootRef.current?.querySelector<HTMLButtonElement>('[aria-pressed="true"]')?.focus();
    const onPointer = (event: PointerEvent) => {
      if (!rootRef.current?.contains(event.target as Node)) setOpen(false);
    };
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        event.stopPropagation();
        setOpen(false);
        buttonRef.current?.focus();
      }
    };
    document.addEventListener('pointerdown', onPointer);
    document.addEventListener('keydown', onKey);
    return () => {
      document.removeEventListener('pointerdown', onPointer);
      document.removeEventListener('keydown', onKey);
    };
  }, [open]);

  function choose(shot: Shot | null) {
    onShot(shot);
    setOpen(false);
    buttonRef.current?.focus();
  }

  return (
    <div ref={rootRef} className="cam-menu">
      <button
        ref={buttonRef}
        type="button"
        className="btn btn--sm btn--on-dark cam-menu__toggle"
        aria-expanded={open}
        aria-controls={menuId}
        onClick={() => setOpen(!open)}
      >
        Kamera: {manualShot ? SHOT_LABELS[manualShot] : 'Otomatik'}
      </button>
      <div id={menuId} className="cam-menu__list" role="group" aria-label="Kamera" hidden={!open}>
        <button type="button" aria-pressed={manualShot === null} onClick={() => choose(null)}>
          Otomatik <small>konuşanı izler</small>
        </button>
        {SHOTS.map((shot) => (
          <button key={shot} type="button" aria-pressed={manualShot === shot} onClick={() => choose(shot)}>
            {SHOT_LABELS[shot]}
          </button>
        ))}
        {onReplayIntro && (
          <button
            type="button"
            className="cam-menu__intro"
            onClick={() => {
              setOpen(false);
              onReplayIntro();
            }}
          >
            Girişi yeniden izle
          </button>
        )}
        {onShowTour && (
          <button
            type="button"
            className="cam-menu__intro"
            onClick={() => {
              setOpen(false);
              onShowTour();
            }}
          >
            Sahne turunu göster
          </button>
        )}
        {threeD !== undefined && onThreeD && (
          <label className="cam-menu__switch">
            <input type="checkbox" checked={threeD} onChange={(event) => onThreeD(event.target.checked)} />
            3B salon
          </label>
        )}
      </div>
    </div>
  );
}
