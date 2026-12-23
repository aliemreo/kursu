import { Link } from 'react-router-dom';
import { PERFORMANCE_WEIGHT } from '../../lib/score';
import { roman } from '../../lib/roman';

const COUNTRY = Math.round((1 - PERFORMANCE_WEIGHT) * 100);
const PERFORMANCE = Math.round(PERFORMANCE_WEIGHT * 100);

const STEPS = [
  {
    title: 'Oyunu kurun',
    text: '1 ile 5 arasında oturum seçin. Her oturum bir konudur; konuyu siz seçin ya da sisteme bırakın.',
  },
  {
    title: 'Kürsünüzü seçin',
    text: 'Önergenin lehinde mi aleyhinde mi konuşacağınıza karar verin. Kazanan tarafın politikası ülkede uygulanır.',
  },
  {
    title: 'Tartışın',
    text: 'Üç tur boyunca yapay zekâ rakibe sırayla cevap verin. Çok kısa, tutarsız ya da hakaret içeren konuşmalar puan kaybettirir.',
  },
  {
    title: 'Hakemi dinleyin',
    text: 'Bağımsız hakem iki tarafı akıl yürütme, destek, cevap ve açıklık üzerinden puanlar; kazananı gerekçesiyle açıklar.',
  },
  {
    title: 'Ülkeyi dengede tutun',
    text: `Kabul edilen politika ülke göstergelerini değiştirir. Nihai skor: ülke %${COUNTRY}, münazara performansı %${PERFORMANCE}. 50'nin altına düşen gösterge ağır sayılır.`,
  },
] as const;

/** Oyunun beş adımlık kısa anlatımı. Henüz oyunu olmayan oyuncuya açık gelir. */
export function HowToPlay({ open }: { open: boolean }) {
  return (
    <details className="how-to" open={open}>
      <summary className="how-to__summary">
        <span className="section-title">Nasıl oynanır?</span>
        <span className="how-to__hint">5 adımda Kürsü</span>
      </summary>
      <ol className="how-to__steps">
        {STEPS.map((step, index) => (
          <li key={step.title} className="how-to__card">
            <span className="how-to__no" aria-hidden="true">
              {roman(index + 1)}
            </span>
            <h3>{step.title}</h3>
            <p>{step.text}</p>
          </li>
        ))}
      </ol>
      <p className="how-to__tip">
        Hazırlanmak için <Link to="/calisma">Çalışma Salonu</Link>'nda gerçek meclis konuşmalarını
        arayabilirsiniz.
      </p>
    </details>
  );
}
