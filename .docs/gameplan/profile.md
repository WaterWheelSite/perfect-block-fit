# Game Profile

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-28

## Identity
- Working title: **Perfect Block Fit — The Shape of Home**
- One-line concept: A 2.5D story-driven shape-reconstruction puzzle adventure in which Patch, a small shape-shifting creature, collects missing geometric pieces, rotates, resizes and combines them, shifts his own form to pass shape gates, and restores living places in a broken world where every missing piece carries a memory.
- Source material / reference: User brief "Perfect Block Fit — The Shape of Home" (FACT-USER, 2026-12-28). No other source material supplied.
- Repository: `https://github.com/WaterWheelSite/perfect-block-fit` (public, created 2026-12-28; DEC-003; made public at user request on 2026-12-28). Output root: `C:\Work\Game-dev\perfect-block-fit\.docs\gameplan\`.
- Profile version: 1.0
- Status: design complete at Gate 3/5 (2026-12-28); user confirmation of assumed defaults pending (OQ-001..OQ-012); prototype build pending (OQ-016).

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)
- Primary player types: **explorer** (what happened to this place, what memory does this piece hold, why was the Great Frame broken?) and **mastery seeker** (the "aha" of reading a shape socket, transforming a piece and completing a living structure).
- Secondary player types: **relaxer** (untimed, no-fail, gentle storybook world) and **narrative-immersed player** (relatedness with Patch, Quill, the settlement creatures and the Curator).
- Top three needs served:
  1. **Curiosity** — each site reveals one piece of the world's history and one personal memory; the Great Frame mystery pulls the player through four chapters (ASM; Heuristic).
  2. **Competence** — deterministic, fair shape puzzles where the piece transforms the player chooses are the solution, never reflex or luck (Research: self-determination; Heuristic: flow/sawtooth difficulty).
  3. **Relatedness / belonging** — restoring homes and helping creatures recover their missing parts; the theme of belonging without sameness is enacted by the mechanics, not only stated in dialogue (Limited/Heuristic: narrative transportation).
- Needs intentionally not targeted: social comparison, leaderboards, competitive urgency, FOMO/streaks, gambling-style variable rewards, spending-driven status, punishment for absence.
- Why this player chooses this game: every missing piece is both a puzzle tool and a small story; the shape-shifting hero lets the player *become* the missing shape; and completing a structure visibly brings a place back to life, with no timer or fail pressure.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because each site gave them a fair, satisfying 'aha', the restored place and memory felt earned, and they could stop at a clean point without being hurried or sold anything."* (`ethics-audit.md` ETH-032)

### Core experience
- Player fantasy: You are Patch — a small creature with no fixed shape — who can become the piece a broken place needs, and who discovers that belonging does not require staying in one shape.
- Player promise: *"Every missing piece has a story, and every place can make room for it."* Collect and transform geometric pieces, shift Patch's body to fit impossible gaps, and reconstruct living structures where the right piece sometimes changes the whole design.
- Core action: Explore a side-view site, collect loose pieces, shape-shift Patch through form gates, then drag pieces onto a Fit Board, rotating, resizing, combining or splitting them until every socket is filled with a piece that belongs.
- Core rule: A piece fits a socket only when **family** (Square, Triangle, Round, Irregular or Open), **size** (I or II), **required orientation** (for Triangle and Irregular) and **belonging mark** agree. Two matching Triangles can combine into one Square, and an eligible Square can split into two Triangles. Placing a Story Piece in a Shift Socket reconfigures the board into its New Shape plan rather than the old blueprint.
- Core loop: **Read** the broken place → **Collect** loose pieces → **Shift** Patch's form through gates → **Transform** pieces (rotate, resize, combine/split) → **Place** them in matching sockets → **Fit** completes, the structure restores, a memory plays and the next place opens.
- Win condition: Site — every active required socket is filled by a valid piece; a Shift site completes in its New Shape configuration. Chapter — all 6 sites complete and the chapter-closing beat plays. Game — LVL-04-06 completes with Patch in the Heart Socket and the epilogue plays.
- Fail condition: **None by design (ASM-007).** Sites are untimed; invalid placements are refused gently, never penalised. Undo, Reset, Restart and hints are always free.
- Session length (target): 10–20 minutes = 2–4 sites plus one story beat (ASM-006).
- Intended emotional / cognitive experience: calm curiosity → focused "aha" → warmth when pieces click and a memory surfaces → delight when a restored place comes alive → reflective hope at chapter ends; across the game, growing tenderness toward imperfect shapes and the revelation that Patch belongs without a fixed form.
- Natural stopping point: the end of every site (restoration animation, memory saved to the Belonging Album, next-site preview) and the end of every chapter (closing beat).

## Classification (keep axes separate)

| Axis | Value | Source |
|---|---|---|
| Experience / genre (primary) | puzzle | FACT-USER ("2.5D Story-Driven Puzzle Adventure") |
| Secondary genre influences | adventure, narrative | FACT-USER ("Story-Driven", "Adventure") |
| Session model | level session, grouped into chapter sittings | ASM-006 |
| Content structure | 4 chapters × 6 handcrafted restoration sites (24 levels) | FACT-USER (4 chapters); ASM-005 |
| Dimension | 2.5D | FACT-USER |
| Camera | side-scrolling side view; perspective/parallax staging with short cinematic pushes into Fit Boards and chapter reveals | FACT-USER |
| Art style | tactile, warm, geometric, playful, storybook; 3D-looking cute characters and toy-like blocks in layered 2.5D environments | FACT-USER ("3D-looking cute... colourful geometric environments, floating architecture, layered backgrounds") |
| Asset representation | hybrid: 3D-rendered stylised characters, pieces and props as sprites on layered 2D stage planes; no runtime 3D meshes | ASM-015 |
| Interaction model | move, tap/collect, drag/drop, rotate, resize, combine/split, shape-shift, dialogue/story | FACT-USER (collect, rotate, resize, combine, transform); ASM-010 |
| Narrative model | character-led linear storybook with environmental/memory storytelling; no branching endings | FACT-USER (Story Progression); ASM-011 |
| Complexity | layered (collect → rotate → resize → combine/split → shape-shift → belonging marks → design shift) | FACT-USER |
| Platform | mobile first (Android 8.0+/API 26+, iOS 15+, landscape, touch); secondary desktop (Windows 10+, macOS 12+, mouse + keyboard) | ASM-002 (OQ-002) |
| Input | touch; mouse + keyboard; no gamepad at launch | ASM-002 |
| Business model | premium one-off purchase; no ads, no IAP, no live ops | ASM-003 (OQ-003) |
| Production scale | small (small team, 24 sites, 4 chapters) | ASM-005, ASM-014 |
| Preset (Prototype / Standard / Full) | **Standard** | ASM-001; routing default rule |

## Audience and constraints
- Intended audience / age band: **8+ family-friendly** puzzle-adventure players and their families; reading age 9+; content family-safe (ASM-004; OQ-004).
- Age / safety considerations: themes of belonging, exclusion and gentle repair handled warmly; no violence, gore, horror, jump scares, chat or user-generated content. The Curator is a kind, misguided caretaker, never a threatening villain. Child-directed protections apply: no behavioural ads, no in-app purchases or purchase prompts, no external links without a parent gate, minimal consent-gated analytics default off (REQ-020, REQ-022).
- Accessibility needs: colour is never the only signal (shape + pattern badges + labels for every piece family and socket); colour-blind palette; ≥ 4.5:1 normal-text and ≥ 3:1 large/UI contrast; reduced-motion mode; full sound-off play with captions/text; 150% text scaling; ≥ 48 dp touch targets; keyboard-only play on desktop; screen-reader labels; optional high-contrast mode; photosensitivity-safe flashes (≤ 3/s, no full-screen white flash). Exact rules are owned by `accessibility-localization.md`.
- Team / skills: small team — 1 game designer, 1 Unity programmer, 1–2 artists (2.5D/3D-rendered sprites), contract composer/SFX (ASM-014; OQ-006).
- Time / budget constraints: 12–16 weeks to content-complete for Standard scope (ASM-014; OQ-006).
- Technical constraints: Unity 6 LTS + URP 2D renderer; deterministic socket/transform rules (no physics-dependent outcomes); data-driven sites validated by replay; mobile memory/GPU budgets; save/resume; English-only launch with externalised strings (ASM-008, ASM-013).
- Reuse opportunities: FACT-PROJECT — the `WaterWheelSite` organization hosts `game-dev-unity-skills` (shared Unity game-development knowledge and skills) and `unity-publishing-pipeline` (build-once, publish-everywhere Unity pipeline). No pre-existing Perfect Block Fit runtime code, site data or art library exists in the organization. Both org repos are Gate 2 reuse candidates for tooling/reference only.

## Experience Hypothesis
"For curious, story-loving puzzle players aged 8+ and their families, Perfect Block Fit — The Shape of Home delivers the feeling of helping a broken world belong again by becoming the shape a place needs, through collecting, rotating, resizing, combining and placing geometric pieces and shifting Patch's body to fit shape gates, and succeeds if, in a prototype playtest with 5 target players, at least 4 of 5 understand the goal of each of the first two sites unaided, at least 4 of 5 can explain unprompted that the Story Piece changed the plan or belonged in a specific socket, at least 4 of 5 want to play the next site, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, with zero crashes or P0 blockers."

## Risks and unknowns
- The one thing that must be fun: **the "aha" of making a piece belong** — seeing a loose piece's shape, size, orientation and memory mark line up with a socket, and (on Shift sites) discovering that placing it in the open heart changes the whole plan. If this is only a drag-and-match checklist, the core differentiator is lost.
- Largest design risk: the socket-matching system becomes either too trivial (a colour/shape sorting exercise) or too opaque (belonging marks, shifting plans and combine/split rules produce trial-and-error). The sawtooth difficulty and hint system must keep the "aha" reachable without nagging. (RSK-001, RSK-003)
- Largest technical risk: a deterministic, soft-lock-free board state machine that handles combine/split, resize, rotation, Story Piece placement, Design Shift reconfiguration and Undo across a full site, plus automated replay for all 24 sites and truthful hints. (RSK-005, RSK-006)
- Assumptions (`ASM`): ASM-001..ASM-022 (see `registers/assumptions.md`).
- Open questions (`OQ`): OQ-001..OQ-016 (see `registers/open-questions.md`).

Key assumptions summary:
- ASM-001 Standard preset · ASM-002 mobile landscape + desktop · ASM-003 premium one-off · ASM-004 audience 8+ family-friendly · ASM-005 4 chapters × 6 sites = 24 sites · ASM-006 session 10–20 min · ASM-007 no-fail untimed sites · ASM-008 deterministic socket/transform rules · ASM-009 4 piece families + Open + Patch special socket, each with shape/pattern badge · ASM-010 hybrid control (move Patch + direct piece manipulation) · ASM-011 single hopeful ending with optional Album replay · ASM-012 no voice-over; text and wordless character sounds · ASM-013 English-only launch, strings externalised · ASM-014 small team, 12–16 weeks · ASM-015 3D-rendered sprites on layered 2.5D stage.

## Smallest prototype
- Smallest prototype that tests the fun and the two risks: a Unity 2.5D greybox vertical slice of **3 sites (~7–10 minutes)** with placeholder art (`TEMP-ASSET`) and one representative moment of each core idea:
  - **Site P1 = LVL-01-01 "The First Loose Piece":** collect one Square, place it, feel the snap and restoration payoff. Tests comprehension and feedback.
  - **Site P2 = LVL-01-03 "Two Halves":** two Triangles combine into one Square that carries the Story Piece mark; tests transform comprehension and the "piece becomes the answer" idea.
  - **Site P3 = LVL-01-06 "The House That Left a Space":** a Story Piece placed in an Open/Shift socket reconfigures the board and unlocks the true restoration; tests the unique twist, Design Shift clarity and hint truthfulness.
  - Includes the full minimal flow: explore, collect, shape gate (Circle form if prototype includes LVL-01-02; optional cut per prototype scope), Fit Board, hint, undo/reset, site complete with memory beat, pause/quit and save/resume.
- Success criteria (see `references/quality-gates-and-validation.md` Gate 4; all thresholds `ASM`):
  - ≥ 4 of 5 target players understand the goal of P1 unaided (observation, not prompting).
  - ≥ 4 of 5 target players want to play the next site.
  - Median enjoyment ≥ 4/5; median perceived fairness ≥ 4/5.
  - ≥ 4 of 5 can explain, unprompted, that the Story Piece belonged in the open socket and changed the plan in P3 (twist comprehension — added criterion).
  - Zero crashes, zero P0 blockers; input-to-feedback ≤ 100 ms observed/measured on the minimum target device class.
- Test method: moderated think-aloud playtest with 5 target players (8+, puzzle/adventure players; guardian consent for minors), observation notes + 5-point enjoyment/fairness scale + short free-recall questions; no personal data stored (`test-notes.md`).
