import { useEffect, useRef, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { cx } from '../../../lib/cx';
import { SIDE_LABELS } from '../../../lib/labels';
import { roman } from '../../../lib/roman';
import type { Session, Side } from '../../../types/api';
import type { CameraShot } from './stageModel';

/** Girişin kendiliğinden ilerleyen bölümleri (ms): oturum, gündem, lehinde tez, aleyhinde tez. */
export const INTRO_BEATS = [2600, 3800, 3200, 3200];
/** Son bölüm: hazırlık kartı. Kendiliğinden geçmez; oyuncu "Kürsüye çık" der. */
export const BRIEFING_BEAT = INTRO_BEATS.length;
/** Her bölümde kameranın baktığı yer; hazırlık kartında salon geniş planda bekler. */
export const INTRO_SHOTS: CameraShot[] = ['dome', 'sweep', 'left', 'right', 'wide'];
/** Şeritlerin çekilip panellerin geri gelme süresi. */
export const INTRO_EXIT_MS = 900;

const SIDES: Side[] = ['for', 'against'];

/**
 * Girişin bu tarayıcıdaki durumu: null (izlenmedi), 'prep' (oyuncu hazırlık kartından Çalışma
 * Salonu'na gitti; dönünce kart yeniden açılır) ya da 'seen' (kürsüye çıkıldı).
 */
export type IntroState = 'prep' | 'seen' | null;

const key = (gameId: string, sessionNo: number) => `kursu.intro.${gameId}.${sessionNo}`;

export function introState(gameId: string, sessionNo: number): IntroState {
  try {
    const value = window.localStorage.getItem(key(gameId, sessionNo));
    return value === 'prep' || value === 'seen' ? value : null;
  } catch {
    return null;
  }
}

export function setIntroState(gameId: string, sessionNo: number, state: Exclude<IntroState, null>): void {
  try {
    window.localStorage.setItem(key(gameId, sessionNo), state);
  } catch {
    // Depolama kapalıysa giriş sayfa yenilenince yeniden oynar.
  }
}

interface SessionIntroProps {
  session: Session;
  gameId: string;
  /** Oyundaki oturum sayısı. */
  total: number;
  beat: number;
  /** Giriş bitiyor: şeritler çekilir, yazılar söner. */
  leaving: boolean;
  /** Sahneyi atlayıp hazırlık kartına geçer. */
  onSkip: () => void;
  /** Hazırlık kartından kürsüye çıkar: giriş biter. */
  onFinish: () => void;
  /** Oyuncu bir kaynak bağlantısıyla Çalışma Salonu'na gidiyor. */
  onPrepare: () => void;
}

/**
 * Oturumu açan kısa sahne: siyah şeritler iner, kamera salonun üstünden süzülür ve sırayla
 * oturum, gündem ve iki tez görünür. Sahne bir hazırlık kartında durur: iki tez, her biri için
 * Meclis kaydındaki kaynaklar ve "Kürsüye çık". Sahne boyunca tıklama ya da Enter karta geçer.
 */
export function SessionIntro({
  session,
  gameId,
  total,
  beat,
  leaving,
  onSkip,
  onFinish,
  onPrepare,
}: SessionIntroProps) {
  const skipRef = useRef<HTMLButtonElement>(null);
  const enterRef = useRef<HTMLButtonElement>(null);
  const briefing = beat >= BRIEFING_BEAT;

  useEffect(() => {
    (briefing ? enterRef : skipRef).current?.focus({ preventScroll: true });
  }, [briefing]);

  useEffect(() => {
    if (briefing) return;
    const onKey = (event: KeyboardEvent) => {
      if (event.key === 'Enter' || event.key === 'Escape' || event.key === ' ') {
        event.preventDefault();
        onSkip();
      }
    };
    document.addEventListener('keydown', onKey);
    return () => document.removeEventListener('keydown', onKey);
  }, [briefing, onSkip]);

  const { topic } = session;
  let content: ReactNode;
  if (beat === 0) {
    content = (
      <>
        <p className="intro__eyebrow">
          Oturum {roman(session.session_no)} / {roman(total)}
        </p>
        <p className="intro__line">Genel Kurul toplanıyor</p>
      </>
    );
  } else if (beat === 1) {
    content = (
      <>
        <p className="intro__eyebrow">Gündem</p>
        <h2 className="intro__title">{topic.title}</h2>
        <blockquote className="intro__motion">{topic.motion}</blockquote>
      </>
    );
  } else if (!briefing) {
    const side = beat === 2 ? 'for' : 'against';
    content = (
      <>
        <p className="intro__eyebrow">{SIDE_LABELS[side]}</p>
        <p className="intro__thesis">{topic.positions[side]}</p>
      </>
    );
  } else {
    const url = (side: Side) =>
      `/calisma/ara?${new URLSearchParams({ oyun: topic.id, tez: side, ...(gameId ? { oyun_id: gameId } : {}) })}`;
    content = (
      <>
        <p className="intro__eyebrow">
          Oturum {roman(session.session_no)} / {roman(total)} · Hazırlık
        </p>
        <h2 className="intro__brief-title">{topic.title}</h2>
        <p className="intro__brief-lead">
          Kürsüye çıkmadan önce iki tezin Meclis kaydındaki dayanaklarına bakabilirsiniz.
        </p>
        <div className="intro__sides">
          {SIDES.map((side) => (
            // Kartın tamamı Çalışma Salonu'na, o tezin kaynaklarına götürür.
            <Link
              key={side}
              to={url(side)}
              onClick={onPrepare}
              className={cx('intro__side', `is-${side}`)}
              data-track="study-from-debate"
            >
              <small>{SIDE_LABELS[side]}</small>
              <p>{topic.positions[side]}</p>
              <span className="intro__side-cta">
                Meclis kaydında kaynaklar
                <i aria-hidden="true">→</i>
              </span>
            </Link>
          ))}
        </div>
        <div className="intro__go">
          <button ref={enterRef} type="button" className="intro__enter" onClick={onFinish}>
            <span>Kürsüye çık</span>
            <kbd aria-hidden="true">Enter</kbd>
          </button>
          <span className="intro__go-note">
            Kaynaklar Çalışma Salonu'nda açılır; döndüğünüzde buradan devam edersiniz.
          </span>
        </div>
      </>
    );
  }

  return (
    <section
      className={cx('intro', leaving && 'is-leaving', briefing && 'is-briefing')}
      aria-label="Oturum girişi"
      onClick={briefing ? undefined : onSkip}
    >
      <div className="intro__bar intro__bar--top" />
      <div className="intro__bar intro__bar--bottom" />
      {!leaving && (
        <div
          key={beat}
          className={cx(
            'intro__beat',
            briefing
              ? 'intro__beat--brief'
              : beat >= 2
                ? `intro__beat--third is-${beat === 2 ? 'left' : 'right'}`
                : 'intro__beat--center',
          )}
          aria-live="polite"
        >
          {content}
        </div>
      )}
      {!leaving && !briefing && (
        <button
          ref={skipRef}
          type="button"
          className="intro__skip"
          onClick={(event) => {
            event.stopPropagation();
            onSkip();
          }}
        >
          Geç <kbd>Enter</kbd>
        </button>
      )}
    </section>
  );
}
