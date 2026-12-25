# 0024: Account and game management

- **Status:** accepted
- **Date:** 2026-12-18
- **Builds on:** ADR 0002 (JWT auth), ADR 0019 (password reset and the rule for new passwords)

## Context

A logged-in player could change the password only through the reset email (ADR 0019): log
out, ask for a link, open the mail. The username, which the leaderboard shows, could not be
changed at all, and an account could not be deleted. The client had no profile page either;
the account menu showed only the username. Account management is not in the Requirements
Specification, but it is expected from a site with accounts.

Games were in the same state. The panel called them "Oyun 1" to "Oyun 25" by their place in
the list, which says nothing about what was debated, and an unfinished game stayed in the list
for good: `create_game` keeps the earlier one (spec v2.0 UC-03 A1 is not applied, on purpose).

## Decision

- **A profile page at `/profile`**, linked from the account menu: the email, the date of
  registration, and three forms: username, password, and deleting the account.
- **Change the password, `POST /auth/change-password`.** It takes `current_password` and
  `new_password`. The new password follows `NewPassword` (7 characters and a digit). The
  current one is any password, as at login, so a password chosen before 0.9.0 can be changed.
  The client also refuses a new password equal to the current one; the backend does not check
  it.
- **The other devices are logged out, this one stays.** The new password is stored and
  `token_version` incremented in one conditional `UPDATE`, which matches only while the
  request's token is still current. Every earlier token answers 401 afterwards. The answer is
  an `AuthResult` with a token of the new version, which the client stores in place of the old
  one. If a logout or another change wins the race, the `UPDATE` matches nothing and the request
  answers 401, as one with a logged-out token does.
- **Change the username, `PATCH /auth/me`.** It takes `username`, with the rule and the
  lowercasing of registration. A name another account has answers 409 `USERNAME_TAKEN`; the
  unique index decides between two requests at the same time. It needs no password: the name
  is public and changing it back is free. The leaderboard reads the name from the account, so
  it shows the new one at once; game records hold no name.
- **Delete the account, `POST /auth/delete-account`.** It takes `password` and answers 204. The
  account, its games and their sessions, turns and verdicts are deleted in one transaction, so
  its place on the leaderboard goes too. `games.owner_id` has no `ON DELETE`, so the games are
  deleted through the ORM, which cascades to their rows, before the user. They are locked first,
  as the game routes lock them: a request that is changing a game finishes before, and one that
  comes after finds no game (404). The tokens stop working because their user no longer
  exists. The email and the username can register again. A POST and not a DELETE, because the
  request has a body.
- **A wrong password is 400 `WRONG_PASSWORD`, not 401**, for the change and the deletion. The
  client takes every 401 for an expired session and logs out; a typo must not do that.
- **The client asks twice before deleting:** a button opens the form, which needs the password
  and a ticked box saying the deletion cannot be undone. Afterwards it opens the login page
  with a note that the account is deleted.

- **Name a game, `PATCH /games/{game_id}`.** It takes `name`, at most 60 characters once the
  whitespace around it is removed; empty or null removes it. Any game of the player, finished
  or not. The name is a new nullable column `games.name` (migration 0013); an unnamed game is
  shown as before, "Oyun N" by its place among the player's games. Only the player sees it:
  the leaderboard shows no game names.
- **Delete an unfinished game, `DELETE /games/{game_id}`.** It answers 204 and deletes the
  game with its sessions, turns and verdicts, under the same game lock as the other game
  routes: a running request, such as an opponent turn, finds no game afterwards (404). A
  finished game answers 409 `GAME_FINISHED` and stays, because its score is on the
  leaderboard and deleting it could lower the player's best score or hide a bad one. Another
  player's game answers 404, as everywhere (NFR-01).
- **The panel lists every unfinished game**, also the one on the resume card, so each can be
  renamed or deleted. The card asks once more before deleting.

## Alternatives

- **Answer 204 and log out everywhere after a password change, as the reset does.** Simpler,
  but the player would have to log in again right after choosing the password.
- **Keep the other devices logged in after a password change.** Nothing to rotate, but a player
  who changes the password because someone else knows it would leave that person logged in.
- **Keep the games of a deleted account, anonymised.** They would keep the topic statistics of
  `pick_topics` for no one: those count only the player's own games. Deleting everything is
  also what a player asking for deletion expects (KVKK).
- **`ON DELETE CASCADE` on `games.owner_id`.** It would need a migration that changes a foreign
  key on Neon before the code freeze, for nothing the ORM does not already do.
- **Let a finished game be deleted too.** A player could then remove every bad game; the
  leaderboard keeps the best score only, but the panel's statistics would lie. A whole account
  can still be deleted.
- **Store the default name ("Oyun 3") in the column.** It would keep numbers fixed after a
  deletion, but needs a migration that numbers every existing game, and a counter per player.
- **Confirm a change or a deletion by email.** Safer against a stolen session, but the password
  already proves it is the owner, and the mail quota is shared with verification and reset
  (ADR 0014, 0019).

## Consequences

- A stolen access token alone cannot change the password or delete the account: the password is
  needed. It can change the username.
- The password can be guessed through these endpoints as through login; none has a rate limit
  yet.
- No email tells the owner that the password changed or the account was deleted. It can be
  added with the reset mail's template later.
- A deleted account cannot be restored; there is no soft delete.
- Migration 0013 adds `games.name`; CD applies it to the staging database when the change
  reaches `main`. Nothing else changes in the schema.
- Deleting an unfinished game renumbers the unnamed games after it in the panel: "Oyun 5"
  becomes "Oyun 4". A name stays.
