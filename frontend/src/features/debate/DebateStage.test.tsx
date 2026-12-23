import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { beforeAll, beforeEach, describe, expect, it, vi } from 'vitest';
import { MOCK_METRICS, MOCK_TOPICS } from '../../mocks/mockData';
import type { Metric, Session, Turn } from '../../types/api';
import { DebateStage } from './DebateStage';

const METRICS: Metric[] = MOCK_METRICS.map((m) => ({ id: m.id, name: m.name, value: 50, min: m.min, max: m.max }));

const LONG_ANSWER = [
  'Karşı tarafın önerisi kısa vadeli kazanımlara odaklanıyor; uzun vadeli etkileri yeterince değerlendirmiyor.',
  'Birincisi, bütçe üzerindeki yük ilk yıldan sonra artarak sürer ve başka hizmetlerden kesinti gerektirir.',
  'İkincisi, aynı kaynak hat ve sefer sayısına ayrılırsa öğrenciler dahil herkes daha sık ve güvenilir ulaşım bulur.',
  'Son olarak, ücretsizlik talebi artırır ama kapasite artmazsa kalabalık ve gecikme de artar.',
].join('\n\n');

function turn(index: number, speaker: Turn['speaker'], text: string): Turn {
  return { id: `t${index}`, speaker, text, created_at: '2026-12-14T10:00:00Z', citations: [] };
}

function session(overrides: Partial<Session> = {}): Session {
  return {
    session_no: 1,
    topic: MOCK_TOPICS[0],
    player_side: 'for',
    status: 'awaiting_player',
    next_speaker: 'player',
    rounds_played: 1,
    max_rounds: 3,
    turns: [turn(0, 'player', 'Açılış argümanım.'), turn(1, 'opponent', LONG_ANSWER)],
    verdict_available: false,
    adopted_side: null,
    ...overrides,
  };
}

function renderStage(props: Partial<Parameters<typeof DebateStage>[0]> = {}) {
  const s = props.session ?? session();
  return render(
    <MemoryRouter>
      <DebateStage
        session={s}
        sessions={[s]}
        metrics={METRICS}
        busy={null}
        pendingText={null}
        transcript={<ol />}
        focus={<p>Yazma alanı</p>}
        {...props}
      />
    </MemoryRouter>,
  );
}

