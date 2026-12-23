import { describe, expect, it } from 'vitest';
import { ERROR_MESSAGES, messageFor } from './errors';
import { DEBATE_PERFORMANCE, countryValue, finalScore } from './score';
import { roman } from './roman';
import { newUuid } from './uuid';
import { isValidNewPassword, isValidUsername, validateRegister } from './validation';

describe('roman', () => {
  it('writes ordinals as roman numerals', () => {
    expect([1, 4, 9, 14, 40, 99].map(roman)).toEqual(['I', 'IV', 'IX', 'XIV', 'XL', 'XCIX']);
  });
});

describe('validation', () => {
  it('follows the contract username rule', () => {
    expect(isValidUsername('beyza_k.1')).toBe(true);
    expect(isValidUsername('ab')).toBe(false);
    expect(isValidUsername('çağrı')).toBe(false);
    expect(isValidUsername('a'.repeat(31))).toBe(false);
  });

  it('asks a new password for seven characters and a digit', () => {
    // Made here instead of written out: secret scanners report password-like literals.
    const made = (letters: number, digits = 0, digit = '1') => 'a'.repeat(letters) + digit.repeat(digits);
    const arabicThree = String.fromCharCode(0x0663);

    expect(isValidNewPassword(made(6, 1))).toBe(true);
    expect(isValidNewPassword(made(0, 7))).toBe(true);
    expect(isValidNewPassword(made(4, 2))).toBe(false); // six characters
    expect(isValidNewPassword(made(8))).toBe(false); // no digit
    expect(isValidNewPassword(made(0, 7, arabicThree))).toBe(false); // only 0-9 count, as in the backend
  });

  it('reports every invalid register field', () => {
    const errors = validateRegister({ username: 'x', email: 'no', password: 'short', passwordRepeat: '' });
    expect(Object.keys(errors).sort()).toEqual(['email', 'password', 'passwordRepeat', 'username']);
  });
});

describe('messageFor', () => {
  it('prefers the contract error code', () => {
    expect(messageFor(409, 'NOT_YOUR_TURN', 'x')).toBe(ERROR_MESSAGES.NOT_YOUR_TURN);
  });

  it('maps known backend details without a code', () => {
    expect(messageFor(409, undefined, 'Username already taken')).toBe('Bu kullanıcı adı alınmış.');
  });

  it('names the invalid field of a FastAPI validation error', () => {
    const detail = [{ type: 'value_error', loc: ['body', 'email'], msg: 'reserved name' }];
    expect(messageFor(422, undefined, detail)).toMatch(/E-posta adresi geçersiz/);
  });

  it('falls back to the HTTP status', () => {
    expect(messageFor(0)).toMatch(/Sunucuya ulaşılamadı/);
  });
});

describe('newUuid', () => {
  it('returns a v4 uuid', () => {
    expect(newUuid()).toMatch(/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/);
  });
});

describe('finalScore', () => {
  const metric = (id: string, value: number) => ({ id, name: id, value, min: 0, max: 100 });

  it('weighs debate performance 30% and the country metrics 70%', () => {
    const country = [metric('budget', 50), metric('freedoms', 50)];
    expect(finalScore([...country, metric(DEBATE_PERFORMANCE, 50)])).toBe(50);
    expect(finalScore([...country, metric(DEBATE_PERFORMANCE, 20)])).toBe(41);
  });

  it('counts a point above 50 half and a point below 50 three times (ADR 0023)', () => {
    expect(countryValue(60)).toBe(55);
    expect(countryValue(40)).toBe(20);
    // 60 counts 55 and 40 counts 20: the mean is 37.5, not 50.
    const uneven = [metric('budget', 60), metric('freedoms', 40), metric(DEBATE_PERFORMANCE, 50)];
    expect(finalScore(uneven)).toBe(41.3);
  });

  it('stays between 0 and 100', () => {
    expect(finalScore([metric('budget', 0), metric(DEBATE_PERFORMANCE, 0)])).toBe(0);
    expect(finalScore([metric('budget', 100), metric(DEBATE_PERFORMANCE, 100)])).toBe(82.5);
  });
});
