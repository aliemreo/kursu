# 0022: A 3D hall for the debate stage

- **Status:** proposed
- **Date:** 2026-12-14

## Context

The debate screen (`/games/:id`) puts the session inside a parliament hall: a camera follows the
speaker, one focus slot holds the side choice, a speech, the composer, the judge or the verdict.
The hall was a flat SVG drawing that the camera scaled and panned. It had little depth, and it
was hard to read:
- speeches were italic subtitles cut at four lines, with the full text only in the transcript
  drawer;
- the nine country metrics of catalog 2.0 (ADR 0015) plus debate performance were ten lines of
  text in one corner, and nine labels on the seat arc;
- the bottom bar held six turn chips and five camera buttons, but did not show where the session
  was.

## Decision

- **three.js through React Three Fiber.** The hall is a real 3D scene:
  - curved, stepped rows of leather chairs behind curved wooden desks with gold edges; each
    chair's backrest cushion glows, and the lit share of cushions in each sector follows that
    sector's metric (two `InstancedMesh`es);
  - velvet curtains between the columns, warm wall lamps on the columns and a carpeted aisle to
    the judge's seat;
  - two podiums and the judge's bench. Both debaters are members of parliament: faceless,
    low-poly busts (the player in a wine jacket, the AI opponent in walnut) that resemble no real
    person. They breathe, lean towards the podium when they have the floor and turn their head
    towards the other side while listening. The judge presides from a raised dais above both
    speakers: a gold-trimmed bench with a gavel and a tall, arched chair that stays empty (the judge
    is an AI) but glows, brightest during the evaluation;
  - a spotlight with a visible beam on whoever has the floor;
  - a camera that glides between the same four shots as before (wide, player, opponent, judge),
    with slight drift and pointer parallax.

  The geometry is built in code. No model files or 3D font files are loaded, and the name plates
  are drawn on a canvas. Dependencies: `three` and `@react-three/fiber` 8 (React 18); no helper
  library. Colours come from the CSS design tokens.
- **Loaded only on this screen.** The scene is a lazy chunk (about 230 KB gzip). The main bundle
  does not grow.
- **The flat stage stays as the fallback.** It is used:
  - while the chunk loads;
  - when the browser has no WebGL;
  - when the scene fails (an error boundary);
  - in tests;
  - when the player switches "3B salon" off in the camera menu (remembered in this browser).
- **The 3D is decoration only.** The canvas is `aria-hidden`. The speech, metrics, progress,
  side choice and all controls are HTML layers above it, so keyboard and screen-reader use do
  not depend on it.
- **Readable layers.**
  - The speech panel shows the full text, scrolling inside the panel, with speaker, side, thesis
    and turn. The camera stays on a new opponent speech longer for longer texts (7–30 s), and
    "Söz sizde" skips ahead.
  - A metrics panel shows every metric as a bar, with the changes after a verdict.
  - A progress thread replaces the chips: side → speeches → judge → verdict. It replays finished
    speeches and marks the player's turn.
  - The camera buttons are folded into one menu.
  - The composer shows the player's thesis and the opponent's last speech.
- **A short intro opens each session** (about 13 s), like a scene before a story game's level:
  - black letterbox bars come in and the panels step aside;
  - the camera descends from under the dome over the rows while the seats light up;
  - the captions come in turn: the session number, the agenda (title and motion), then each
    thesis over its own wing of the hall;
  - it stops on a briefing card: both theses, a "Meclis kaydında kaynaklar" link for each into
    the study room, and "Kürsüye çık". The links left the side-choice step. A player who goes to
    the study room comes back to the briefing card, not to the start of the intro;
  - after "Kürsüye çık" the bars withdraw and the side choice appears.

  Skipping (click, Enter, Esc or Space) jumps to the briefing card. It plays once per session
  in this browser, and can be replayed from the camera menu. It is front-end only: no route, no
  API call, no contract change.
  The flat stage shows the same captions over a panned drawing; with reduced motion the camera
  cuts instead of flying.
- **"Söz sizde" as stage light, not blur.** While someone has the floor (the player writing, or
  the opponent's speech being read or replayed), the hall lights dim and that speaker stays in a
  stronger spotlight with a pool of light on the floor; lit seats keep glowing in the dark. Nothing
  is blurred. The camera keeps following the pointer, but its slow automatic drift stops so the
  background does not wander behind the text. While writing, the focus slot is a two-column
  writing desk: the opponent's last speech in full next to the composer (the opening speech has
  no side column).
- **Cost on the device.** At most 60 frames a second: the scene does not follow the display's
  refresh rate (a 240 Hz laptop drew 240), one gate (`createFrameGate` in `stage/stageModel.ts`)
  drives it through `advance`. The canvas draws at most about 1920 × 1080 pixels: the pixel
  ratio is the device's, capped at 1.5, and lowered to fit that budget (never below 0.75).
  MSAA stays on. `low-power` GPU preference, rendering stops while the transcript drawer is
  open. With reduced motion the camera cuts instead of moving, nothing drifts or pulses, and
  frames are drawn only on change. Amended 2026-12-24: the pixel ratio was capped at 1.5 only,
  and the scene drew a frame on every display refresh.

## Consequences

- One more runtime dependency family in the frontend (three.js and the fiber renderer); upgrades
  to React 19 need fiber 9.
- Two stage renderings to keep in step: shot logic, seat layout and turn order live in one model
  (`stage/stageModel.ts`) that both use.
- Low-end laptops pay for WebGL on this screen; the menu switch and the fallback cover that.
