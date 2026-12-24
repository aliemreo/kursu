import type {
  GameStatus,
  ResultKind,
  SessionStatus,
  Side,
  Speaker,
  VictoryStrength,
  Winner,
} from '../types/api';

export const SPEAKER_LABELS: Record<Speaker, string> = {
  player: 'Siz',
  opponent: 'Yapay zekâ rakibi',
};

export const WINNER_LABELS: Record<Winner, string> = {
  player: 'Siz kazandınız',
  opponent: 'Rakip kazandı',
};

export const SIDE_LABELS: Record<Side, string> = {
  for: 'Lehinde',
  against: 'Aleyhinde',
};

export const VICTORY_LABELS: Record<VictoryStrength, string> = {
  narrow: 'Dar fark',
  clear: 'Net üstünlük',
  decisive: 'Belirgin üstünlük',
};

export const RESULT_KIND_LABELS: Record<ResultKind, string> = {
  full: 'Metrik değişimleri uygulandı',
  narrative_only: 'Yalnızca anlatı: metrikler değişmedi',
  neutral: 'Öngörülmeyen sonuç: nötr kural uygulandı',
};

/**
 * rejection_reason doluysa oyuncuya gösterilen cümle. Alanın kendisi ekip için İngilizce bir tanı
 * metnidir (contracts/openapi.yaml) ve ekrana yazılmaz.
 */
export const REJECTED_CHANGES_NOTE =
  'Hakem geçerli bir metrik değişimi öneremedi; ülke metrikleri bu oturumda değişmedi.';

export const GAME_STATUS_LABELS: Record<GameStatus, string> = {
  active: 'Devam ediyor',
  finished: 'Tamamlandı',
};

export const SESSION_STATUS_LABELS: Record<SessionStatus, string> = {
  pending: 'Sırada',
  choosing_side: 'Taraf seçimi',
  awaiting_player: 'Sıra sizde',
  awaiting_opponent: 'Rakip yanıtlıyor',
  awaiting_evaluation: 'Hakem bekleniyor',
  evaluation_failed: 'Değerlendirme başarısız',
  evaluated: 'Karar uygulanıyor',
  finished: 'Tamamlandı',
};

/**
 * Hakem kategorileri ve seçenekleri. Bilinmeyen kimlikler olduğu gibi gösterilir.
 * Kimlikler backend/app/content.py kataloğundan gelir; katalogdaki her kategori ve seçeneğin
 * burada bir etiketi olmalıdır (tests/backend/game/test_catalog.py bunu denetler).
 */
export const CATEGORY_LABELS: Record<string, string> = {
  main_benefit: 'Temel kazanım',
  main_cost: 'Temel maliyet',
  most_affected: 'En çok etkilenen kesim',
};

export const CHOICE_LABELS: Record<string, string> = {
  // Temel kazanım ve temel maliyet: konunun etkilediği metrikler.
  budget: 'Bütçe',
  urban_satisfaction: 'Kentte memnuniyet',
  rural_satisfaction: 'Kırsalda memnuniyet',
  social_peace: 'Toplumsal huzur',
  freedoms: 'Özgürlükler',
  public_security: 'Kamu güvenliği',
  income_equality: 'Gelir eşitliği',
  public_welfare: 'Halk refahı',
  business_satisfaction: 'İş dünyası memnuniyeti',
  public_services: 'Kamu hizmetleri',
  // En çok etkilenen kesim.
  businesses: 'İşletmeler',
  children: 'Çocuklar',
  city_residents: 'Kent sakinleri',
  consumers: 'Tüketiciler',
  employers: 'İşverenler',
  families: 'Aileler',
  future_generations: 'Gelecek kuşaklar',
  general_public: 'Toplumun geneli',
  homeowners: 'Konut sahipleri',
  low_income: 'Dar gelirliler',
  municipalities: 'Belediyeler',
  public_budget: 'Kamu bütçesi',
  public_servants: 'Kamu çalışanları',
  rural_residents: 'Kırsalda yaşayanlar',
  small_businesses: 'Esnaf',
  students: 'Öğrenciler',
  women_workers: 'Çalışan kadınlar',
  workers: 'Çalışanlar',
  other: 'Diğer',
};

export const opposite = (side: Side): Side => (side === 'for' ? 'against' : 'for');

/** Kullanıcı adının baş harfi: başlıktaki hesap ve konuşmalardaki avatar aynı harfi gösterir. */
export function initialOf(username: string): string {
  return username.slice(0, 1).toLocaleUpperCase('tr-TR');
}

export function formatDelta(delta: number): string {
  const rounded = Math.round(delta * 10) / 10;
  if (rounded > 0) return `+${rounded}`;
  return `${rounded}`;
}

export function formatDate(iso: string): string {
  return new Date(iso).toLocaleDateString('tr-TR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  });
}