describe('DebateStage', () => {
  // jsdom sayfa kaydırmayı desteklemez; sahne açılışta sayfayı başa alır.
  beforeAll(() => {
    window.scrollTo = vi.fn() as unknown as typeof window.scrollTo;
  });

  beforeEach(() => window.localStorage.clear());

  it('opens a new session with an intro that ends on a briefing, played once', async () => {
    const choosing = session({ status: 'choosing_side', player_side: null, turns: [] });
    const first = renderStage({ session: choosing });

    const intro = screen.getByRole('region', { name: 'Oturum girişi' });
    expect(within(intro).getByText('Oturum I / I')).toBeInTheDocument();
    // Giriş sürerken paneller ve taraf kartları gösterilmez.
    expect(screen.queryByText('Hangi kürsüye çıkacaksınız?')).not.toBeInTheDocument();

    // "Geç" sahneyi atlar ama hazırlık kartında durur: iki tez ve kaynakları.
    await userEvent.click(within(intro).getByRole('button', { name: /Geç/ }));
    const links = within(intro).getAllByRole('link', { name: /Meclis kaydında kaynaklar/ });
    expect(links[0].getAttribute('href')).toContain(`oyun=${MOCK_TOPICS[0].id}`);
    expect(links.map((a) => new URL(a.getAttribute('href')!, 'http://x').searchParams.get('tez'))).toEqual([
      'for',
      'against',
    ]);
    // Kartın tamamı bağlantı: tez metni de bağlantının içinde.
    expect(links[1]).toHaveTextContent(MOCK_TOPICS[0].positions.against);

    await userEvent.click(within(intro).getByRole('button', { name: 'Kürsüye çık' }));
    expect(await screen.findByText('Hangi kürsüye çıkacaksınız?', {}, { timeout: 3000 })).toBeInTheDocument();
    expect(screen.queryByRole('region', { name: 'Oturum girişi' })).not.toBeInTheDocument();
    // Kaynak bağlantıları artık taraf seçiminde değil, girişin hazırlık kartında.
    expect(screen.queryByRole('link', { name: /kaynak/i })).not.toBeInTheDocument();

    // Aynı oturum yeniden açılınca giriş tekrar oynamaz.
    first.unmount();
    renderStage({ session: choosing });
    expect(screen.queryByRole('region', { name: 'Oturum girişi' })).not.toBeInTheDocument();
    expect(screen.getByText('Hangi kürsüye çıkacaksınız?')).toBeInTheDocument();
  });

  it('returns from the study room to the briefing, not to the start of the intro', async () => {
    const choosing = session({ status: 'choosing_side', player_side: null, turns: [] });
    const first = renderStage({ session: choosing });
    await userEvent.click(screen.getByRole('button', { name: /Geç/ }));
    await userEvent.click(screen.getAllByRole('link', { name: /Meclis kaydında kaynaklar/ })[0]);
    first.unmount();

    renderStage({ session: choosing });
    const intro = screen.getByRole('region', { name: 'Oturum girişi' });
    expect(within(intro).queryByText('Genel Kurul toplanıyor')).not.toBeInTheDocument();
    expect(within(intro).getByRole('button', { name: 'Kürsüye çık' })).toBeInTheDocument();
  });

  it('lets the player choose a side from the thesis cards', async () => {
    const onChooseSide = vi.fn();
    window.localStorage.setItem('kursu.intro..1', 'seen');
    renderStage({ session: session({ status: 'choosing_side', player_side: null, turns: [] }), onChooseSide });

    expect(screen.getByText('Hangi kürsüye çıkacaksınız?')).toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: new RegExp(MOCK_TOPICS[0].positions.against) }));
    expect(onChooseSide).toHaveBeenCalledWith('against');
  });

  it('shows the speaking order on each side card and which side is being saved', async () => {
    window.localStorage.setItem('kursu.intro..1', 'seen');
    const choosing = session({ status: 'choosing_side', player_side: null, turns: [] });
    const onChooseSide = vi.fn();
    const view = renderStage({ session: choosing, onChooseSide });

    const forCard = screen.getByRole('button', { name: new RegExp(MOCK_TOPICS[0].positions.for) });
    const againstCard = screen.getByRole('button', { name: new RegExp(MOCK_TOPICS[0].positions.against) });
    // Lehinde: siz açarsınız; aleyhinde: rakip açar. Her taraf 3 kez konuşur.
    const order = (card: HTMLElement) => [...card.querySelectorAll('.side-card__dots i')].map((i) => i.className);
    expect(order(forCard)).toEqual(['is-player', 'is-opponent', 'is-player', 'is-opponent', 'is-player', 'is-opponent']);
    expect(order(againstCard)[0]).toBe('is-opponent');
    expect(order(againstCard)[5]).toBe('is-player');

    await userEvent.click(againstCard);
    expect(onChooseSide).toHaveBeenCalledWith('against');
    view.rerender(
      <MemoryRouter>
        <DebateStage
          session={choosing}
          sessions={[choosing]}
          metrics={METRICS}
          busy="side"
          pendingText={null}
          transcript={<ol />}
          onChooseSide={onChooseSide}
        />
      </MemoryRouter>,
    );
    expect(within(againstCard).getByText('Kaydediliyor…')).toBeInTheDocument();
    expect(againstCard).toHaveAttribute('aria-busy', 'true');
    expect(forCard).toBeDisabled();
    expect(screen.getByText('Taraf kaydediliyor…')).toBeInTheDocument();
  });

  it('puts the light on whoever has the floor while reading or writing, and on the whole hall otherwise', async () => {
    const stage = () => screen.getByRole('region', { name: 'Münazara sahnesi' });
    const view = renderStage();
    // Sıra oyuncuda: yazı masası; salonun ışığı oyuncunun kürsüsünde.
    expect(stage()).toHaveClass('is-writing');
    const scene = () => view.container.querySelector('.dstage__scene--flat');
    expect(scene()).toHaveClass('is-focus-player');

    // Bir konuşmayı yeniden oynatmak okuma hâlidir.
    await userEvent.click(screen.getByRole('button', { name: /^II\. konuşma, açılış, rakip: yeniden oynat/ }));
    expect(stage()).toHaveClass('is-reading');
    expect(stage()).not.toHaveClass('is-writing');
    expect(scene()).toHaveClass('is-focus-opponent');
    view.unmount();

    // Taraf seçimi ve karar sinematiktir: salon tam görünür.
    window.localStorage.setItem('kursu.intro..1', 'seen');
    const choosing = renderStage({ session: session({ status: 'choosing_side', player_side: null, turns: [] }) });
    expect(stage()).not.toHaveClass('is-writing');
    expect(stage()).not.toHaveClass('is-reading');
    choosing.unmount();

    const verdict = renderStage({ mode: 'verdict' });
    expect(verdict.container.querySelector('.dstage__scene--flat')).not.toHaveClass('is-focus');
    expect(stage()).not.toHaveClass('is-writing');
    expect(stage()).not.toHaveClass('is-reading');
  });

  it('replays a long speech in full, with speaker and side, and returns to live', async () => {
    renderStage();
    expect(screen.getByText('Yazma alanı')).toBeInTheDocument();

    await userEvent.click(screen.getByRole('button', { name: /^II\. konuşma, açılış, rakip: yeniden oynat/ }));
    const caption = screen.getByRole('article', { name: 'Yapay zekâ rakibi konuşuyor' });
    expect(within(caption).getByText('Aleyhinde')).toBeInTheDocument();
    expect(within(caption).getByText(MOCK_TOPICS[0].positions.against)).toBeInTheDocument();
    // Metnin tamamı panelde: dört paragrafın sonuncusu da görünür.
    expect(within(caption).getByText(/kapasite artmazsa kalabalık ve gecikme de artar/)).toBeInTheDocument();
    expect(within(caption).getAllByText(/./, { selector: '.caption__body p' })).toHaveLength(4);

    await userEvent.click(within(caption).getByRole('button', { name: 'Canlıya dön' }));
    expect(screen.queryByRole('article')).not.toBeInTheDocument();
    expect(screen.getByText('Yazma alanı')).toBeInTheDocument();
  });

  it('shows the opponent answer as it streams', () => {
    renderStage({
      session: session({ status: 'awaiting_opponent', turns: [turn(0, 'player', 'Açılış argümanım.')] }),
      busy: 'opponent',
      opponentText: 'Karşı tarafın önerisi',
    });
    const caption = screen.getByRole('article', { name: 'Yapay zekâ rakibi konuşuyor' });
    expect(within(caption).getByText('Karşı tarafın önerisi')).toBeInTheDocument();
    expect(within(caption).getByText('II. konuşma · Açılış')).toBeInTheDocument();
  });

  it('lists every metric with a bar and shows the verdict changes', async () => {
    renderStage({
      mode: 'verdict',
      metricChanges: [
        { metric_id: 'budget', name: 'Bütçe', before: 50, proposed_delta: -2, applied_delta: -2, after: 48, capped: false },
        { metric_id: 'freedoms', name: 'Özgürlükler', before: 50, proposed_delta: 3, applied_delta: 3, after: 53, capped: false },
      ],
    });
    const panel = screen.getByRole('region', { name: 'Metrikler' });
    // Kararda değişimler kartta; panel kapalı başlar ve istenince açılır.
    const toggle = within(panel).getByRole('button', { name: /Ülke göstergeleri/ });
    expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await userEvent.click(toggle);
    // Katalog değiştikçe sayı da değişir (3.0'da 11); her metrik bir satır.
    expect(within(panel).getAllByRole('listitem')).toHaveLength(METRICS.length);
    expect(within(panel).getByText('2 değişim')).toBeInTheDocument();
    expect(within(panel).getByLabelText('değişim -2')).toBeInTheDocument();
    expect(within(panel).getByLabelText('değişim +3')).toBeInTheDocument();

    expect(screen.getByText('Karar açıklandı')).toBeInTheDocument();
  });

  it('marks where the session is and whose turn it is', () => {
    renderStage();
    const flow = screen.getByRole('list', { name: 'Oturumun akışı' });
    const current = within(flow).getAllByRole('listitem').find((li) => li.getAttribute('aria-current') === 'step');
    expect(current).toHaveTextContent('III. konuşma');
    expect(screen.getByText('Sıra sizde')).toBeInTheDocument();
  });

  it('picks the camera from one menu and draws the flat stage without WebGL', async () => {
    const { container } = renderStage();
    const toggle = screen.getByRole('button', { name: 'Kamera: Otomatik' });
    await userEvent.click(toggle);
    await userEvent.click(screen.getByRole('button', { name: 'Rakip' }));
    expect(screen.getByRole('button', { name: 'Kamera: Rakip' })).toHaveAttribute('aria-expanded', 'false');

    expect(container.querySelector('.dstage__scene--flat')).toBeInTheDocument();
    expect(container.querySelector('canvas')).not.toBeInTheDocument();
    await userEvent.click(screen.getByRole('button', { name: 'Kamera: Rakip' }));
    expect(screen.queryByLabelText('3B salon')).not.toBeInTheDocument();
  });
});
