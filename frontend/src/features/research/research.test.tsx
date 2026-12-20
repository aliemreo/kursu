import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import App from '../../App';
import { ApiError, ERROR_MESSAGES } from '../../lib/errors';
import { tokenStorage } from '../../lib/tokenStorage';
import { mockApi } from '../../mocks/mockApi';
import { DEMO_USER } from '../../mocks/mockData';
import { AuthProvider } from '../auth/AuthContext';
import { resetResearchOverviewCache } from './hooks';

async function loginDemo() {
  const result = await mockApi.login({ email: DEMO_USER.email, password: DEMO_USER.password });
  tokenStorage.set(result.access_token);
}

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <AuthProvider>
        <App />
      </AuthProvider>
    </MemoryRouter>,
  );
}

const SEARCH_TIMEOUT = { timeout: 4000 };

describe('Çalışma Salonu', () => {
  beforeEach(() => {
    tokenStorage.clear();
    window.localStorage.clear();
    resetResearchOverviewCache();
  });
  afterEach(() => vi.restoreAllMocks());

  it('shows the cover without an account, with the source and a login call to action', async () => {
    renderAt('/calisma');

    expect(await screen.findByRole('heading', { name: 'Kürsüye çıkmadan önce tutanağa bakın.' })).toBeInTheDocument();
    expect(screen.getByText(/100 bini aşkın konuşma/)).toBeInTheDocument();
    expect(screen.getByText('Kaynak: ParlaMint-TR 5.0, CC BY 4.0')).toBeInTheDocument();
    expect(screen.getByText(/Kayıtlar Kasım 2022'de biter/)).toBeInTheDocument();
    expect(screen.getByText(/kurgusal bir eğitim simülasyonudur/)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Giriş yap ve sor' })).toBeInTheDocument();
    // Oyun kataloğundaki konular, kapsamın Türkçe konu adıyla.
    expect(await screen.findByText('Toplu taşıma')).toBeInTheDocument();
    expect(screen.getByText('Ulaşım')).toBeInTheDocument();
  });

  it('sends a signed-out visitor to the login page, then back to the search', async () => {
    const user = userEvent.setup();
    renderAt('/calisma');

    await user.type(await screen.findByRole('searchbox'), 'Kanal İstanbul');
    await user.click(screen.getByRole('button', { name: 'Giriş yap ve sor' }));
    expect(await screen.findByRole('heading', { name: 'Giriş yap' })).toBeInTheDocument();

    await user.type(screen.getByLabelText(/E-posta/), DEMO_USER.email);
    await user.type(screen.getByLabelText(/Şifre/), DEMO_USER.password);
    await user.click(screen.getByRole('button', { name: /Giriş yap/ }));
    expect(
      await screen.findByRole('heading', { level: 1, name: 'Kanal İstanbul' }, SEARCH_TIMEOUT),
    ).toBeInTheDocument();
  });

  it('shows both sides side by side with names, and saves a card', async () => {
    await loginDemo();
    const user = userEvent.setup();
    renderAt('/calisma/ara?q=Kanal%20%C4%B0stanbul');

    const government = await screen.findByRole('region', { name: /İktidar/ }, SEARCH_TIMEOUT);
    const opposition = screen.getByRole('region', { name: /Muhalefet/ });
    await within(government).findAllByRole('article', {}, SEARCH_TIMEOUT);
    const govHits = within(government).getAllByRole('article');
    const oppHits = within(opposition).getAllByRole('article');
    expect(govHits.length).toBe(oppHits.length);
    expect(within(govHits[0]).getByText(/\(AKP\) · Milletvekili · İktidar$/)).toBeInTheDocument();
    expect(screen.getByText(/Metinler tutanaktaki gibidir, kısaltılmaz ve düzeltilmez/)).toBeInTheDocument();

    await user.click(within(govHits[0]).getByRole('button', { name: 'Kartlarıma ekle' }));
    expect(await within(govHits[0]).findByRole('button', { name: 'Kartlarımda' })).toBeDisabled();
    expect(screen.getByRole('link', { name: 'Kartlarım (1)' })).toBeInTheDocument();

    await user.click(screen.getByRole('link', { name: 'Kartlarım (1)' }));
    expect(await screen.findByRole('heading', { name: /Kartlarım/ })).toBeInTheDocument();
    const card = screen.getByRole('article');
    expect(within(card).getByText('Arama: “Kanal İstanbul”')).toBeInTheDocument();
    await user.click(within(card).getByRole('button', { name: 'Kaldır' }));
    expect(await screen.findByText('Henüz kartınız yok')).toBeInTheDocument();
  });

  it('copies a quote with its source line', async () => {
    await loginDemo();
    const user = userEvent.setup();
    const writeText = vi.spyOn(navigator.clipboard, 'writeText').mockResolvedValue();
    renderAt('/calisma/ara?q=2016%20asgari%20%C3%BCcret%20art%C4%B1%C5%9F%C4%B1');

    const [first] = await screen.findAllByRole('article', {}, SEARCH_TIMEOUT);
    await user.click(within(first).getByRole('button', { name: 'Alıntıyı kopyala' }));

    expect(writeText).toHaveBeenCalledOnce();
    expect(writeText.mock.calls[0][0]).toMatch(
      /^«.+» — .+ \(.+\), (Milletvekili|Bakan), TBMM Genel Kurulu, \d+ \S+ \d{4}\.\nKaynak: ParlaMint-TR 5\.0 \(CC BY 4\.0\), tbmm-/,
    );
    expect(await within(first).findByText('Alıntı kaynağıyla kopyalandı.')).toBeInTheDocument();
  });

  it('opens the whole speech in a panel that Escape closes', async () => {
    await loginDemo();
    const user = userEvent.setup();
    renderAt('/calisma/ara?q=Kanal%20%C4%B0stanbul');

    const [first] = await screen.findAllByRole('article', {}, SEARCH_TIMEOUT);
    const open = within(first).getByRole('button', { name: 'Konuşmanın tamamını oku' });
    await user.click(open);
    const dialog = await screen.findByRole('dialog');
    expect(within(dialog).getByText(/Konuşmanın tamamı/)).toBeInTheDocument();
    expect(within(dialog).getByRole('button', { name: 'Kapat' })).toHaveFocus();

    await user.keyboard('{Escape}');
    await waitFor(() => expect(screen.queryByRole('dialog')).not.toBeInTheDocument());
    expect(open).toHaveFocus();
  });

  it('shows a friendly message when the archive is down', async () => {
    await loginDemo();
    vi.spyOn(mockApi, 'searchResearch').mockRejectedValue(
      new ApiError(503, 'RESEARCH_UNAVAILABLE', ERROR_MESSAGES.RESEARCH_UNAVAILABLE),
    );
    renderAt('/calisma/ara?q=Kanal%20%C4%B0stanbul');

    expect(await screen.findByText('Meclis arşivi şu anda kapalı')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Tekrar dene' })).toBeInTheDocument();
    expect(screen.getByText('Kaynak: ParlaMint-TR 5.0, CC BY 4.0')).toBeInTheDocument();
  });

  it('opens prepared for the game: the topic preset and the curated excerpts by thesis', async () => {
    await loginDemo();
    renderAt('/calisma/ara?oyun=public-transport&tez=against&oyun_id=7f0c3a1e-2b4d-4c6e-8f10-123456789abc');

    expect(
      await screen.findByRole('heading', { level: 1, name: 'öğrencilere ücretsiz toplu taşıma' }, SEARCH_TIMEOUT),
    ).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Tezini destekleyen' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Rakibin kullanabileceği' })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Oyuna dön' })).toHaveAttribute(
      'href',
      '/games/7f0c3a1e-2b4d-4c6e-8f10-123456789abc',
    );
    expect(screen.getByLabelText('Konu')).toHaveValue('transportation');
  });

  it("opens the whole speech of a game excerpt, so the quote can be checked", async () => {
    await loginDemo();
    const user = userEvent.setup();
    renderAt('/calisma/ara?oyun=public-transport&tez=against&oyun_id=7f0c3a1e-2b4d-4c6e-8f10-123456789abc');

    const prep = (await screen.findByRole('heading', { name: 'Tezini destekleyen' }, SEARCH_TIMEOUT)).closest(
      'section',
    ) as HTMLElement;
    const [open] = within(prep).getAllByRole('button', { name: 'Konuşmanın tamamını oku' });
    const excerpt = (open.closest('li')?.querySelector('blockquote')?.textContent ?? '').replace(/^«|»$/g, '');
    await user.click(open);

    const dialog = await screen.findByRole('dialog');
    // The search words are marked in the speech, so the paragraph is matched as a whole.
    expect(
      await within(dialog).findByText(
        (_, el) => !!el?.classList.contains('speech-drawer__para') && el.textContent === excerpt,
      ),
    ).toBeInTheDocument();
    await user.keyboard('{Escape}');
    await waitFor(() => expect(screen.queryByRole('dialog')).not.toBeInTheDocument());
    expect(open).toHaveFocus();
  });

  it('filters by legislative term or years and clears every filter at once', async () => {
    await loginDemo();
    const user = userEvent.setup();
    const search = vi.spyOn(mockApi, 'searchResearch');
    renderAt('/calisma/ara?q=' + encodeURIComponent('asgari ücret'));

    const filters = await screen.findByRole('form', { name: 'Filtreler' }, SEARCH_TIMEOUT);
    expect(within(filters).getByRole('button', { name: 'Tümü' })).toHaveAttribute('aria-pressed', 'true');

    await user.click(within(filters).getByRole('button', { name: /26\. Dönem/ }));
    await waitFor(() =>
      expect(search).toHaveBeenLastCalledWith(
        expect.objectContaining({ date_from: '2015-11-17', date_to: '2018-07-06' }),
      ),
    );
    expect(within(filters).getByRole('button', { name: /26\. Dönem/ })).toHaveAttribute('aria-pressed', 'true');

    await user.selectOptions(within(filters).getByLabelText('Başlangıç yılı'), '2019');
    await waitFor(() =>
      expect(search).toHaveBeenLastCalledWith(
        expect.objectContaining({ date_from: '2018-01-01', date_to: '2019-12-31' }),
      ),
    );

    await user.click(within(filters).getByRole('button', { name: 'İktidar' }));
    expect(within(filters).getByText(/2 filtre açık/)).toBeInTheDocument();
    await user.click(within(filters).getByRole('button', { name: 'Temizle' }));
    await waitFor(() =>
      expect(search).toHaveBeenLastCalledWith(
        expect.objectContaining({ date_from: undefined, date_to: undefined, side: undefined }),
      ),
    );
    expect(within(filters).queryByText(/filtre açık/)).not.toBeInTheDocument();
  });

  it('answers the question above the results, with sources that open the speech', async () => {
    await loginDemo();
    const user = userEvent.setup();
    renderAt('/calisma/ara?q=' + encodeURIComponent('Asgari ücretin artırılmasını kimler destekledi?'));

    const panel = await screen.findByRole('region', { name: 'Bulunan konuşmalara göre' }, SEARCH_TIMEOUT);
    await within(panel).findByText(/^Bulunan konuşmalara göre .+ şunu söyledi: «/, {}, SEARCH_TIMEOUT);
    const cites = within(panel).getAllByRole('button', { name: /^Kaynak \d+: / });
    expect(cites.length).toBeGreaterThanOrEqual(2);
    expect(within(panel).getByText(/bir dil modeli yalnızca yukarıdaki konuşmalardan yazdı/)).toBeInTheDocument();
    // Both sides are cited in the source list.
    const sources = within(panel).getByRole('list', { name: 'Özetin dayandığı konuşmalar' });
    expect(within(sources).getByText(/· İktidar$/)).toBeInTheDocument();
    expect(within(sources).getByText(/· Muhalefet$/)).toBeInTheDocument();

    await user.click(cites[0]);
    expect(await screen.findByRole('dialog')).toBeInTheDocument();
    await user.keyboard('{Escape}');
    await waitFor(() => expect(cites[0]).toHaveFocus());
  });

  it('copies the answer with numbered sources and the source line', async () => {
    await loginDemo();
    const user = userEvent.setup();
    const writeText = vi.spyOn(navigator.clipboard, 'writeText').mockResolvedValue();
    renderAt('/calisma/ara?q=' + encodeURIComponent('Kanal İstanbul projesine hangi itirazlar yapıldı?'));

    const panel = await screen.findByRole('region', { name: 'Bulunan konuşmalara göre' }, SEARCH_TIMEOUT);
    await user.click(await within(panel).findByRole('button', { name: 'Özeti kaynaklarıyla kopyala' }, SEARCH_TIMEOUT));

    const text = writeText.mock.calls[0][0];
    expect(text).toMatch(/» \[1\]/);
    expect(text).toMatch(/\n\[1\] .+, TBMM Genel Kurulu, \d+ \S+ \d{4}, tbmm-/);
    expect(text).toMatch(/Kaynak: ParlaMint-TR 5\.0 \(CC BY 4\.0\)\.$/);
  });

  it('says so when the passages do not answer the question', async () => {
    await loginDemo();
    vi.spyOn(mockApi, 'answerResearch').mockResolvedValue({
      query: 'Mars görevi',
      status: 'refused',
      sentences: [],
      sources: [],
      problems: [],
      model: 'mock',
    });
    renderAt('/calisma/ara?q=' + encodeURIComponent('Mars görevi'));

    expect(await screen.findByRole('heading', { name: 'Cevap bulunamadı' })).toBeInTheDocument();
    expect(screen.getByText(/Kaynaklarda bu konuda yeterli bilgi bulunamadı\./)).toBeInTheDocument();
  });

  it('marks sentences that failed the checks', async () => {
    await loginDemo();
    const [hit] = (await import('../../mocks/researchPassages')).RESEARCH_PASSAGES;
    vi.spyOn(mockApi, 'answerResearch').mockResolvedValue({
      query: 'Kanal',
      status: 'answered',
      sentences: [{ text: 'Doğrulanamayan bir ifade.', sources: [1], problems: ['unverified_quote'] }],
      sources: [hit],
      problems: ['unverified_quote'],
      model: 'mock',
    });
    renderAt('/calisma/ara?q=Kanal');

    expect(
      await screen.findByRole('img', { name: 'Alıntı, gösterilen konuşmada birebir bulunamadı.' }),
    ).toBeInTheDocument();
    expect(screen.getByText(/işaretli ifadeler kayıtla denetimden geçmedi/)).toBeInTheDocument();
  });

  it('keeps the results when the answer cannot be written', async () => {
    await loginDemo();
    vi.spyOn(mockApi, 'answerResearch').mockRejectedValue(
      new ApiError(503, 'ANSWER_UNAVAILABLE', ERROR_MESSAGES.ANSWER_UNAVAILABLE),
    );
    renderAt('/calisma/ara?q=Kanal%20%C4%B0stanbul');

    expect(await screen.findByText(ERROR_MESSAGES.ANSWER_UNAVAILABLE)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Özeti tekrar dene' })).toBeInTheDocument();
    expect((await screen.findAllByRole('article', {}, SEARCH_TIMEOUT)).length).toBeGreaterThan(0);
  });
});
