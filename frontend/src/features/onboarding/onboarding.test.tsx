import { act, render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeAll, beforeEach, describe, expect, it, vi } from 'vitest';
import { MOCK_METRICS, MOCK_TOPICS } from '../../mocks/mockData';
import { api } from '../../services';
import type { Metric, Session, User } from '../../types/api';
import { DashboardPage } from '../dashboard/DashboardPage';
import { DebateStage } from '../debate/DebateStage';
import { setIntroState } from '../debate/stage/SessionIntro';
import { isSeen, markSeen, resetOnboarding, setOnboardingEnabled } from './onboardingStorage';
import { PageHint } from './PageHint';
import { cardStyle, Tour } from './Tour';

const current: { user: User | null } = { user: null };

vi.mock('../auth/AuthContext', () => ({
  useCurrentUser: () => current.user,
  useAuth: () => ({ user: current.user }),
}));

const AYSE = { id: 'u-ayse', username: 'ayse', email: 'ayse@kursu.test' } as User;

const METRICS: Metric[] = MOCK_METRICS.map((m) => ({ id: m.id, name: m.name, value: 50, min: m.min, max: m.max }));

function choosingSession(): Session {
  return {
    session_no: 1,
    topic: MOCK_TOPICS[0],
    player_side: null,
    status: 'choosing_side',
    next_speaker: null,
    rounds_played: 0,
    max_rounds: 3,
    turns: [],
    verdict_available: false,
    adopted_side: null,
  } as Session;
}

function renderStage(props: Partial<Parameters<typeof DebateStage>[0]> = {}) {
  const s = props.session ?? choosingSession();
  return render(
    <MemoryRouter>
      <DebateStage
        session={s}
        sessions={[s]}
        metrics={METRICS}
        busy={null}
        pendingText={null}
        transcript={<ol />}
        {...props}
      />
    </MemoryRouter>,
  );
}

