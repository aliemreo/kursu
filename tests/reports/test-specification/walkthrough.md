# RUN-14: AT-17, walkthrough of the AT-15 tasks, 2026-12-23

Done by the AI assistant (Claude Code), NOT by a user. Local build of a55a1a0 + fix/wbs-6.3-test-findings, mock opponent
and judge, new account, empty browser storage, 1280 x 800.

| Task | Possible | What helped | Obstacle |
|---|---|---|---|
| 1 Register, verify, log in | yes | Every error under its own field; "check your email" page with resend | D-09: "Elif Şahin" is refused; the hint only says "harf" |
| 2 Start a one-session game | yes | Dashboard tour and "Nasıl oynanır?" in 5 steps | D-10: button 2,161 px below the top of the window after choosing "1" (window 800 px) |
| 3 Choose a side, who speaks first | yes | Cards say "İlk sözü siz alırsınız" / "Rakip açılışı yapar, siz kapanışı"; motion shown | - |
| 4 Finish the debate, open the verdict | yes | Turn strip, "Sıra sizde", "Kararı açıkla" | D-11: motion not on the screen while writing |
| 5 Why won or lost, largest change | yes | Winner, reasons and changes side by side; -6 easy to find | Reasons were mock text here; readable with the real judge in RUN-07 |
| 6 Final score and rank | yes | 47.6 large on the result page; own row marked "(siz)" | - |
| 7 Leave during the opponent's reply, continue | yes | "Yarım kalan oyun" card; speech kept, reply completed | D-12: card shows "Oyun 2", not the topic |

The text fields were filled by script, so typing and timing were not observed. The second game was created through the API.
