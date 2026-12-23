import {
  createContext,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from 'react';
import { UNAUTHORIZED_EVENT } from '../../lib/httpClient';
import { tokenStorage } from '../../lib/tokenStorage';
import { api } from '../../services';
import type { Credentials, PasswordChange, Registration, User } from '../../types/api';

interface AuthContextValue {
  user: User | null;
  isLoading: boolean;
  login: (payload: Credentials) => Promise<void>;
  /** Hesabı açar ve doğrulama e-postası gönderir; oturum açmaz. */
  register: (payload: Registration) => Promise<void>;
  logout: () => Promise<void>;
  /** Şifreyi değiştirir; diğer cihazlar çıkış yapar, bu cihaz yeni token ile açık kalır. */
  changePassword: (payload: PasswordChange) => Promise<void>;
  /** Kullanıcı adını değiştirir; başlıktaki ad da hemen yenilenir. */
  changeUsername: (username: string) => Promise<void>;
  /** Hesabı ve oyunlarını siler, ardından oturumu kapatır. */
  deleteAccount: (password: string) => Promise<void>;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // Sayfa yenilendiğinde kayıtlı token ile oturumu geri yükle.
  useEffect(() => {
    let active = true;

    async function restoreSession() {
      if (!tokenStorage.get()) {
        setIsLoading(false);
        return;
      }
      try {
        const me = await api.me();
        if (active) setUser(me);
      } catch {
        tokenStorage.clear();
      } finally {
        if (active) setIsLoading(false);
      }
    }

    void restoreSession();
    return () => {
      active = false;
    };
  }, []);

  // Herhangi bir istek 401 dönerse (ör. başka cihazdan çıkış yapıldı) oturumu kapat.
  useEffect(() => {
    const handleUnauthorized = () => setUser(null);
    window.addEventListener(UNAUTHORIZED_EVENT, handleUnauthorized);
    return () => window.removeEventListener(UNAUTHORIZED_EVENT, handleUnauthorized);
  }, []);

  const value = useMemo<AuthContextValue>(
    () => ({
      user,
      isLoading,
      async login(payload) {
        const result = await api.login(payload);
        tokenStorage.set(result.access_token);
        setUser(result.user);
      },
      async register(payload) {
        // Kayıt oturum açmaz: hesap, e-postadaki bağlantı açılınca giriş yapabilir.
        await api.register(payload);
      },
      async logout() {
        try {
          // Backend tüm cihazlardaki token'ları geçersiz kılar.
          await api.logout();
        } catch {
          /* Sunucuya ulaşılamasa da yerel oturum kapatılır. */
        } finally {
          tokenStorage.clear();
          setUser(null);
        }
      },
      async changePassword(payload) {
        const result = await api.changePassword(payload);
        // Eski token artık geçersiz; yenisi saklanmazsa sonraki istek oturumu kapatırdı.
        tokenStorage.set(result.access_token);
        setUser(result.user);
      },
      async changeUsername(username) {
        setUser(await api.changeUsername(username));
      },
      async deleteAccount(password) {
        await api.deleteAccount(password);
        tokenStorage.clear();
        setUser(null);
      },
    }),
    [user, isLoading],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

/** Oturum açmış kullanıcı; AuthProvider dışında (ör. tek bileşen testlerinde) null döner. */
export function useCurrentUser(): User | null {
  return useContext(AuthContext)?.user ?? null;
}

export function useAuth(): AuthContextValue {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth, AuthProvider içinde kullanılmalıdır.');
  }
  return context;
}
