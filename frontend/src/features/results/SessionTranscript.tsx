import { useId, useState } from 'react';
import type { Evidence, Turn } from '../../types/api';
import { TurnMessage } from '../debate/TurnMessage';

interface SessionTranscriptProps {
  turns: Turn[];
  /** Hakemin dayandığı alıntılar; alıntı yapılan konuşma işaretlenir. */
  evidence?: Evidence[];
}

/**
 * Bitmiş bir oturumun konuşma metni (FR-14, #48): oyun ekranındaki konuşma görünümüyle, kaynak
 * alıntılarıyla birlikte. Kapalı başlar; yazdırırken hep açıktır.
 */
export function SessionTranscript({ turns, evidence = [] }: SessionTranscriptProps) {
  const [open, setOpen] = useState(false);
  const listId = useId();
  const quoted = new Set(evidence.map((e) => e.turn_id));

  if (turns.length === 0) return null;

  return (
    <div className="transcript">
      <button
        type="button"
        className="transcript__toggle"
        aria-expanded={open}
        aria-controls={listId}
        onClick={() => setOpen((v) => !v)}
      >
        {open ? 'Konuşma metnini gizle' : 'Konuşma metnini göster'}
        <span className="transcript__count">{turns.length} konuşma</span>
      </button>
      <ol id={listId} className="transcript__turns" hidden={!open} aria-label="Konuşma metni">
        {turns.map((turn, index) => (
          <TurnMessage
            key={turn.id}
            turn={turn}
            number={index + 1}
            note={quoted.has(turn.id) ? 'Hakem bu konuşmadan alıntı yaptı' : undefined}
          />
        ))}
      </ol>
    </div>
  );
}
