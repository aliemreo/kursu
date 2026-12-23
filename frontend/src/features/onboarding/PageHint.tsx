import { HINTS } from './steps';
import { useOnboarding } from './useOnboarding';

/** Sayfanın üstünde tek satırlık ipucu; ✕ ile kapanır ve bu kullanıcıya bir daha gösterilmez. */
export function PageHint({ id }: { id: keyof typeof HINTS }) {
  const { due, finish } = useOnboarding(id, { guest: true });
  if (!due) return null;
  return (
    <aside className="page-hint" role="note" aria-label="İpucu">
      <span className="page-hint__label">İpucu</span>
      <p className="page-hint__text">{HINTS[id]}</p>
      <button type="button" className="page-hint__close" aria-label="İpucunu kapat" onClick={finish}>
        <span aria-hidden="true">✕</span>
      </button>
    </aside>
  );
}
