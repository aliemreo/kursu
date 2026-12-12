import { describe, expect, it } from 'vitest';
import { ApiError } from '../lib/errors';
import { readEvents, readOpponentStream } from './opponentStream';

/** A response body that arrives in the given chunks, as a network would split it. */
function body(...chunks: string[]): ReadableStream<Uint8Array> {
  const encoder = new TextEncoder();
  return new ReadableStream({
    start(controller) {
      for (const chunk of chunks) controller.enqueue(encoder.encode(chunk));
      controller.close();
    },
  });
}

const event = (name: string, data: unknown) => `event: ${name}\ndata: ${JSON.stringify(data)}\n\n`;

const DONE = {
  opponent_turn: { id: 't2', speaker: 'opponent', text: 'Son metin.', created_at: '', citations: [] },
  session: { session_no: 1 },
};

describe('opponent stream (ADR 0009)', () => {
  it('reads events split anywhere, also inside a multi-byte character', async () => {
    const raw = event('delta', { text: 'Şu' }) + 'event: done\r\ndata: {}\r\n\r\n';
    const bytes = new TextEncoder().encode(raw);
    const stream = new ReadableStream<Uint8Array>({
      start(controller) {
        for (const byte of bytes) controller.enqueue(new Uint8Array([byte]));
        controller.close();
      },
    });

    const events = [];
    for await (const item of readEvents(stream)) events.push(item);

    expect(events).toEqual([
      { event: 'delta', data: '{"text":"Şu"}' },
      { event: 'done', data: '{}' },
    ]);
  });

  it('builds the text from deltas, clears it on reset and returns the stored turn', async () => {
    const seen: string[] = [];
    const stream = body(
      event('delta', { text: 'Yarıda ' }),
      event('reset', {}),
      event('delta', { text: 'Son ' }) + event('delta', { text: 'metin. Ve' }),
      event('done', DONE),
    );

    const result = await readOpponentStream(stream, (text) => seen.push(text));

    expect(seen).toEqual(['Yarıda ', '', 'Son ', 'Son metin. Ve']);
    expect(result.opponent_turn.text).toBe('Son metin.');
  });

  it('turns an error event into the contract error', async () => {
    const stream = body(event('error', { detail: 'down', code: 'OPPONENT_UNAVAILABLE' }));

    const error = await readOpponentStream(stream, () => {}).catch((err: unknown) => err);

    expect(error).toBeInstanceOf(ApiError);
    expect((error as ApiError).code).toBe('OPPONENT_UNAVAILABLE');
  });

  it('treats a stream that ends without a result as a lost connection', async () => {
    const error = await readOpponentStream(body(event('delta', { text: 'Yarım' })), () => {}).catch(
      (err: unknown) => err,
    );

    expect((error as ApiError).code).toBe('NETWORK_ERROR');
  });
});
