/*
 * Frontend ile backend arasındaki veri sözleşmesi. contracts/openapi.yaml (v0.12.0) ile birebir
 * aynı alan adlarını kullanır; sözleşme değişirse önce orası, sonra bu dosya güncellenir.
 * Mock ve gerçek API bu tipleri kullanır.
 */

export type Side = 'for' | 'against';
export type Speaker = 'player' | 'opponent';
export type Winner = 'player' | 'opponent';
export type VictoryStrength = 'narrow' | 'clear' | 'decisive';
export type ResultKind = 'full' | 'narrative_only' | 'neutral';
export type GameStatus = 'active' | 'finished';
export type SessionStatus =
  | 'pending'
  | 'choosing_side'
  | 'awaiting_player'
  | 'awaiting_opponent'
  | 'awaiting_evaluation'
  | 'evaluation_failed'
  | 'evaluated'
  | 'finished';

export type ErrorCode =
  | 'NOT_AUTHENTICATED'
  | 'GAME_NOT_FOUND'
  | 'SESSION_NOT_FOUND'
  | 'INVALID_SESSION_COUNT'
  | 'INVALID_TOPICS'
  | 'SIDE_ALREADY_CHOSEN'
  | 'NOT_YOUR_TURN'
  | 'SESSION_NOT_ACTIVE'
  | 'GAME_FINISHED'
  | 'GAME_NOT_FINISHED'
  | 'OPPONENT_UNAVAILABLE'
  | 'EVALUATION_FAILED'
  | 'EVALUATION_NOT_READY'
  | 'RESEARCH_UNAVAILABLE'
  | 'SPEECH_NOT_FOUND'
  | 'ANSWER_UNAVAILABLE'
  | 'ANSWER_RATE_LIMITED'
  | 'EMAIL_NOT_VERIFIED'
  | 'INVALID_VERIFICATION_TOKEN'
  | 'INVALID_RESET_TOKEN'
  | 'WRONG_PASSWORD'
  | 'USERNAME_TAKEN'
  | 'SERVER_BUSY';

/** Hata gövdesi. 422 doğrulama hatalarında `detail` bir listedir ve `code` yoktur. */
export interface ApiErrorBody {
  detail: string | unknown[];
  code?: ErrorCode;
}

export interface HealthResponse {
  status: string;
  version: string;
  environment?: string;
  llm_provider?: string;
  /** Since 0.11.0: the providers after OPPONENT_PROVIDER and JUDGE_PROVIDER. */
  opponent_provider?: string;
  judge_provider?: string;
  research_provider?: string;
  answer_provider?: string;
}

export interface Credentials {
  email: string;
  password: string;
}

export interface Registration extends Credentials {
  username: string;
}

export interface User {
  id: string;
  email: string;
  username: string;
  created_at: string;
  /** Sunucunun ADMIN_EMAILS listesinde: menüde yönetim paneli bağlantısı görünür (sözleşme 0.12.0). */
  is_admin: boolean;
}

/** E-posta doğrulama bağlantısındaki token. */
export interface EmailVerification {
  token: string;
}

export interface VerificationResend {
  email: string;
}

/** Şifre yenileme bağlantısı istenen adres (0.9.0). */
export interface PasswordResetRequest {
  email: string;
}

/** Yenileme bağlantısındaki token ve yeni şifre (0.9.0). */
export interface PasswordReset {
  token: string;
  password: string;
}

/** Oturum açıkken şifre değiştirme: mevcut şifre ve yeni şifre (0.10.0). */
export interface PasswordChange {
  current_password: string;
  new_password: string;
}

/** Oyunun adı (0.10.0): en fazla 60 karakter; boş ya da null adı kaldırır. */
export interface GameRename {
  name: string | null;
}

/** Kullanıcı adını değiştirme (0.10.0); kayıttaki kurala uyar, küçük harfe çevrilir. */
export interface UsernameChange {
  username: string;
}

/** Hesabı silme (0.10.0): onay için mevcut şifre. */
export interface AccountDeletion {
  password: string;
}

