import { env } from '../lib/env';
import { ApiError, messageFor } from '../lib/errors';
import { http, UNAUTHORIZED_EVENT } from '../lib/httpClient';
import { tokenStorage } from '../lib/tokenStorage';
import type { KursuApi } from './contracts';
import { readOpponentStream } from './opponentStream';
import type {
  AdminStats,
  ApiErrorBody,
  AuthResult,
  EvaluationResult,
  Game,
  GameConfig,
  GameResults,
  GameSummary,
  HealthResponse,
  Leaderboard,
  OpponentTurnResult,
  ResearchAnswer,
  ResearchOverview,
  ResearchResults,
  ResearchSpeech,
  Session,
  Topic,
  TurnResult,
  User,
  Verdict,
} from '../types/api';

const enc = (value: string) => encodeURIComponent(value);
const sessionPath = (gameId: string, sessionNo: number) =>
  `/games/${enc(gameId)}/sessions/${sessionNo}`;

/** Yapay zekâ çağrıları (rakip, hakem) normal isteklerden uzun sürebilir. */
const AI_TIMEOUT_MS = 120000;
/** Tutanak araması GPU'suz sunucuda 5 sn'yi bulabilir; backend 15 sn'de vazgeçer. */
const RESEARCH_TIMEOUT_MS = 30000;

/**
 * Gerçek backend'e giden çağrılar. Endpoint sözleşmesi contracts/openapi.yaml dosyasındadır.
 * Bu fonksiyonlar yalnızca VITE_USE_MOCKS=false iken kullanılır.
 */
export const liveApi: KursuApi = {
  async health() {
    const { data } = await http.get<HealthResponse>('/health');
    return data;
  },
  async register(payload) {
    const { data } = await http.post<User>('/auth/register', payload);
    return data;
  },
  async verifyEmail(token) {
    await http.post('/auth/verify-email', { token });
  },
  async resendVerification(email) {
    await http.post('/auth/resend-verification', { email });
  },
  async forgotPassword(email) {
    await http.post('/auth/forgot-password', { email });
  },
  async resetPassword(payload) {
    await http.post('/auth/reset-password', payload);
  },
  async changePassword(payload) {
    const { data } = await http.post<AuthResult>('/auth/change-password', payload);
    return data;
  },
  async changeUsername(username) {
    const { data } = await http.patch<User>('/auth/me', { username });
    return data;
  },
  async deleteAccount(password) {
    await http.post('/auth/delete-account', { password });
  },
  async login(payload) {
    const { data } = await http.post<AuthResult>('/auth/login', payload);
    return data;
  },
  async logout() {
    await http.post('/auth/logout');
  },
  async me() {
    const { data } = await http.get<User>('/auth/me');
    return data;
  },
  async listTopics() {
    const { data } = await http.get<Topic[]>('/topics');
    return data;
  },
  async getGameConfig() {
    const { data } = await http.get<GameConfig>('/game-config');
    return data;
  },
  async listGames() {
    const { data } = await http.get<GameSummary[]>('/games');
    return data;
  },
  async createGame(payload) {
    const { data } = await http.post<Game>('/games', payload);
    return data;
  },
  async renameGame(gameId, name) {
    const { data } = await http.patch<GameSummary>(`/games/${enc(gameId)}`, { name });
    return data;
  },
  async deleteGame(gameId) {
    await http.delete(`/games/${enc(gameId)}`);
  },
  async getGame(gameId) {
    const { data } = await http.get<Game>(`/games/${enc(gameId)}`);
    return data;
  },
  async chooseSide(gameId, sessionNo, side) {
    const { data } = await http.post<Session>(`${sessionPath(gameId, sessionNo)}/side`, { side });
    return data;
  },
  async submitTurn(gameId, sessionNo, payload) {
    const { data } = await http.post<TurnResult>(`${sessionPath(gameId, sessionNo)}/turns`, payload, {
      timeout: AI_TIMEOUT_MS,
    });
    return data;
  },
  async requestOpponentTurn(gameId, sessionNo) {
    const { data } = await http.post<OpponentTurnResult>(
      `${sessionPath(gameId, sessionNo)}/opponent-turn`,
      undefined,
      { timeout: AI_TIMEOUT_MS },
    );
    return data;
  },
  async streamOpponentTurn(gameId, sessionNo, onText) {
    // axios yanıtı parça parça okuyamadığı için fetch kullanılır; kimlik ve hata eşlemesi
    // httpClient ile aynıdır.
    const controller = new AbortController();
    const timer = window.setTimeout(() => controller.abort(), AI_TIMEOUT_MS);
    const token = tokenStorage.get();
    const url = `${env.apiBaseUrl}${sessionPath(gameId, sessionNo)}/opponent-turn/stream`;
    try {
      let response: Response;
      try {
        response = await fetch(url, {
          method: 'POST',
          headers: {
            Accept: 'text/event-stream',
            ...(token ? { Authorization: `Bearer ${token}` } : {}),
          },
          signal: controller.signal,
        });
      } catch {
        throw new ApiError(0, 'NETWORK_ERROR', messageFor(0));
      }
      if (!response.ok || !response.body) {
        const body = (await response.json().catch(() => undefined)) as ApiErrorBody | undefined;
        if (response.status === 401 && token) {
          tokenStorage.clear();
          window.dispatchEvent(new Event(UNAUTHORIZED_EVENT));
        }
        throw new ApiError(
          response.status,
          body?.code ?? 'REQUEST_FAILED',
          messageFor(response.status, body?.code, body?.detail),
        );
      }
      return await readOpponentStream(response.body, onText);
    } catch (err) {
      if (controller.signal.aborted) throw new ApiError(0, 'NETWORK_ERROR', messageFor(0));
      throw err;
    } finally {
      window.clearTimeout(timer);
    }
  },
  async evaluateSession(gameId, sessionNo) {
    const { data } = await http.post<EvaluationResult>(
      `${sessionPath(gameId, sessionNo)}/evaluation`,
      undefined,
      { timeout: AI_TIMEOUT_MS },
    );
    return data;
  },
  async getVerdict(gameId, sessionNo) {
    const { data } = await http.get<Verdict>(`${sessionPath(gameId, sessionNo)}/verdict`);
    return data;
  },
  async getResults(gameId) {
    const { data } = await http.get<GameResults>(`/games/${enc(gameId)}/results`);
    return data;
  },
  async getLeaderboard(limit = 20) {
    const { data } = await http.get<Leaderboard>('/leaderboard', { params: { limit } });
    return data;
  },
  async getResearchOverview() {
    const { data } = await http.get<ResearchOverview>('/research/overview');
    return data;
  },
  async searchResearch(params) {
    const { data } = await http.get<ResearchResults>('/research/search', {
      params,
      timeout: RESEARCH_TIMEOUT_MS,
    });
    return data;
  },
  async answerResearch(payload) {
    // Bulma ve yazma (gerekirse bir kez yeniden) birkaç saniye, kötü durumda bir dakikayı bulabilir.
    const { data } = await http.post<ResearchAnswer>('/research/answer', payload, {
      timeout: AI_TIMEOUT_MS,
    });
    return data;
  },
  async getAdminStats() {
    const { data } = await http.get<AdminStats>('/admin/stats');
    return data;
  },
  async getResearchSpeech(speechId) {
    const { data } = await http.get<ResearchSpeech>(`/research/speeches/${enc(speechId)}`, {
      timeout: RESEARCH_TIMEOUT_MS,
    });
    return data;
  },
};
