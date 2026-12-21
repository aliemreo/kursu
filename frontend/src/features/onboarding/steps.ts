import { BALANCE_POINT, BELOW_WEIGHT, PERFORMANCE_WEIGHT } from '../../lib/score';

/**
 * Tanıtımın metinleri. Kısa tutulur: adım başına bir başlık ve bir iki cümle. Sayılar oyunun
 * kurallarından gelir (lib/score), metin kurallardan kopmaz. `target`, sayfadaki öğenin
 * `data-tour` değeridir; hedefi olmayan adım ekranın ortasında gösterilir.
 */
export interface TourStep {
  target?: string;
  title: string;
  text: string;
}

const COUNTRY = Math.round((1 - PERFORMANCE_WEIGHT) * 100);
const PERFORMANCE = Math.round(PERFORMANCE_WEIGHT * 100);

/** İlk panel ziyareti: üst menüdeki bölümler, sonra oyunu başlatan düğme. */
export function siteSteps(): TourStep[] {
  return [
    {
      target: 'nav-panel',
      title: 'Panel',
      text: 'Oyunların, en iyi skorun ve yarım kalan oyunun burada.',
    },
    {
      target: 'nav-new',
      title: 'Yeni oyun',
      text: 'Oturum sayısını seç; her oturumda gündemden bir konu tartışılır.',
    },
    {
      target: 'nav-study',
      title: 'Çalışma Salonu',
      text: 'Gerçek meclis konuşmalarında ara; işine yarayanları kartlarına ekle.',
    },
    {
      target: 'nav-leaderboard',
      title: 'Sıralama',
      text: 'Biten her oyunun nihai skoru sıralamaya girer.',
    },
    {
      target: 'start',
      title: 'Hazırsan başla',
      text: 'İlk oturumda sahnede kısa bir tur seni bekliyor: metrikler ve skor orada anlatılıyor.',
    },
  ];
}

/** İlk münazara, taraf seçiminde: sahnedeki öğeler ve skor. */
export function stageSteps(rounds: number): TourStep[] {
  return [
    {
      target: 'stage-topic',
      title: 'Bu oturumun konusu',
      text: 'Önerge tartışılan öneridir. Lehte taraf onu savunur, aleyhte taraf karşı çıkar.',
    },
    {
      target: 'stage-metrics',
      title: 'Ülke göstergeleri',
      text: `Kurgusal ülkenin göstergeleri 0–100 arasıdır; ${BALANCE_POINT} denge noktasıdır. Oturumu kazanan tarafın politikası bunları değiştirir. En alttaki münazara performansı ülkenin değil, senin puanın. Panel başlığına dokunarak açılıp kapanır.`,
    },
    {
      target: 'stage-sides',
      title: 'Kürsünü seç',
      text: 'Bir tezi seç; rakip diğerini savunur. Kazanırsan senin politikan ülkede uygulanır.',
    },
    {
      target: 'stage-rail',
      title: 'Konuşmalar',
      text: `Her taraf ${rounds} kez sırayla konuşur. Geçen konuşmalar bu şeritte; «Tam döküm» hepsini açar.`,
    },
    {
      title: 'Skor nasıl hesaplanır?',
      text: `Nihai skor: ülke göstergeleri %${COUNTRY}, münazara performansı %${PERFORMANCE}. ${BALANCE_POINT}'nin altına düşen her puan ${BELOW_WEIGHT} kat sayılır: dengeli bir ülke kazanır.`,
    },
  ];
}

/** İlk karar: değişim çubukları. */
export function verdictSteps(): TourStep[] {
  return [
    {
      target: 'verdict-bars',
      title: 'Kararın ülkeye etkisi',
      text: 'Kazanan tarafın politikası uygulandı. Çubuklar her göstergenin bu kararla ne kadar değiştiğini gösterir.',
    },
  ];
}

export const HINTS = {
  'hint-new-game':
    'Konu satırına tıklayınca iki tarafın tezleri açılır; oturuma eklemek için «Seç»e bas.',
  'hint-study':
    'Bir soru yaz; bulunan konuşmaları «Kartlarıma ekle» ile sakla ve münazarada kullan.',
} as const;
