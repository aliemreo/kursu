import { fireEvent, render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { useState } from 'react';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import type { EvidenceCard } from '../../services/evidenceCards';
import type { ResearchHit } from '../../types/api';
import { Composer, quoteOf, readDraft, writeDraft } from './Composer';

function card(id: string, topic: string, excerpt: string, speaker: string): EvidenceCard {
  const hit = {
    passage_id: `p-${id}`,
    speech_id: `s-${id}`,
    date: '2019-03-12',
    speaker: 'regular',
    speaker_name: speaker,
    party: 'CHP',
    side: 'opposition',
    topic,
    excerpt,
    passage: excerpt,
    para_ids: [],
  } as unknown as ResearchHit;
  return { id, saved_at: '2026-12-14T10:00:00Z', query: 'toplu taşıma', hit };
}

const CARDS = [
  card('a', 'transport', 'Toplu taşımada sefer sayısı yetersizdir.', 'Ayşe Yılmaz'),
  card('b', 'education', 'Okul servisleri ücretsiz olmalıdır.', 'Mehmet Demir'),
];

const OPPONENT = { text: 'Rakibin ilk paragrafı.\n\nRakibin ikinci paragrafı.', note: 'II. konuşma · Açılış', source: 'Kaynak konuşma · ParlaMint-TR' };

function Harness({
  cards = CARDS,
  onSubmit = () => {},
  opponentLast = OPPONENT,
}: {
  cards?: EvidenceCard[];
  onSubmit?: () => void;
  opponentLast?: typeof OPPONENT | null;
}) {
  const [draft, setDraft] = useState('');
  return (
    <MemoryRouter>
      <Composer
        draft={draft}
        onDraft={setDraft}
        onSubmit={onSubmit}
        sending={false}
        maxLength={4000}
        side="for"
        thesis="Ücretsiz toplu taşıma eğitime erişimi kolaylaştırır."
        motion="Büyükşehirlerde toplu taşıma öğrencilere ücretsiz olmalıdır."
        turnNumber={3}
        turnRole="II. tur"
        maxRounds={3}
        remaining={2}
        opponentLast={opponentLast ?? undefined}
        cards={cards}
        researchTopic={'transport' as ResearchHit['topic']}
        prepareUrl="/calisma/ara?oyun=t&tez=for"
      />
    </MemoryRouter>
  );
}

describe('Composer', () => {
  it('shows who speaks, which turn and the rounds left', () => {
    render(<Harness />);
    expect(screen.getByLabelText('Sizin konuşmanız')).toBeInTheDocument();
    expect(screen.getByText('Lehinde')).toBeInTheDocument();
    expect(screen.getByText('III. konuşma · II. tur')).toBeInTheDocument();
    expect(screen.getByText('2 konuşma hakkınız kaldı')).toBeInTheDocument();
    expect(screen.getByText('Ücretsiz toplu taşıma eğitime erişimi kolaylaştırır.')).toBeInTheDocument();
  });

  it('shows the motion while the player writes', () => {
    render(<Harness />);
    expect(screen.getByText('Önerge:').closest('p')).toHaveTextContent(
      'Önerge: Büyükşehirlerde toplu taşıma öğrencilere ücretsiz olmalıdır.',
    );
  });

  it('sends only when there is text, also with Ctrl+Enter', async () => {
    const onSubmit = vi.fn();
    render(<Harness onSubmit={onSubmit} />);
    const send = screen.getByRole('button', { name: /Gönder/ });
    expect(send).toBeDisabled();

    await userEvent.type(screen.getByLabelText('Sizin konuşmanız'), 'Argümanım');
    expect(send).toBeEnabled();
    await userEvent.keyboard('{Control>}{Enter}{/Control}');
    expect(onSubmit).toHaveBeenCalledTimes(1);
    await userEvent.click(send);
    expect(onSubmit).toHaveBeenCalledTimes(2);
  });

  it('inserts a saved card as a quote at the cursor, cards of this topic first', async () => {
    render(<Harness />);
    const input = screen.getByLabelText('Sizin konuşmanız') as HTMLTextAreaElement;
    await userEvent.type(input, 'Başı. Sonu.');
    input.setSelectionRange(5, 5);

    const tool = screen.getByRole('button', { name: /Kanıt ekle/ });
    expect(tool).toHaveTextContent('1');
    await userEvent.click(tool);
    const menu = screen.getByRole('group', { name: 'Kanıt kartları' });
    const groups = within(menu).getAllByText(/kartlarınız/i).map((el) => el.textContent);
    expect(groups).toEqual(['Bu konu için kartlarınız', 'Diğer kartlarınız']);

    await userEvent.click(within(menu).getByText('Toplu taşımada sefer sayısı yetersizdir.'));
    expect(input.value).toBe(`Başı. ${quoteOf(CARDS[0])} Sonu.`);
    expect(input.value).toContain('«Toplu taşımada sefer sayısı yetersizdir.» (Ayşe Yılmaz, CHP,');
    expect(tool).toHaveAttribute('aria-expanded', 'false');
  });

  it('points to the study room when there are no cards', async () => {
    render(<Harness cards={[]} />);
    await userEvent.click(screen.getByRole('button', { name: /Kanıt ekle/ }));
    expect(screen.getByRole('link', { name: 'Bu tezin kaynakları' })).toHaveAttribute('href', '/calisma/ara?oyun=t&tez=for');
  });

  it("keeps the opponent's last speech in full next to the writing area", () => {
    render(<Harness />);
    const reference = screen.getByRole('complementary', { name: 'Rakibin son konuşması' });
    expect(within(reference).getByText('Rakibin ilk paragrafı.')).toBeInTheDocument();
    expect(within(reference).getByText('Rakibin ikinci paragrafı.')).toBeInTheDocument();
    expect(within(reference).getByText('II. konuşma · Açılış')).toBeInTheDocument();
    expect(within(reference).getByText('Kaynak konuşma · ParlaMint-TR')).toBeInTheDocument();
  });

  it('stands alone, without a side column, before the opening speech', () => {
    render(<Harness opponentLast={null} />);
    expect(screen.queryByRole('complementary')).not.toBeInTheDocument();
    expect(screen.getByLabelText('Sizin konuşmanız').closest('.desk')).toHaveClass('desk--solo');
  });

  it('keeps a draft per key and forgets an empty one', () => {
    writeDraft('kursu.draft.test', 'yarım kalan');
    expect(readDraft('kursu.draft.test')).toBe('yarım kalan');
    writeDraft('kursu.draft.test', '');
    expect(window.localStorage.getItem('kursu.draft.test')).toBeNull();
  });

  it('closes the card menu with Escape', async () => {
    render(<Harness />);
    await userEvent.click(screen.getByRole('button', { name: /Kanıt ekle/ }));
    fireEvent.keyDown(document, { key: 'Escape' });
    expect(screen.getByRole('button', { name: /Kanıt ekle/ })).toHaveAttribute('aria-expanded', 'false');
  });
});
