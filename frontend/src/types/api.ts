/*
 * Frontend ile backend arasındaki veri sözleşmesi. contracts/openapi.yaml (v0.11.0) ile birebir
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