/** Girişte döner. Kayıt token döndürmez: hesap e-posta doğrulanınca giriş yapabilir. */
export interface AuthResult {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Topic {
  id: string;
  title: string;
  motion: string;
  positions: Record<Side, string>;
}

export interface Metric {
  id: string;
  name: string;
  value: number;
  min: number;
  max: number;
}

export interface GameConfig {
  min_sessions: number;
  max_sessions: number;
  rounds_per_session: number;
  max_turn_length: number;
  catalog_version: string;
}

export interface CreateGameRequest {
  session_count: number;
  /** Oyuncunun seçtiği konular, oturum sırasıyla. Yoksa sistem en az oynanan konuları seçer (0.8.0). */
  topic_ids?: string[] | null;
}

export interface GameSummary {
  id: string;
  /** Oyuncunun verdiği ad (0.10.0); null ise ekran "Oyun 3" gibi varsayılanı gösterir. */
  name: string | null;
  status: GameStatus;
  session_count: number;
  completed_sessions: number;
  current_session: number;
  final_score?: number | null;
  created_at: string;
  finished_at?: string | null;
}

export interface Citation {
  speech_id: string;
  speaker?: string | null;
  date?: string | null;
  excerpt: string;
}

export interface Turn {
  id: string;
  speaker: Speaker;
  text: string;
  created_at: string;
  citations: Citation[];
}

export interface Session {
  session_no: number;
  topic: Topic;
  player_side: Side | null;
  status: SessionStatus;
  next_speaker: Speaker | null;
  rounds_played: number;
  max_rounds: number;
  turns: Turn[];
  verdict_available: boolean;
  adopted_side: Side | null;
}

export interface Game extends GameSummary {
  catalog_version: string;
  metrics: Metric[];
  sessions: Session[];
}

export interface TurnRequest {
  text: string;
  client_turn_id: string;
  /** 'deferred': rakip bu istekte yanıt vermez; yanıt akış endpoint'inden alınır (ADR 0009). */
  opponent_reply?: 'inline' | 'deferred';
}

export interface TurnResult {
  player_turn: Turn;
  opponent_turn: Turn | null;
  session: Session;
}

export interface OpponentTurnResult {
  opponent_turn: Turn;
  session: Session;
}

export interface CategoryChoice {
  category_id: string;
  choice_id: string;
  explanation?: string | null;
}

export interface Evidence {
  turn_id: string;
  quote: string;
}

/** Hakemin 1. aşaması: dökümün tamamına dayalı niteliksel değerlendirme. */
export interface JudgeQualitative {
  winner: Winner;
  victory_strength: VictoryStrength;
  narrative: string;
  categories: CategoryChoice[];
  evidence?: Evidence[];
}

export interface MetricDelta {
  metric_id: string;
  delta: number;
  reason?: string | null;
}

/** Hakemin 2. aşaması: sınırlı metrik değişim önerileri. */
export interface JudgeQuantitative {
  metric_deltas: MetricDelta[];
}

export interface MetricChange {
  metric_id: string;
  name: string;
  before: number;
  proposed_delta: number | null;
  applied_delta: number;
  after: number;
  capped: boolean;
}

export interface Verdict {
  session_no: number;
  result_kind: ResultKind;
  qualitative: JudgeQualitative;
  quantitative: JudgeQuantitative | null;
  rejection_reason?: string | null;
  adopted_side: Side;
  metric_changes: MetricChange[];
  judge_model: string;
}

export interface EvaluationResult {
  verdict: Verdict;
  game: GameSummary;
}

export interface SessionResult {
  session_no: number;
  topic_title: string;
  player_side: Side;
  winner: Winner;
  victory_strength: VictoryStrength;
  result_kind: ResultKind;
  adopted_side: Side;
  metric_changes: MetricChange[];
}

export interface GameResults {
  game_id: string;
  final_score: number;
  final_metrics: Metric[];
  sessions: SessionResult[];
  finished_at: string;
}

export interface LeaderboardEntry {
  rank: number;
  username: string;
  best_score: number;
}

export interface Leaderboard {
  entries: LeaderboardEntry[];
  me: LeaderboardEntry | null;
}

/* ---------- Çalışma Salonu (ADR 0012) ---------- */

/** CAP politika konusu; `Mix` ve `Other` hariç. Türkçe adları /research/overview verir. */
export type ResearchTopic =
  | 'agriculture'
  | 'civil_rights'
  | 'culture'
  | 'defense'
  | 'domestic_commerce'
  | 'education'
  | 'energy'
  | 'environment'
  | 'foreign_trade'
  | 'government_operations'
  | 'health'
  | 'housing'
  | 'immigration'
  | 'international_affairs'
  | 'labor'
  | 'law_and_crime'
  | 'macroeconomics'
  | 'public_lands'
  | 'social_welfare'
  | 'technology'
  | 'transportation';

/** Konuşmacının o tarihte Meclis'teki tarafı; oyundaki lehinde/aleyhinde ile ilgisi yoktur. */
export type ParliamentSide = 'government' | 'opposition' | 'other';
export type SpeakerRole = 'Milletvekili' | 'Bakan';

export interface ResearchHit extends Citation {
  passage_id: string;
  date: string;
  speaker: SpeakerRole;
  /** Sunucu isimleri gizlediğinde veya kayıtta yoksa null. */
  speaker_name: string | null;
  /** Kayıttaki kısaltma; birden çok parti `;` ile birleşir (`BDP;DBP`). */
  party: string | null;
  side: ParliamentSide;
  topic: ResearchTopic | null;
  passage: string;
  para_ids: string[];
}

export interface ResearchResults {
  query: string;
  results: ResearchHit[];
}

export interface ResearchSearchParams {
  q: string;
  topic?: ResearchTopic;
  side?: ParliamentSide;
  date_from?: string;
  date_to?: string;
  /** Taraf başına sonuç sayısı (1-10). */
  k?: number;
}

export interface ResearchSpeech {
  speech_id: string;
  date: string;
  speaker: SpeakerRole;
  speaker_name: string | null;
  party: string | null;
  side: ParliamentSide;
  topic: ResearchTopic | null;
  paragraphs: { id: string; text: string }[];
}

export interface CuratedExcerpt extends Citation {
  position: Side;
}

export interface GameTopicResearch {
  topic_id: string;
  title: string;
  research_topic: ResearchTopic;
  queries: string[];
  excerpts: CuratedExcerpt[];
}

export interface ResearchOverview {
  source: { name: string; licence: string; url: string };
  coverage: { date_from: string; date_to: string };
  topics: { id: ResearchTopic; label: string }[];
  game_topics: GameTopicResearch[];
  examples: string[];
}

/* ---------- Yazılı cevaplar (ADR 0013) ---------- */

export interface AnswerRequest {
  q: string;
  topic?: ResearchTopic;
  side?: ParliamentSide;
  date_from?: string;
  date_to?: string;
}

/**
 * Sunucunun kontrol sonucu: `no_source` kaynaksız cümle, `invalid_source` olmayan kaynak
 * numarası (silinir), `unverified_quote` kayıtta birebir bulunamayan alıntı, `one_side` iki
 * taraf bulunduğu hâlde yalnızca birine dayanan cevap.
 */
export type AnswerProblem = 'no_source' | 'invalid_source' | 'unverified_quote' | 'one_side';

export interface AnswerSentence {
  text: string;
  /** `sources` içindeki 1'den başlayan numaralar. */
  sources: number[];
  problems: AnswerProblem[];
}

export interface ResearchAnswer {
  query: string;
  status: 'answered' | 'refused';
  sentences: AnswerSentence[];
  sources: ResearchHit[];
  problems: AnswerProblem[];
  model: string;
}

/* ---- İzleme (sözleşme 0.12.0, ADR 0026) ---- */

export type UiEventKind = 'page' | 'click';

/** Sayılan sayfalar: istemcinin route şablonları (sözleşme UiPageName). */
export const UI_PAGES = [
  '/',
  '/login',
  '/register',
  '/verify-email',
  '/forgot-password',
  '/reset-password',
  '/calisma',
  '/calisma/ara',
  '/calisma/kartlar',
  '/games/new',
  '/games/:gameId',
  '/games/:gameId/results',
  '/leaderboard',
  '/profile',
  '/admin',
  'not-found',
] as const;
export type UiPageName = (typeof UI_PAGES)[number];

/** Sayılan butonlar; bileşende data-track="..." ile işaretlenir (sözleşme UiClickName). */
export const UI_CLICKS = [
  'topics-random',
  'topics-choose',
  'game-start',
  'side-for',
  'side-against',
  'turn-send',
  'opponent-retry',
  'evaluation-retry',
  'results-open',
  'next-session',
  'game-new',
  'game-rename',
  'game-delete',
  'study-search',
  'study-answer',
  'study-open-cards',
  'study-from-debate',
  'onboarding-skip',
  'onboarding-finish',
  'password-change',
  'username-change',
  'account-delete',
  'logout',
] as const;
export type UiClickName = (typeof UI_CLICKS)[number];

export interface UiEvent {
  kind: UiEventKind;
  name: string;
}

export interface UiEventBatch {
  events: UiEvent[];
}

export type RequestKind = 'ordinary' | 'model' | 'search' | 'admin';

export interface Latency {
  count: number;
  /** 5xx yanıtlar. */
  errors: number;
  /** 4xx yanıtlar. */
  client_errors: number;
  p50_ms: number | null;
  p95_ms: number | null;
  p99_ms: number | null;
}

export interface RouteStats extends Latency {
  method: string;
  route: string;
  kind: RequestKind;
}

export interface MinuteStats {
  minute: string;
  requests: number;
  errors: number;
  ordinary_p95_ms: number | null;
}

export interface RequestStats {
  ordinary: Latency;
  model: Latency;
  search: Latency;
  per_minute: MinuteStats[];
  routes: RouteStats[];
}

export interface ModelStats {
  kind: string;
  count: number;
  failures: number;
  p50_ms: number | null;
  p95_ms: number | null;
}

export interface GateStats {
  kind: string;
  limit: number;
  max_waiting: number;
  in_use: number;
  waiting: number;
  busy: number;
}

export interface ServerStats {
  cpu_count: number;
  cpu_percent: number | null;
  load_1m: number | null;
  load_5m: number | null;
  load_15m: number | null;
  memory_total_mb: number | null;
  memory_available_mb: number | null;
  swap_used_mb: number | null;
  disk_total_gb: number;
  disk_free_gb: number;
  process_memory_mb: number | null;
}

export interface DatabaseStats {
  dialect: string;
  ping_ms: number;
  pool_size: number | null;
  pool_checked_out: number | null;
  pool_overflow: number | null;
  connections: number | null;
  size_mb: number | null;
}

export interface UserStats {
  online: number;
  playing: number;
  total: number;
  verified: number;
  registered_24h: number;
}

export interface TopicCount {
  topic_id: string;
  sessions: number;
}

export interface GameStats {
  started_24h: number;
  finished_24h: number;
  active_1h: number;
  waiting_for_evaluation: number;
  evaluation_failed: number;
  verdicts_24h: number;
  narrative_only_24h: number;
  needs_review_24h: number;
  average_game_minutes: number | null;
  top_topics: TopicCount[];
}

export interface Funnel {
  registered: number;
  verified: number;
  started_game: number;
  got_verdict: number;
  finished_game: number;
}

export interface NameCount {
  name: string;
  count: number;
}

export interface UiCounts {
  pages: NameCount[];
  clicks: NameCount[];
}

export interface UiStats {
  today: UiCounts;
  last_7_days: UiCounts;
}

export interface AdminStats {
  generated_at: string;
  started_at: string;
  window_minutes: number;
  users: UserStats;
  games: GameStats;
  funnel: Funnel;
  requests: RequestStats;
  models: ModelStats[];
  capacity: GateStats[];
  server: ServerStats;
  database: DatabaseStats;
  ui: UiStats;
}