describe('First-run onboarding', () => {
  beforeAll(() => {
    window.scrollTo = vi.fn() as unknown as typeof window.scrollTo;
  });

  beforeEach(() => {
    window.localStorage.clear();
    current.user = AYSE;
    setOnboardingEnabled(true);
  });

  afterEach(() => {
    setOnboardingEnabled(false);
    vi.restoreAllMocks();
  });

  it('walks a tour forward and back, skips a step whose target is missing and closes on Escape', async () => {
    const user = userEvent.setup();
    const onClose = vi.fn();
    render(
      <>
        <button type="button">Önceki odak</button>
        <div data-tour="one">Bir</div>
        <div data-tour="three">Üç</div>
        <Tour
          label="Deneme turu"
          onClose={onClose}
          steps={[
            { target: 'one', title: 'Birinci', text: 'İlk adım.' },
            { target: 'missing', title: 'Yok', text: 'Atlanır.' },
            { target: 'three', title: 'Üçüncü', text: 'Son adım.' },
          ]}
        />
      </>,
    );

    const dialog = await screen.findByRole('dialog', { name: 'Deneme turu' });
    expect(dialog).toHaveFocus();
    expect(within(dialog).getByText('I / II')).toBeInTheDocument();
    expect(within(dialog).getByRole('heading', { name: 'Birinci' })).toBeInTheDocument();

    await user.click(within(dialog).getByRole('button', { name: 'İleri' }));
    expect(within(dialog).getByRole('heading', { name: 'Üçüncü' })).toBeInTheDocument();
    expect(within(dialog).getByRole('button', { name: 'Anladım' })).toBeInTheDocument();
    expect(within(dialog).queryByRole('button', { name: 'Geç' })).not.toBeInTheDocument();

    await user.click(within(dialog).getByRole('button', { name: 'Geri' }));
    expect(within(dialog).getByRole('heading', { name: 'Birinci' })).toBeInTheDocument();

    await user.keyboard('{Escape}');
    expect(onClose).toHaveBeenCalledTimes(1);
  });

  it('keeps the seen flags per user and brings everything back on reset', () => {
    markSeen('u-ayse', 'site');
    expect(isSeen('u-ayse', 'site')).toBe(true);
    expect(isSeen('u-bora', 'site')).toBe(false);
    resetOnboarding('u-ayse');
    expect(isSeen('u-ayse', 'site')).toBe(false);
  });

  it('greets a new player on the dashboard once', async () => {
    const user = userEvent.setup();
    vi.spyOn(api, 'listGames').mockResolvedValue([]);
    const first = render(
      <MemoryRouter>
        <DashboardPage />
      </MemoryRouter>,
    );

    // Without the site header only the last step's target (the start button) is on the page.
    const dialog = await screen.findByRole('dialog', { name: 'Site tanıtımı' });
    expect(within(dialog).getByRole('heading', { name: 'Hazırsan başla' })).toBeInTheDocument();
    await user.click(within(dialog).getByRole('button', { name: 'Anladım' }));
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

    first.unmount();
    render(
      <MemoryRouter>
        <DashboardPage />
      </MemoryRouter>,
    );
    expect(await screen.findByRole('link', { name: 'Yeni oyun başlat' })).toBeInTheDocument();
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });

  it('starts the stage tour only after the session intro, at side choice', async () => {
    const user = userEvent.setup();
    const intro = renderStage();
    // The intro plays first; the tour waits for it.
    expect(screen.getByRole('region', { name: 'Oturum girişi' })).toBeInTheDocument();
    expect(screen.queryByRole('dialog', { name: 'Sahne tanıtımı' })).not.toBeInTheDocument();
    intro.unmount();

    setIntroState('', 1, 'seen');
    const stage = renderStage();
    const dialog = await screen.findByRole('dialog', { name: 'Sahne tanıtımı' });
    expect(within(dialog).getByText('I / V')).toBeInTheDocument();
    expect(within(dialog).getByRole('heading', { name: 'Bu oturumun konusu' })).toBeInTheDocument();
    await user.click(within(dialog).getByRole('button', { name: 'İleri' }));
    expect(within(dialog).getByRole('heading', { name: 'Ülke göstergeleri' })).toBeInTheDocument();
    await user.click(within(dialog).getByRole('button', { name: 'Geç' }));
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();

    stage.unmount();
    renderStage();
    expect(screen.getByText('Hangi kürsüye çıkacaksınız?')).toBeInTheDocument();
    expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
  });

  it('explains the bars on the first verdict', async () => {
    renderStage({
      mode: 'verdict',
      session: { ...choosingSession(), status: 'finished', player_side: 'for' } as Session,
      focus: <ul data-tour="verdict-bars" aria-label="Metrik değişimleri" />,
    });
    const dialog = await screen.findByRole('dialog', { name: 'Karar tanıtımı' });
    expect(within(dialog).getByRole('heading', { name: 'Kararın ülkeye etkisi' })).toBeInTheDocument();
  });

  it('closes a page hint for good, until the onboarding is reset', async () => {
    const user = userEvent.setup();
    const first = render(<PageHint id="hint-study" />);
    expect(screen.getByRole('note', { name: 'İpucu' })).toHaveTextContent('Kartlarıma ekle');
    await user.click(screen.getByRole('button', { name: 'İpucunu kapat' }));
    expect(screen.queryByRole('note')).not.toBeInTheDocument();

    first.unmount();
    render(<PageHint id="hint-study" />);
    expect(screen.queryByRole('note')).not.toBeInTheDocument();
    act(() => resetOnboarding('u-ayse'));
    expect(screen.getByRole('note', { name: 'İpucu' })).toBeInTheDocument();
  });
});

describe('Tour card placement', () => {
  it('keeps a tall card on screen: beside a tall panel instead of running off the bottom', () => {
    // A tester's screen (1600×870): the metrics panel on the right, its card ~340 px tall. The card
    // used to be placed under the panel on a 210 px estimate and its buttons fell off the screen.
    vi.spyOn(window, 'innerWidth', 'get').mockReturnValue(1600);
    vi.spyOn(window, 'innerHeight', 'get').mockReturnValue(870);
    const panel = { top: 96, bottom: 551, left: 1200, right: 1562, width: 362, height: 455 } as DOMRect;

    const style = cardStyle(panel, 340);
    expect(style.left).toBe(1200 - 8 - 12 - 360);
    expect(style.top).toBeGreaterThanOrEqual(16);
    expect((style.top as number) + 340).toBeLessThanOrEqual(870 - 16);

    // A short card still goes under the panel when it fits there.
    expect(cardStyle(panel, 150)).toMatchObject({ top: 551 + 8 + 12 });
    vi.restoreAllMocks();
  });
});
