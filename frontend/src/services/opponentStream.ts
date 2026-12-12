import { ApiError, messageFor } from '../lib/errors';
import type { ApiErrorBody, OpponentTurnResult } from '../types/api';

export interface ServerSentEvent {
  event: string;
  data: string;
}

/** Bir server-sent events gövdesini olaylara ayırır; parçalar olay ortasında bölünebilir. */
export async function* readEvents(body: ReadableStream<Uint8Array>): AsyncGenerator<ServerSentEvent> {
  const reader = body.getReader();
  const decoder = new TextDecoder();
  let buffer = '';
  for (;;) {
    const { value, done } = await reader.read();
    // Bütün tampon üzerinde: \r ve \n farklı parçalarda gelebilir.
    buffer = (buffer + decoder.decode(value, { stream: !done })).replace(/\r\n/g, '\n');
    let end = buffer.indexOf('\n\n');
    while (end !== -1) {
      const block = buffer.slice(0, end);
      buffer = buffer.slice(end + 2);
      let event = 'message';
      const data: string[] = [];
      for (const line of block.split('\n')) {
        if (line.startsWith('event:')) event = line.slice(6).trim();
        else if (line.startsWith('data:')) data.push(line.slice(5).trimStart());
      }
      if (data.length > 0) yield { event, data: data.join('\n') };
      end = buffer.indexOf('\n\n');
    }
    if (done) return;
  }
}

/**
 * Rakip turu akışını (contracts/openapi.yaml, opponent-turn/stream) okur: `delta` metne eklenir,
 * `reset` metni sıfırlar, `done` kaydedilen turu döndürür, `error` ApiError olarak fırlatılır.
 */
export async function readOpponentStream(
  body: ReadableStream<Uint8Array>,
  onText: (text: string) => void,
): Promise<OpponentTurnResult> {
  let text = '';
  for await (const { event, data } of readEvents(body)) {
    if (event === 'delta') {
      text += (JSON.parse(data) as { text: string }).text;
      onText(text);
    } else if (event === 'reset') {
      text = '';
      onText(text);
    } else if (event === 'done') {
      return JSON.parse(data) as OpponentTurnResult;
    } else if (event === 'error') {
      const error = JSON.parse(data) as ApiErrorBody;
      const code = error.code ?? 'OPPONENT_UNAVAILABLE';
      throw new ApiError(503, code, messageFor(503, code, error.detail));
    }
  }
  // Akış sonuç olmadan kapandı (bağlantı koptu): rakip turu ayrıca istenebilir.
  throw new ApiError(0, 'NETWORK_ERROR', messageFor(0));
}
