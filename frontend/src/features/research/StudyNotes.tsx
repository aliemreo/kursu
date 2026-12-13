import { cx } from '../../lib/cx';
import { COVERAGE_LINE, FICTION_LINE, SOURCE_LINE } from '../../lib/research';

/** Çalışma Salonu'nun her ekranında görünen kaynak, kapsam ve simülasyon notu (NFR-09, NFR-10). */
export function StudyNotes({ className }: { className?: string }) {
  return (
    <aside className={cx('study-notes', className)} aria-label="Kaynak ve kapsam">
      <p>
        <a href="http://hdl.handle.net/11356/2004" target="_blank" rel="noreferrer">
          {SOURCE_LINE}
        </a>
        <span aria-hidden="true"> · </span>
        {COVERAGE_LINE}
      </p>
      <p>{FICTION_LINE}</p>
    </aside>
  );
}
