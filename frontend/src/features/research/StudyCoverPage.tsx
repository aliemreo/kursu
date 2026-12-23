import { Link } from 'react-router-dom';
import { Reveal, RevealTitle } from '../../components/ui/Reveal';
import { ErrorState } from '../../components/ui/StateViews';
import { studyUrl } from '../../lib/research';
import { roman } from '../../lib/roman';
import { useAuth } from '../auth/AuthContext';
import { useEvidenceCards, useResearchOverview } from './hooks';
import { StudyNotes } from './StudyNotes';
import { PageHint } from '../onboarding/PageHint';
import { StudySearchForm } from './StudySearchForm';

const STEPS = [
  { title: 'Sorun', text: 'Sorunuzu yazın; kısa bir cevap ve dayandığı konuşmalar gelir.' },
  { title: 'İki tarafı okuyun', text: 'İktidar ve muhalefetten eşit sayıda konuşma yan yana durur.' },
  { title: 'Kartınıza ekleyin', text: 'En güçlü kanıtı tarihi ve konuşmacısıyla saklayın.' },
  { title: 'Kürsüde kullanın', text: 'Alıntıyı kaynağıyla kopyalayın, tezinizi kayda dayandırın.' },
];

const FALLBACK_EXAMPLES = [
  'Asgari ücretin artırılmasını kimler destekledi?',
  'İstanbul Sözleşmesi’nden çekilme nasıl tartışıldı?',
  'Kanal İstanbul projesine hangi itirazlar yapıldı?',
];

/** Çalışma Salonu kapağı. Giriş gerektirmez; arama, konuşma ve kartlar giriş ister. */
export function StudyCoverPage() {
  const { user } = useAuth();
  const { overview, error, retry } = useResearchOverview();
  const { cards } = useEvidenceCards();
  const labels = new Map(overview?.topics.map((t) => [t.id, t.label]));

  return (
    <div className="page study">
      {/* Başlık bandında tutanak arşivinin eskizi: kaydın okunduğu yer. */}
      <section className="stage bleed surface-dark chamber-band chamber-band--archive study-hero" aria-labelledby="study-title">
        <div className="container study-hero__inner">
          <div className="study-hero__center">
            <p className="eyebrow eyebrow--gold">Çalışma Salonu</p>
            <RevealTitle id="study-title" className="display" text="Kürsüye çıkmadan önce tutanağa bakın." />
            <p className="lead">
              Meclis’te gerçekten ne söylendi? Sorunuzu sorun: kaynak gösteren kısa bir cevap ve
              iki taraftan eşit sayıda konuşma gelir. En güçlü kanıtı kartınıza alın.
            </p>
            <StudySearchForm variant="hero" examples={overview?.examples.slice(0, 3) ?? FALLBACK_EXAMPLES} />
            <p className="study-hero__trust">
              100 bini aşkın konuşma · Haziran 2011 – Kasım 2022 · TBMM Genel Kurulu
            </p>
          </div>
        </div>
      </section>

      <PageHint id="hint-study" />

      <section className="section" aria-labelledby="study-topics">
        <header className="section-head">
          <h2 id="study-topics" className="section-title">
            Oyundaki konular
          </h2>
          <span className="muted">Her konu, Meclis’teki gerçek tartışmalara açılır.</span>
        </header>
        {error && <ErrorState message={error} onRetry={retry} />}
        <ul className="study-topics">
          {(overview?.game_topics ?? []).map((topic, index) => (
            <Reveal as="li" key={topic.topic_id} delay={Math.min(index, 5) * 60}>
              <Link
                className="study-topic"
                to={user ? studyUrl({ q: topic.queries[0], topic: topic.research_topic }) : '/login'}
                state={user ? undefined : { from: studyUrl({ q: topic.queries[0], topic: topic.research_topic }) }}
              >
                <span className="study-topic__label">{labels.get(topic.research_topic)}</span>
                <strong>{topic.title}</strong>
                <span className="study-topic__query">“{topic.queries[0]}”</span>
              </Link>
            </Reveal>
          ))}
          {!overview && !error &&
            Array.from({ length: 5 }, (_, i) => (
              <li key={i} className="study-topic study-topic--skeleton" aria-hidden="true">
                <span className="skeleton skeleton--short" />
                <span className="skeleton skeleton--mid" />
              </li>
            ))}
        </ul>
      </section>

      <section className="section" aria-labelledby="study-how">
        <header className="section-head">
          <h2 id="study-how" className="section-title">
            Nasıl hazırlanılır
          </h2>
        </header>
        <ol className="study-steps">
          {STEPS.map((step, index) => (
            <li key={step.title} className="study-step">
              <span className="study-step__no">{roman(index + 1)}</span>
              <strong>{step.title}</strong>
              <p>{step.text}</p>
            </li>
          ))}
        </ol>
        <div className="study-cta">
          {user ? (
            <Link className="pill-btn" to="/calisma/kartlar" data-track="study-open-cards">
              Kartlarım{cards.length > 0 && ` (${cards.length})`}
            </Link>
          ) : (
            <>
              <Link className="stage-cta stage-cta--sm" to="/login" state={{ from: '/calisma' }}>
                Giriş yap ve sor
              </Link>
              <Link className="pill-btn" to="/register">
                Hesap oluştur
              </Link>
            </>
          )}
        </div>
      </section>

      <StudyNotes />
    </div>
  );
}
