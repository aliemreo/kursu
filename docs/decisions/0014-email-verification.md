# 0014: Email verification before the first login

- **Status:** proposed
- **Date:** 2026-12-13

## Context

ADR 0002 lets an account log in right after registration, and the Requirements Specification
(UC-01 step 5) says the same. Nothing checks that the email belongs to the player, so anyone can
register with someone else's address. The team decided that a new account must confirm its email
before it can log in (WBS-2.2). This extends ADR 0002 and departs from UC-01 step 5 on purpose;
login stays with email and password. The project has no mail service yet, and CI must not send
email.

## Decision

- **No login before verification.** `POST /auth/register` creates the account, sends an email with
  a verification link and returns the user with no access token (contract 0.7.0, breaking).
  `POST /auth/login` answers 403 `EMAIL_NOT_VERIFIED` until the link is opened.
- **403 only after the right password.** A wrong password gives the usual 401, so the answer tells
  someone without the password nothing about the account.
- **The link is a signed token.** It is a JWT like the access token (`JWT_SECRET`, HS256) with the
  user id, `aud: "verify-email"` and an expiry of `EMAIL_VERIFICATION_EXPIRE_HOURS` (24 h). The
  audience keeps the two kinds apart: a verification token is not accepted as an access token, nor
  the other way round. No token table is needed. The link opens the client at
  `FRONTEND_BASE_URL/verify-email?token=…`, which sends the token to `POST /auth/verify-email`.
  Verifying again succeeds, so a second click or a page reload does no harm.
- **Resending.** `POST /auth/resend-verification` always answers 202; the endpoint itself does not
  tell whether an account exists or is verified (registration's 409 already tells that an email
  is registered). It sends a new link only to an unverified account, and at most one a minute
  (`users.verification_sent_at`), which protects mailboxes and the mail server's daily limit. One
  conditional `UPDATE … RETURNING` claims the sending, so concurrent requests send one email: on
  PostgreSQL a second update waits for the first and then no longer matches. SQLite in CI cannot
  show this; it was checked on Neon, where 20 concurrent requests sent one email.
- **Mail backends.** `MAIL_BACKEND=console` (default) sends nothing and writes the email with its
  link to the log, for development only: outside `APP_ENV=development` the app refuses to start
  with it. `MAIL_BACKEND=smtp` sends through any SMTP server (`SMTP_*`, `MAIL_FROM`), for example
  Gmail with an app password or Brevo, with Python's `smtplib`, so no new dependency is needed.
  The server's certificate and host name are checked (`ssl.create_default_context()`; smtplib
  checks nothing by default), and a login without encryption (`SMTP_SECURITY=none` with a user)
  is refused. A provider API such as Resend was not used: it needs its own library and usually a
  verified domain.
- **Sent after the response.** The email is sent as a background task, so a slow or failing mail
  server never holds up or fails a registration. A failure is logged with the kind of error and
  the SMTP code only, because an error's text can name the recipient; the player can ask for
  another email. A rejected registration sends nothing, also when it loses a race at the commit.
- **Existing accounts.** Migration 0008 marks every account created before it as verified since its
  creation, so current players and test accounts keep working.
- **Tests send nothing.** An autouse fixture replaces the sender with an outbox, whatever
  `MAIL_BACKEND` says, and the `register` fixture opens the link from it before logging in.

## Consequences

- The frontend shows a "check your email" screen after registration, a `/verify-email` page and a
  resend button on the login page. The mock API keeps the links and shows them on screen, since it
  sends no email.
- Staging (WBS-6.2) needs `MAIL_BACKEND=smtp`, the SMTP secrets and `FRONTEND_BASE_URL`; with the
  console backend nobody there can verify an account. Emails from a free account may land in spam,
  so the demo must be tried in advance.
- Unverified accounts keep their username and email. Someone can therefore register another
  person's address, who then gets a 409 when registering it; if that person opens the link, the
  account (with the other's password) becomes verified. The email asks to ignore it if the
  account is not theirs. Letting a new registration replace an unverified account, and binding
  each link to its sending, would close this; it is not part of this change.
- There is no global limit on emails: many registrations with different addresses (for example
  `name+1@gmail.com`, `name+2@gmail.com`) can use up a free account's daily quota (Gmail: about
  500 a day). Acceptable for the demo; a daily cap would be the next step.
- The Software Test Report must note the departure from UC-01 step 5.
- `get_current_user` does not check verification: only verified accounts receive access tokens.
