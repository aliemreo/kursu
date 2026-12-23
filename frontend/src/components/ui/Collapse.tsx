import { useRef, type ReactNode } from 'react';
import { cx } from '../../lib/cx';

interface CollapseProps {
  open: boolean;
  children: ReactNode;
  id?: string;
  className?: string;
}

/**
 * İçeriği yüksekliğiyle birlikte yumuşakça açar ve kapatır. Kapanırken son açık hâlini gösterir;
 * kapalıyken görünmez, odak ve ekran okuyucu sırasından da çıkar.
 */
export function Collapse({ open, children, id, className }: CollapseProps) {
  const shown = useRef(children);
  if (open) shown.current = children;
  return (
    <div
      id={id}
      className={cx('collapse', open && 'is-open', className)}
      style={{ visibility: open ? undefined : 'hidden' }}
    >
      <div className="collapse__inner">{shown.current}</div>
    </div>
  );
}
