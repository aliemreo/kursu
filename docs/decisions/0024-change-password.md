# 0024: Change password from the profile

- **Status:** proposed
- **Date:** 2026-12-18
- **Builds on:** ADR 0002 (JWT auth), ADR 0019 (password reset and the rule for new passwords)

## Context

A logged-in player could change the password only through the reset email (ADR 0019): log
out, ask for a link, open the mail. The client had no profile page either; the account menu
showed only the username. Account management is not in the Requirements Specification, but it
is expected from a site with accounts.

## Decision

- **One endpoint, contract 0.10.0.** `POST /auth/change-password` takes `current_password` and
  `new_password` and needs a login. The new password follows `NewPassword` (7 characters and a
  digit). The current one is any password, as at login, so a password chosen before 0.9.0 can
  be changed.
- **A wrong current password is 400 `WRONG_PASSWORD`, not 401.** The client takes every 401
  for an expired session and logs out; a typo must not do that.
- **The other devices are logged out, this one stays.** The new password is stored and
  `token_version` incremented in one conditional `UPDATE`, which matches only while the
  request's token is still current. Every earlier token answers 401 afterwards. The answer is
  an `AuthResult` with a token of the new version, which the client stores in place of the old
  one. If a logout or another change wins the race, the `UPDATE` matches nothing and the request
  answers 401, as one with a logged-out token does.
- **A profile page at `/profile`**, linked from the account menu: username, email, the date of
  registration, and the form (current password, new password twice). The client also refuses a
  new password equal to the current one; the backend does not check it.

## Alternatives

- **Answer 204 and log out everywhere, as the reset does.** Simpler, but the player would have
  to log in again right after choosing the password, on the device in use.
- **Keep the other devices logged in.** Nothing to rotate, but a player who changes the
  password because someone else knows it would leave that person logged in.
- **Confirm the change by email.** Safer against a stolen session, but the current password
  already proves it is the owner, and the mail quota is shared with verification and reset
  (ADR 0014, 0019).

## Consequences

- A stolen access token alone cannot change the password: the current password is needed.
- The current password can be guessed through this endpoint as through login; neither has a
  rate limit yet.
- No email tells the owner that the password changed. It can be added with the reset mail's
  template later.
- No new column or migration.
