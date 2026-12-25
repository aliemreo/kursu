# 0019: Password reset by email, and a rule for new passwords

- **Status:** accepted
- **Date:** 2026-12-15
- **Builds on:** ADR 0002 (JWT auth), ADR 0014 (email verification)

## Context

A player who forgot the password had no way back: the account and its leaderboard score were
lost, and the same email address could not register again. The Requirements Specification does
not ask for a reset (FR-01, FR-02), but email verification (ADR 0014) already sends email, so a
reset link costs little. Passwords also had only a length rule (8 characters), so `aaaaaaaa`
was accepted.

## Decision

- **Two endpoints, contract 0.9.0.** `POST /auth/forgot-password` takes an email and always
  answers 202, so it does not tell whether an account exists. `POST /auth/reset-password` takes
  the token from the link and a new password and answers 204, or 400 `INVALID_RESET_TOKEN`.
- **A new password needs at least 7 characters and a digit (0-9)**, at registration and at a
  reset (contract `NewPassword`, the team's choice). Login does not check the rule, so a
  password chosen before 0.9.0 keeps working. The length is one constant in the backend
  (`PASSWORD_MIN_LENGTH`) and one in the client.
- **The link is a signed token**, like the verification link: a JWT with the user id, the
  account's `token_version`, `aud: "reset-password"` and an expiry of
  `PASSWORD_RESET_EXPIRE_MINUTES` (30 min). The audience keeps it apart from access and
  verification tokens. The link opens the client at `FRONTEND_BASE_URL/reset-password?token=…`.
  No token table is needed.
- **A reset logs out everywhere and ends the link.** The new password is stored and
  `token_version` incremented in one conditional `UPDATE` that matches only while the token's
  version is still the account's. So the link works once, even when opened twice at the same
  time, every access token issued before stops working, and a logout after the request also ends
  the link. The player then logs in with the new password; the reset returns no access token.
- **At most one reset email a minute per account**, claimed with one conditional `UPDATE` on the
  new column `users.password_reset_sent_at` (migration 0010), as for the verification email. It
  is a separate column, so a reset does not hold up a verification email or the other way round.
- **A reset also verifies the email.** The link was sent to the address, so an account that was
  not verified yet can log in after the reset.
- The client has "Şifremi unuttum" on the login page, `/forgot-password` and `/reset-password`.
  Emails and logs follow ADR 0014: sent after the response, no address or link in failure logs.

## Alternatives

- **A reset code typed into the page** (not taken): one more step for the player, and a short
  code needs its own attempt limit.
- **Changing the password while logged in** (later): useful, but not needed to get an account
  back.
- **A longer rule** (letters and digits of both cases, symbols; not taken): harder to remember
  for a classroom game. Length protects more than character classes; the 7 characters are below
  the common minimum of 8, which can be raised in one place.

## Consequences

- Anyone can make the backend send a reset email to a registered address, at most one a minute.
  The email says it can be ignored, and the password does not change without the link.
- The total mail limit of ADR 0014 (about 500 a day on Gmail) is shared with reset emails.
- An expired or used link needs a new request; the page offers one.
