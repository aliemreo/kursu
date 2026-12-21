import type {
  AdminStats,
  AuthResult,
  CreateGameRequest,
  Credentials,
  EvaluationResult,
  Game,
  GameConfig,
  GameResults,
  GameSummary,
  HealthResponse,
  Leaderboard,
  OpponentTurnResult,
  PasswordChange,
  PasswordReset,
  Registration,
  AnswerRequest,
  ResearchAnswer,
  ResearchOverview,
  ResearchResults,
  ResearchSearchParams,
  ResearchSpeech,
  Session,
  Side,
  Topic,
  TurnRequest,
  TurnResult,
  User,
  Verdict,
} from '../types/api';

/**
 * Mock ve gerçek API'nin uygulaması zorunlu olan ortak arayüz.
 * Her metot contracts/openapi.yaml içindeki bir endpoint'e karşılık gelir.
 * Ekranlar yalnızca bu arayüzü bilir.
 */
export interface KursuApi {
  health(): Promise<HealthResponse>;
  /** Hesabı açar ve doğrulama e-postası gönderir; token döndürmez (sözleşme 0.7.0). */
  register(payload: Registration): Promise<User>;
  /** E-posta bağlantısındaki token ile hesabı doğrular. Tekrar doğrulamak da başarılıdır. */
  verifyEmail(token: string): Promise<void>;
  /** Doğrulama e-postasını yeniden ister. Hesap olsun olmasın yanıt aynıdır. */
  resendVerification(email: string): Promise<void>;
  /** Şifre yenileme bağlantısı ister. Hesap olsun olmasın yanıt aynıdır (sözleşme 0.9.0). */
  forgotPassword(email: string): Promise<void>;
  /** Bağlantıdaki token ile yeni şifreyi kaydeder; hesap tüm cihazlarda oturumu kapatır. */
  resetPassword(payload: PasswordReset): Promise<void>;
  /**
   * Oturum açıkken şifreyi değiştirir (sözleşme 0.10.0). Diğer cihazlardaki oturumlar kapanır;
   * dönen yeni token bu cihazda eskisinin yerine geçer. Mevcut şifre yanlışsa WRONG_PASSWORD (400).
   */
  changePassword(payload: PasswordChange): Promise<AuthResult>;
  /** Kullanıcı adını değiştirir; başka hesaptaysa USERNAME_TAKEN (409). Sıralama yeni adı gösterir. */
  changeUsername(username: string): Promise<User>;
  /**
   * Hesabı ve tüm oyunlarını siler; geri alınamaz. Şifre yanlışsa WRONG_PASSWORD (400) ve hiçbir
   * şey silinmez. Sonrasında hesabın token'ları 401 döner.
   */
  deleteAccount(password: string): Promise<void>;
  login(payload: Credentials): Promise<AuthResult>;
  logout(): Promise<void>;
  me(): Promise<User>;
  listTopics(): Promise<Topic[]>;
  getGameConfig(): Promise<GameConfig>;
  listGames(): Promise<GameSummary[]>;
  createGame(payload: CreateGameRequest): Promise<Game>;
  getGame(gameId: string): Promise<Game>;
  /** Oyuna ad verir (bitmiş ya da devam eden); boş ad kaldırır (sözleşme 0.10.0). */
  renameGame(gameId: string, name: string | null): Promise<GameSummary>;
  /** Bitmemiş oyunu siler; bitmiş oyun GAME_FINISHED (409) döner, sıralamadaki skoru korunur. */
  deleteGame(gameId: string): Promise<void>;
  chooseSide(gameId: string, sessionNo: number, side: Side): Promise<Session>;
  submitTurn(gameId: string, sessionNo: number, payload: TurnRequest): Promise<TurnResult>;
  requestOpponentTurn(gameId: string, sessionNo: number): Promise<OpponentTurnResult>;
  /**
   * Bekleyen rakip turunu yazıldıkça getirir (ADR 0009). `onText` o ana kadar yazılan metni
   * alır (bir deneme başarısız olup baştan başlarsa boş metinle); dönen sonuç kaydedilen turdur.
   */
  streamOpponentTurn(
    gameId: string,
    sessionNo: number,
    onText: (text: string) => void,
  ): Promise<OpponentTurnResult>;
  evaluateSession(gameId: string, sessionNo: number): Promise<EvaluationResult>;
  getVerdict(gameId: string, sessionNo: number): Promise<Verdict>;
  getResults(gameId: string): Promise<GameResults>;
  getLeaderboard(limit?: number): Promise<Leaderboard>;
  /** Çalışma Salonu kapağı için kaynak, kapsam, konular ve oyun konularının hazırlık ayarları. Herkese açık. */
  getResearchOverview(): Promise<ResearchOverview>;
  /** Tutanakta arama: her taraftan en fazla `k` bölüm. Arşiv kapalıysa RESEARCH_UNAVAILABLE (503). */
  searchResearch(params: ResearchSearchParams): Promise<ResearchResults>;
  getResearchSpeech(speechId: string): Promise<ResearchSpeech>;
  /**
   * Soruya, yalnızca bulunan konuşmalardan yazılmış ve sunucuda denetlenmiş kısa bir cevap.
   * Model kapalıysa ANSWER_UNAVAILABLE (503), sınır aşılırsa ANSWER_RATE_LIMITED (429).
   */
  answerResearch(payload: AnswerRequest): Promise<ResearchAnswer>;
  /**
   * Yönetim panelinin tüm sayıları (sözleşme 0.12.0, ADR 0026). Yalnızca `is_admin` hesaplar;
   * diğerleri bilinmeyen bir yol gibi 404 alır. Sayfa ve buton olayları bu arayüzden değil,
   * lib/analytics.ts ile toplu gönderilir.
   */
  getAdminStats(): Promise<AdminStats>;
}
