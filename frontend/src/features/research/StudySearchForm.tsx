import { useEffect, useId, useRef, useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';
import { cx } from '../../lib/cx';
import { studyUrl, type StudyQuery } from '../../lib/research';
import { useAuth } from '../auth/AuthContext';

interface StudySearchFormProps {
  /** Aramanın diğer filtreleri (konu, tarih, oyun bağlantısı) korunur; yalnızca metin değişir. */
  base?: Omit<StudyQuery, 'q'>;
  initial?: string;
  examples?: string[];
  variant?: 'hero' | 'bar';
  autoFocus?: boolean;
}

/**
 * Arama kutusu. Giriş yapmamış ziyaretçi de yazabilir; gönderince giriş sayfasına gider ve
 * girişten sonra aynı aramaya döner. "/" tuşu kutuya odaklanır.
 */
export function StudySearchForm({
  base = {},
  initial = '',
  examples = [],
  variant = 'bar',
  autoFocus = false,
}: StudySearchFormProps) {
  const { user } = useAuth();
  const navigate = useNavigate();
  const inputRef = useRef<HTMLInputElement>(null);
  const [text, setText] = useState(initial);
  const [error, setError] = useState<string | null>(null);
  const hintId = useId();

  useEffect(() => setText(initial), [initial]);

  useEffect(() => {
    function onKey(event: KeyboardEvent) {
      const target = event.target as HTMLElement | null;
      const typing = target && (target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(target.tagName));
      if (event.key === '/' && !typing && !event.ctrlKey && !event.metaKey) {
        event.preventDefault();
        inputRef.current?.focus();
      }
    }
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  function go(q: string) {
    const trimmed = q.trim();
    if (trimmed.length < 3) {
      setError('En az 3 karakter yazın.');
      inputRef.current?.focus();
      return;
    }
    setError(null);
    const url = studyUrl({ ...base, q: trimmed });
    if (user) navigate(url);
    else navigate('/login', { state: { from: url } });
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    go(text);
  }

  return (
    <div className={cx('study-search', `study-search--${variant}`)}>
      <form role="search" onSubmit={handleSubmit} className="study-search__form">
        <label htmlFor={hintId + '-q'} className="visually-hidden">
          Meclis tutanaklarına soru sorun
        </label>
        <input
          ref={inputRef}
          id={hintId + '-q'}
          className="study-search__input"
          type="search"
          value={text}
          maxLength={300}
          autoFocus={autoFocus}
          autoComplete="off"
          placeholder="Bir soru sorun, ör. Asgari ücretin artırılmasını kimler destekledi?"
          aria-describedby={error ? hintId : undefined}
          aria-invalid={Boolean(error)}
          onChange={(event) => setText(event.target.value)}
        />
        <button
          type="submit"
          className={cx('stage-cta', variant === 'bar' && 'stage-cta--sm')}
          data-track="study-search"
        >
          {user ? 'Sor' : 'Giriş yap ve sor'}
        </button>
      </form>
      {error && (
        <p id={hintId} className="study-search__error" role="alert">
          {error}
        </p>
      )}
      {examples.length > 0 && (
        <div className="study-search__examples">
          <span>Örnek:</span>
          <ul>
            {examples.map((example) => (
              <li key={example}>
                <button type="button" className="study-chip" onClick={() => go(example)}>
                  {example}
                </button>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
