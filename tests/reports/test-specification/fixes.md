# RUN-10: after the fixes, 2026-12-22 (a55a1a0 + fix/wbs-6.3-test-findings)

- BB-36: `python scripts/judge_eval.py --mock`: 80 evaluations; names the four missed thresholds (winner_agreement,
  close_debates_to_player, length_consistency, logic_only_player_wins); exit code 1.
- BB-37: production build with the mock API, opened without a login: /leaderboard shows the leaderboard at 1280 and 375
  pixels; the header has Çalışma Salonu, Sıralama, Giriş yap, Kayıt ol; the login page links to it. Also UT-334, UT-335.
- BB-41: `bb41.py`, database address that does not answer: 500 after 5.6 s, no email, /health still ok
  (`bb-41-after-the-fix.json`). Before the fix: no answer within 30 s.
- D-07 (frontend/nginx.conf) could not be run here: Docker was not running. To be confirmed on staging.

# RUN-15: usability fixes, 2026-12-23 (production build, mock API)

- D-09: the registration page shows "İngilizce harf, rakam, "_" ve "."; boşluk ve Türkçe harf (ç, ğ, ı, ö, ş, ü) olmaz" before any error.
- D-11: "Önerge: ..." stands above the text box, seen at 1280 and 375 pixels.
- D-12: the card reads "1. oturum sizi bekliyor: Okul yemeği".
- Client suite: 150 of 150; lint, type check and build pass.

# RUN-17: final version 8117211 (PR 76), 2026-12-23

- No file of backend, contract, backend tests or deployment differs from 30a07cf.
- Client suite 152 of 152, build passes.
- D-10: with random topics the agenda is folded; the start button is 1,217 pixels from the top of the page (was 2,661)
  at 1280 x 800, directly below the session count.
