import { useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { EmptyState } from '../../components/ui/EmptyState';
import { LoadingState } from '../../components/ui/StateViews';
import { PARLIAMENT_SIDE_LABELS } from '../../lib/research';
import type { ParliamentSide, ResearchHit, ResearchTopic } from '../../types/api';
import { HitCard } from './HitCard';
import { useEvidenceCards, useResearchOverview } from './hooks';
import { SpeechDrawer } from './SpeechDrawer';
import { StudyNotes } from './StudyNotes';

const NO_TOPIC = 'none';

/** Kartlarım: saklanan kanıtlar konuya göre gruplu; alıntı kopyalanabilir, konuşma açılabilir. */
export function StudyCardsPage() {
  const { cards, loaded, remove } = useEvidenceCards();
  const { overview } = useResearchOverview();
  const [topic, setTopic] = useState('');
  const [side, setSide] = useState<ParliamentSide | ''>('');
  const [open, setOpen] = useState<ResearchHit | null>(null);
  const opener = useRef<HTMLButtonElement | null>(null);
  const labels = useMemo(() => new Map(overview?.topics.map((t) => [t.id, t.label])), [overview]);
  const labelOf = (id: ResearchTopic | null) => (id ? labels.get(id) ?? id : 'Konu etiketi yok');

  const shown = cards.filter(
    (c) => (!topic || (c.hit.topic ?? NO_TOPIC) === topic) && (!side || c.hit.side === side),
  );
  const groups = new Map<string, typeof shown>();
  for (const card of shown) {
    const key = card.hit.topic ?? NO_TOPIC;
    groups.set(key, [...(groups.get(key) ?? []), card]);
  }
  const topicsInCards = [...new Set(cards.map((c) => c.hit.topic ?? NO_TOPIC))];

  return (
    <div className="page study">
      <header className="study-cards__head study-cards__band bleed surface-dark chamber-band chamber-band--evidence">
        <div>
          <p className="eyebrow">Çalışma Salonu</p>
          <h1>
            Kartlarım <span className="section-head__count">{cards.length}</span>
          </h1>
          <p className="lead">
            Kürsüye çıkarken yanınızda olacak kanıtlar. Münazarada yazarken "Kanıt ekle" menüsünde de
            görünürler. Kartlar bu tarayıcıda saklanır.
          </p>
        </div>
        <Link className="stage-cta stage-cta--sm" to="/calisma">
          Salona dön
        </Link>
      </header>

      {!loaded && cards.length === 0 && <LoadingState label="Kartlar yükleniyor…" />}

      {loaded && cards.length === 0 && (
        <EmptyState
          title="Henüz kartınız yok"
          description="Salonda arayın, iki taraftan en güçlü kanıtı kartlarınıza ekleyin."
          action={
            <Link className="btn btn--primary" to="/calisma">
              Salona git
            </Link>
          }
        />
      )}

      {cards.length > 0 && (
        <form className="study-filters" aria-label="Kartları süz" onSubmit={(e) => e.preventDefault()}>
          <div className="field">
            <label className="field__label" htmlFor="cards-topic">
              Konu
            </label>
            <select id="cards-topic" className="input" value={topic} onChange={(e) => setTopic(e.target.value)}>
              <option value="">Tüm konular</option>
              {topicsInCards.map((id) => (
                <option key={id} value={id}>
                  {labelOf(id === NO_TOPIC ? null : (id as ResearchTopic))}
                </option>
              ))}
            </select>
          </div>
          <div className="field">
            <label className="field__label" htmlFor="cards-side">
              Taraf
            </label>
            <select
              id="cards-side"
              className="input"
              value={side}
              onChange={(e) => setSide(e.target.value as ParliamentSide | '')}
            >
              <option value="">Her taraf</option>
              {(Object.keys(PARLIAMENT_SIDE_LABELS) as ParliamentSide[]).map((s) => (
                <option key={s} value={s}>
                  {PARLIAMENT_SIDE_LABELS[s]}
                </option>
              ))}
            </select>
          </div>
        </form>
      )}

      {[...groups].map(([key, list]) => (
        <section key={key} className="section" aria-label={labelOf(key === NO_TOPIC ? null : (key as ResearchTopic))}>
          <header className="section-head">
            <h2 className="section-title">{labelOf(key === NO_TOPIC ? null : (key as ResearchTopic))}</h2>
            <span className="section-head__count">{list.length}</span>
          </header>
          <div className="study-card-grid">
            {list.map((card) => (
              <HitCard
                key={card.id}
                hit={card.hit}
                query={card.query}
                topicLabel={card.hit.topic ? labels.get(card.hit.topic) : undefined}
                foundWith={card.query}
                onRemove={() => remove(card.id)}
                onOpen={(button) => {
                  opener.current = button;
                  setOpen(card.hit);
                }}
              />
            ))}
          </div>
        </section>
      ))}
      {cards.length > 0 && shown.length === 0 && (
        <p className="muted">Bu süzgeçle eşleşen kart yok.</p>
      )}

      <StudyNotes />

      {open && (
        <SpeechDrawer
          hit={open}
          query={cards.find((c) => c.hit.passage_id === open.passage_id)?.query ?? ''}
          topicLabel={open.topic ? labels.get(open.topic) : undefined}
          onClose={() => {
            setOpen(null);
            opener.current?.focus();
          }}
        />
      )}
    </div>
  );
}
