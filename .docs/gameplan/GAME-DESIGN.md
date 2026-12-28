# GAME-DESIGN — Perfect Block Fit — The Shape of Home

## 0. Document control

- **Game:** Perfect Block Fit — The Shape of Home (slug `perfect-block-fit`)
- **Output root:** `C:\Work\Game-dev\perfect-block-fit\.docs\gameplan\`
- **Repository:** `https://github.com/WaterWheelSite/perfect-block-fit` (public; created 2026-12-28, made public at user request on 2026-12-28)
- **Preset:** Standard (ASM-001; default rule — user confirmation pending OQ-001)
- **Mode:** one-go — Gate 1, Gate 2, Gate 3 (Batches A–D), Gate 5, mandatory asset engine and Gate 4/6 assessments completed in one run
- **Date:** 2026-12-28 · **Status:** design complete at design level; Gate 4 `HOLD — awaiting prototype test results`; Gate 6 `HOLD — verification pending`
- **Source:** User brief "Perfect Block Fit — The Shape of Home" (FACT-USER). No Unity project or build exists yet; no prototype result, playtest, device test or legal sign-off is claimed.
- **Rule ownership:** this master document summarises and points to owner files; where a detail conflicts, the owning file and the Conflict Order in the skill apply. Sections are rebuilt from the owner files at handoff.

## 1. Executive summary

**Perfect Block Fit — The Shape of Home** is a 2.5D side-view, story-driven shape-reconstruction puzzle adventure for ages 8+ and families. In the world of **Forma**, every creature, building and mountain is made of geometric shapes once held together by **the Great Frame**. When the Frame shattered, places lost pieces and creatures lost parts of themselves. The player is **Patch**, a small shape-shifter with no fixed form, who collects loose pieces, rotates, resizes, combines and splits them, shifts his body between Square, Circle, Triangle and Misfit forms, and restores living places. Every Story Piece carries a belonging mark and a two-line memory; on **Shift sites**, placing the Story Piece in the Open Heart changes the whole plan. Across four chapters Patch discovers that the Frame was deliberately broken by its keeper, the Curator, to stop it from rejecting "imperfect" shapes — and that Patch himself is the missing piece that was never designed to exist. The finale lets Patch fill the Heart Socket as a Misfit, turning the Frame into an open lattice with room for every shape.

- **Core promise:** "Every missing piece has a story, and every place can make room for it."
- **Core rule:** a piece fits a socket only when family, size, required orientation and belonging mark agree; two matching Triangles combine into a Square and eligible Squares split into two Triangles; placing a Story Piece in a Shift Socket switches the board from the old blueprint to its New Shape plan.
- **Scope:** 4 chapters × 6 sites = **24 sites**, 24 Story Pieces/Album pages, 5 Patch forms, 33 story beats, 19 screens, 110 visual assets, 6 animation sheets, 69 SFX variants, 14 music tracks/layers, **199 generated prompt outputs** with zero missing prompts.
- **Model / platform (assumed):** premium one-off, no ads/IAP/live ops; Android 8+/iOS 15+ landscape + Windows 10+/macOS 12+ desktop; English-only launch; no voice-over. Untimed, no fail states, free unlimited hints/undo, full colour-blind/sound-off/reduced-motion support.
- **Design-stage evidence:** 30 requirements, 22 assumptions, 22 decisions, 17 open questions, 14 risks, 12 policy rows, 34 ethics audit rows PASS, 86 test cases specified (0 executed), 116 traceability rows, 24/24 site solutions replay-validated.

## 2. Game Profile (owner: `profile.md`)

**Player fantasy:** you are Patch, a creature with no fixed shape, who can become the piece a broken place needs — and discover that belonging does not require staying in one shape. **Promise:** every missing piece has a story and every place can make room for it.

**Player Needs Profile:** primary explorer + mastery seeker; secondary relaxer + narrative-immersed. Top needs: **curiosity** (world/memory mystery), **competence** (fair deterministic shape "aha"), **relatedness/belonging** (restoring creatures and homes; theme enacted mechanically). Not targeted: social comparison, leaderboards, urgency/FOMO, streaks, gambling-style rewards, spending-driven status.

**Core experience:** explore side-view sites → collect loose pieces → shape-shift through form gates → transform pieces on a Fit Board → complete the structure → restoration animation + two-line memory + Album page → next site. **Win:** every active required socket filled validly; Shift sites complete only in `newshape`. **Fail:** none by design (ASM-007). **Session:** 10–20 min (2–4 sites + one story beat). **Stopping point:** every site boundary and chapter end.

| Classification axis | Value |
|---|---|
| Experience / genre | puzzle (primary) + adventure/narrative (secondary) |
| Session model | level session grouped into chapter sittings |
| Content structure | 4 chapters × 6 handcrafted restoration sites (24) |
| Dimension | 2.5D |
| Camera | side-scrolling side view with short cinematic pushes into Fit Board/chapter reveals |
| Art style / representation | tactile, warm, geometric, playful, storybook; hybrid 3D-rendered stylised sprites on layered 2D stage planes (no runtime 3D meshes) |
| Interaction | move, tap/collect, drag/drop, rotate, resize, combine/split, shape-shift, story |
| Narrative | character-led linear storybook with environmental/memory storytelling; single hopeful ending |
| Complexity | layered (collect → rotate → resize → combine/split → shape-shift → belonging marks → Design Shift) |
| Platform / input | mobile landscape first (Android 8+, iOS 15+) + desktop (Windows 10+, macOS 12+); touch + mouse/keyboard; no gamepad launch |
| Business model | premium one-off; no ads, IAP, subscriptions or live ops |
| Production scale | small team, 24 sites, 12–16 weeks to content-complete (ASM-014) |
| Preset | **Standard** (ASM-001) |

**Audience:** 8+ family-friendly, reading age 9+; no violence, horror, chat or UGC; Curator is kind and misguided; child-directed privacy rules apply. **Accessibility:** colour never the only signal; ≥ 4.5:1 normal / ≥ 3:1 large/UI contrast; colour-blind palette; reduced motion; sound-off complete; 150 % text; 48 dp targets; keyboard/focus; screen-reader labels; high contrast; flash ≤ 3/s; haptics toggle. **Team/budget:** 1 designer, 1 Unity programmer, 1–2 artists, contract audio, QA; 12–16 weeks (ASM-014/021).

**Experience Hypothesis:** "For curious, story-loving puzzle players aged 8+ and their families, Perfect Block Fit — The Shape of Home delivers the feeling of helping a broken world belong again by becoming the shape a place needs, through collecting, rotating, resizing, combining and placing geometric pieces and shifting Patch's body to fit shape gates, and succeeds if, in a prototype playtest with 5 target players, at least 4 of 5 understand the goal of each of the first two sites unaided, at least 4 of 5 can explain unprompted that the Story Piece changed the plan or belonged in a specific socket, at least 4 of 5 want to play the next site, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, with zero crashes or P0 blockers."

**One thing that must be fun:** the "aha" of making a piece belong — seeing shape, size, orientation and memory mark line up, and on Shift sites discovering that placing the Story Piece in the open heart changes the plan. **Largest design risk:** socket matching becomes trivial or opaque (RSK-001/002/003). **Largest technical risk:** a deterministic, soft-lock-free board state machine + validated replay/hints for all 24 sites (RSK-005/006). **Smallest prototype:** 3 greybox sites — LVL-01-01 (collect/place/snap/restoration), LVL-01-03 (combine two Story Triangles), LVL-01-06 (Design Shift); full explore→board→hint→undo→complete→memory→map flow; 5-player moderated think-aloud test.

## 3. Module Activation Report (owner: `module-activation.md`)

Preset **Standard**; 19 ACTIVE / 4 NOT APPLICABLE / 0 BLOCKED.

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding and profile | ACTIVE | Core Gate 1 profile/hypothesis |
| Mechanics and interaction | ACTIVE | Fit Board, transforms, Shift, forms/gates, hints, tutorial |
| UI and screens | ACTIVE | 19 screens/overlays, tokens, components, scene plan |
| Player experience | ACTIVE | Always-loaded needs/rationale |
| Prototype and validation | ACTIVE | Gates 1–6; 5-player prototype test |
| Reuse audit | ACTIVE | Org repos inspected; 24-row register |
| Technical architecture | ACTIVE | Unity plan, save, determinism, budgets, CI |
| Art and asset pipeline | ACTIVE | 2.5D look system, 110 visual assets, budgets |
| QA and playtesting | ACTIVE | 86 test cases, device matrix, two rounds |
| Accessibility and localization | ACTIVE | Colour-blind, sound-off, reduced motion, 150 %, keyboard/SR |
| Ethics | ACTIVE | Full EQ-01..21 audit |
| Game feel and reward | ACTIVE | 6-step combo ladder + 20 reward rows |
| Level and content design | ACTIVE | 24 sites, 8 full samples, data validator |
| Narrative and world | ACTIVE | Forma, cast, 33 beats, mystery boxes |
| Progression and economy | ACTIVE | Simpler no-currency progression plan (forms, chapters, Album) |
| Simulation and systems | NOT APPLICABLE | Board/shift/gates are deterministic puzzle rules; no autonomous systems/resource flows |
| AI and procedural systems | NOT APPLICABLE | All 24 sites handcrafted; no procedural/adaptive AI |
| Animation and audio | ACTIVE | 71 ANM, 46 SFX bases/69 outputs, 14 MUS, 7 HAP |
| Monetization and live ops | NOT APPLICABLE | Premium one-off (ASM-003); no ads/IAP/live ops |
| Retention | NOT APPLICABLE | No daily loop/streaks/events/notifications; closure at site/chapter end |
| Analytics and privacy | ACTIVE | 25 consent-gated PII-free events |
| Release and legal | ACTIVE | Standard checklist, store plan, privacy, licences, production |
| Asset prompts | ACTIVE | Mandatory 199-output prompt pack |

**Gate 2 reuse outcome:** `reuse-register.csv` has 24 rows. No reusable runtime game code, site data or art/audio library exists in project or organization → 21 components are `NEW` (`GAME-*`, `ASSETS-01`); `ORG-PIPE-01` `unity-publishing-pipeline` is `CONFIGURE` later as build/release tooling; `ORG-SKILLS-01` and `ORG-STANDARDS-01` are `REUSE` reference only.

## 4. Narrative and world (owner: `narrative.md`)

**World rules:** Forma's objects have belonging marks (memory glyphs) if they came from something broken; a piece fits only by family/size/orientation/mark or an Open socket; Story Pieces remember their people; the Great Frame's keepers enforced a **Decree of Perfect Form** that excluded Irregular "Misfits" and the Unshaped; the Curator deliberately shattered the Frame so no one else would be forced to fit; Patch is the missing piece never designed to exist and fills the Heart Socket as a Misfit.

**Cast (`CH-01..CH-06`):** **Patch** (wants a fixed shape/place; flaw: changes to be accepted; change: belongs as himself); **Quill** (guide; wants every piece catalogued; flaw: treats blueprint as absolute; change: blueprints serve the living); **Mara** (round lantern caretaker; wants her first purpose; flaw: purpose = original design; change: chooses to be lantern-keeper her own way); **Tovan** (triangular mountain elder; wants exact restoration; flaw: fears change; change: accepts a shelter built around the gap); **Nix** (irregular child; wants a place without being flattened; flaw: hides his shape; change: proudly becomes a key that shifts the Frame); **The Curator** (last keeper; wants to prevent another shatter; flaw: believes difference broke the world; change: learns the Frame broke because it could not flex).

**Arc:** `STB-001` hook/awakening → `STB-002..009` Chapter 1 The Empty Space (first restore, first Shift) → `STB-010..017` Chapter 2 Pieces of Everyone (Lantern Hollow/Stonebrow, Mara/Tovan, whole-only family square, lantern workshop) → `STB-018..025` Chapter 3 The Imperfect World (Quiet Archive, Nix, Irregular/Misfit, **midpoint `STB-024`** Curator's confession) → `STB-026..033` Chapter 4 The Final Piece (Stair of Shapes, Open Heart, Patch Socket, Frame Remembers, **climax `STB-032`** Patch fills the Heart, **epilogue `STB-033`** "Perfect was never one shape"). Every memory beat is max two short lines, skippable, saved once to the Belonging Album and replayable. All 33 beats map to sites/screens; chapter mystery boxes are planted, recalled and answered.

**World change:** site completion wakes chapter layers and adds a restored motif; Shift sites show a visibly different New Shape silhouette; chapter end animates all six nodes; finale opens the Great Frame into a prismatic mosaic; 24 Album pages fill 0/24 → 24/24.

## 5. Core mechanics (owner: `mechanics.md`)

**Board (`fitboard-schema/1`).** A Fit Board has discrete sockets on a 6×4 layout grid; one piece per socket, so no overlap is possible. Socket fields: `family` ∈ {SQUARE, TRIANGLE, ROUND, IRREGULAR, OPEN, PATCH}, `size` 1/2, `rotation` ∈ {ANY,0,90,180,270}, `glyph_rule` ∈ {ANY, NONE, story ID}, `required_in` ⊆ {blueprint, newshape}. Piece fields: family, size, rotation, glyph, bond, `can_resize/can_split/can_combine`, `story`, optional `patch`. Inventory invariant: every physical piece unit is in the satchel or one socket; no action creates/destroys units.

**Placement validation (first failure wins):** (1) socket active in current config; (2) empty; (3) size matches; (4) family matches or socket is OPEN (OPEN never accepts PATCH); (5) orientation matches if fixed; (6) belonging mark: `ANY` / `NONE` accepts only glyph-less / exact story ID. Invalid drop returns the piece with a gentle wobble, soft sound and exact refusal line; nothing is lost or penalised. A placed piece can be tapped/dragged back to the satchel.

**Transform verbs:** **Rotate** 90° steps (CW; CCW via long-press/Shift+R); orientation enforced for Triangle/Irregular fixed sockets, ignored for ANY/Square/Round. **Resize** toggles Size I ↔ II for Square/Triangle/Round when `can_resize`; Irregular fixed Size I; placed pieces must be returned first. **Combine** two Triangles with same size, glyph and bond (both `can_combine`) → one Square same size/glyph/bond, `can_split=true`, `can_resize` = both; generic + story pair refused. **Split** eligible Square (`can_split=true`) → two Triangles same size/glyph/bond; whole-only Story Pieces (`can_split=false`) stay whole; combine/split are exact inverses and preserve the belonging mark.

**Design Shift:** Shift Socket is OPEN, size 1, `glyph_rule = story_id`, active in both configs; other blueprint sockets reject the Story Piece. Placing it triggers a 700 ms transition: input locks, config → `newshape`, blueprint-only sockets close, any pieces on them return intact to the satchel, newshape sockets open, completion is checked. A Shift site cannot complete on blueprint; no dead end; Undo restores blueprint and all pieces. **Completion:** every active socket filled validly → 250 ms wait → restoration → Site Complete (`STANDARD` or `NEW_SHAPE`). No stars/score/time/move count. **No fail:** invalid attempts, wrong gate form, disabled transforms are reversible; Undo/Reset/Restart/Hints free and unlimited.

**Patch forms & gates:** `FORM-01` Blob (start), `FORM-03` Circle (LVL-01-02), `FORM-02` Square + `FORM-04` Triangle (LVL-01-05), `FORM-05` Misfit (LVL-03-02). Gate passes automatically in matching form; non-matching stops gently and pulses the correct unlocked chip; no damage. Square pressure plate only pressed by Square form. **Controls `CTRL-01..18`:** touch arrows/form chips/action bar, keyboard A/D or arrows, E/Space collect, 1–4 forms, F/Enter board, Tab/arrows/Enter select, drag or Enter place, R/Shift+R rotate, T resize, C combine/split, Z/Ctrl+Z undo, Backspace reset, H hint, Esc pause, Space/Enter story, Tab focus. **States `SYS-001..015`:** Boot, Menu, Map, Preview, Explore, GatePrompt, BoardIdle, Selected, Dragging, Transform, ShiftTransition, SiteComplete, MemoryBeat, Pause, Error/Recovery.

**Objects `OBJ-001..022`:** Loose Piece, Story Piece, five socket types + Shift Socket + Patch Socket, four Shape Gates, Fit Board Anchor, Living Structure, Loose-piece Nest, Hint Ghost, Square Pressure Plate, Satchel Tray, Belonging Album Page, Form Chip, New Shape Blueprint Overlay.

**Tutorial `TUT-001..012`:** first 10 sites teach one idea at a time — move/collect, board/drag/place, Circle gate, resize, combine, split/rotate, three forms, Design Shift, Open sockets, whole-only Story Piece, then Irregular rotation/Misfit. Skippable, replayable, no timer/ads/pressure; wrong input gets a gentle pulse. **Hints:** 3 tiers derived from the validated canonical solution (nudge piece → locate socket/transform → ghost + "Place for me" undoable); assist pulse after 3 invalid attempts or 120 s idle, once per 60 s, non-blocking. **Mechanics `MECH-001..014`:** collect, explore, shape-shift/gates, placement, rotate, resize, combine/split, perfect fit, Design Shift, living restoration, memory/Album, hints/assist, undo/reset/restart, Belonging Album; each has a Psych Rationale and mastery arc.

## 6. Levels and content (owner: `levels.md`; data: `data/levels.json`)

- **24 sites:** 4 chapters × 6; tiers Tutorial 4 / Easy 3 / Medium 8 / Hard 6 / Expert 3; types tutorial 4 / standard 11 / shift 8 / finale 1. No Relax/Bonus/Daily/timed types — every site is no-fail and untimed. Relief sites: LVL-02-05, 03-02, 04-02.
- **Chapters:** CH-01 The Empty Space (first piece, round door, two halves, split square, three forms, first Shift); CH-02 Pieces of Everyone (Mara's round, mountain corner, two-bank bridge, rain roof, family's last square, lantern workshop); CH-03 The Imperfect World (rejection ledger, crooked door/Misfit, rigid wall, Mara's memory, bent village, Curator's blueprint); CH-04 The Final Piece (stair of shapes, open heart, shape Patch chose/Patch token, keeper's last fit, frame remembers, **LVL-04-06 The Shape of Home** with 8-socket New Shape plan and Patch in the Heart Socket).
- **8 full samples (DEC-019):** LVL-01-01, 01-03, 01-06, 02-01, 02-05, 03-03, 03-06, 04-06 — goal, sockets, pieces, canonical solution, hint mapping, teaching purpose, psych rationale, expected time/result in `levels.md` §5.
- **Data validation:** `tools/verify_levels.py` replays every canonical solution: **PASS — 24 sites, 24 story pieces, 9 shift/finale**; shift/finale end `newshape`, non-shift end `blueprint`; finale places PATCH in heart; completion only on final step. Hint tiers derive from the same `solution[]`.
- **Difficulty curve (`ASM`):** 95 % → 45 % first-try targets, sawtooth ramps with relief sites, 2:00–7:00 site times, 110–130 min first playthrough, 8–10 sessions. Time/success tuned in Gate 4/Round 2 (OQ-015).
- **Pipeline:** author JSON → schema/replay validator → hint check → human play check on phone + desktop → approval; rejection criteria and rollback rules in `levels.md` §6.

## 7. Progression and economy (owner: `economy.md`)

**No currency, shop, upgrades, boosters, energy or lives.** Progression is unlocks + collection: 5 forms (Blob start; Circle at 01-02; Square + Triangle at 01-05; Misfit at 03-02), sequential sites/chapters (chapter N+1 after all 6 sites + closing beat), 24 Belonging Album pages (0/24 silhouettes visible from start; awarded once on first completion), finale + epilogue + credits. Every site awards exactly its own progress; no repeat rewards, no grind, no random drops, no paid path. Whole-game table covers all 24 sites; Day 1/7/30 are play windows, not login streaks. Anti-exploit: idempotent completion/Album writes, invariant reconciliation on load, no device-clock use, atomic commit. Economy simulator `N/A — no currency or priced resource`.

## 8. Reward map and game feel (owner: `reward-map.md`)

**6-step colour-combo ladder:** 1 Tick (`#FFE7A8`/`#FFD166`, 120 ms, C5, HAP-001) → 2 Pop (`#FFB36B`/`#FF8A73`, 180 ms, E5, HAP-002) → 3 Burst (`#6FE3D2`/`#4FE0CC`, 280 ms, G5, HAP-003) → 4 Payoff (`#FFD166`/`#FFE29A`, 700 ms, A5→C6, HAP-004) → 5 Milestone (prism coral/teal/gold/plum, 1800 ms base; restoration 3.0 s, chapter 3.2 s, finale 4.2 s, C6+E6, HAP-005) → 6 Legacy (full palette panel wash, 3600 ms, C6-E6-G6, HAP-006). Every step has shape/pattern + text/sound backup and a static reduced-motion alternative; no step flashes more than once per trigger (≤ 3/s, no full-screen white).

**20 reward rows `DM-001..020`:** pickup, rotate, resize, snap, combine, split, gentle refusal, Design Shift, memory beat, Fit complete, living restoration, chapter milestone, Album page unlock, hint reveal, Undo/Reset comfort, afterglow/next preview, tutorial first success, finale bloom, epilogue legacy, Album replay. Sequence rules insert 150–300 ms quiet dips before payoffs; levels 4–6 are never stacked without a quiet gap; no reward tied to payment or chance.

## 9. Screens and UI (owner: `screens-and-ui.md`)

**19 screens:** `SCR-BOOT-01`, `SCR-MENU-01..03` (Menu, Belonging Album, Album Detail), `SCR-MAP-01..02`, `SCR-PLAY-01..06` (Explore, Fit Board, Memory Beat, Site Complete, Hint Card, Epilogue), `SCR-SYS-01..07` (Pause, Settings, Privacy & Consent, How to Play, Credits, Save/Error, Confirm). N/A: Shop/Purchase, Ads, Daily/Events/Notifications, Rate prompt, Language picker, Parent Gate (no links/purchases), Offline popup. Back closes top popup → parent; gameplay Back opens Pause; 300 ms navigation/confirm debounce, 120 ms transform debounce; focus loss auto-pauses; focus restored after popup.

**Design system:** tactile/warm/geometric/playful/storybook; top-left 45° light; 4 px `#243047` outline; E1/E2/E3 shadows; bevels 6/8/10 px; 3/4 tilt 4°; 3 layers + foreground with parallax 0.15/0.40/0.80/1.20. **Measured tokens:** ink `#243047` on parchment `#FFF4E3` 12.15:1; ink-2 `#5C6880` on surface 5.51:1; cream on primary `#B9473F` 5.12:1; cream on secondary `#1E786E` 5.20:1; ink on accent `#F4C95D` 8.41:1; focus `#2B6CB0` 5.33:1. Family tokens: Square coral + dots, Triangle teal + chevrons, Round sun + rings, Irregular plum + zigzag, Open cream dashed + plus, Patch amber/teal heart-notch; colour-blind-safe variant exists. **Typography:** Fraunces display + Nunito Sans body (both SIL OFL 1.1); body 28 px min 22 px at 1080p; 150 % scale; 30–40 % expansion ready. **Layout:** 1920×1080 reference, 16:9–20:9 mobile, 16:9–21:9 desktop, 4:3 tablet pillars; 8 px spacing; 48 dp min / 64 dp primary targets. **Canvas/prefab plan:** AppRoot services + additive Boot/MainMenu/WorldMap/Gameplay scenes; layers BG_Far −300 → FG 50 → UI 100+; prefab list in `screens-and-ui.md` §10.

## 10. Art direction and assets (owner: `art-assets.md`; register: `data/asset-register.csv`)

- **Direction:** everything touchable (matte clay/toy), geometry as character, restoration visible, warm storybook hope; 5 adjectives; 6 visual references; world progression CH-01 cool morning → CH-02 golden village → CH-03 plum archive → CH-04 sunrise open Frame; avoid photorealism, horror, weapons, logos, existing IP, flat unshaded final rectangles.
- **2.5D representation:** 3D-rendered stylised sprites on layered 2D stage planes; no runtime 3D meshes; fixed top-left 45° light; 3-layer sprites; bevels; soft bottom-right shadows; 16 environment layers (far/mid/near/foreground per chapter) with ambient loops; foreground centre 64 % transparent.
- **Inventory:** **110 `AST-*` files** — UI 44, ENV 16, CHAR 10 (Patch ×5, Quill, Mara, Tovan, Nix, Curator), OBJ 26, VFX 12, STORE 2. Plus 6 generated animation sheets, 69 SFX variant outputs, 14 music tracks/layers. 2 source-only fonts, 6 captured screenshots, 1 video storyboard. Every row has full contract fields, prompt, negative prompt and acceptance check.
- **Budgets (`ASM`):** texture memory ≤ 160 MB low-end Android / ≤ 320 MB desktop; audio ≤ 40 / 60 MB; build ≤ 120 MB mobile / ≤ 250 MB desktop; draw calls ≤ 80 low-end worst case; atlas plan `UI_Controls` 2048², `UI_Icons` 1024², `GP_Shapes` 2048², chapter atlases; ASTC 6×6 mobile, BC7 desktop. Prototype placeholders `TEMP-ASSET-001..012` mapped in `test-notes.md` §5; zero allowed in release.

## 11. Animation, audio and haptics (owner: `animation-audio.md`)

- **71 `ANM-*`:** UI 8, MAP 6, CHAR 11, OBJ 12, VFX 8, CAM 4, AMB 16, TUT 3, END 3. Generated sheets: Patch idle (6 frames), walk (4), morph (8), celebrate (6), comfort (4), Quill hover (6); 65 procedural tweens/VFX. Feedback ≤ 100 ms; interrupts jump to deterministic end state; board input locks only for 700 ms Shift.
- **2.5D motion:** button press travels bevel height in 80 ms, spring 120–220 ms; parallax caps 8–12 px drift; no camera shake; reduced-motion removes camera pushes, parallax, ambient drift, particles, flashes, bounce, hand motion and sheet sweeps, replacing with static cards/outlines/text.
- **Audio:** warm toy-instrument storybook palette (marimba, music box, felt piano, nylon guitar, celesta, soft strings, paper/wood, lantern bells, airy pads); no harsh alarms, heavy drums or menacing drones; no VO; character timbres `SFX-CHAR-001..009`. **46 SFX bases → 69 variant outputs** (UI 15/19, GP 12/24, OBJ 6/8, CHAR 9/14, AMB 4/4); 2–4 % pitch variation on repeated actions; 150–300 ms quiet dip before payoffs. **14 `MUS-*`:** menu, map, 4 chapter bases + 4 adaptive layers, restoration stinger, epilogue, memory theme, finale bloom; loops/crossfades/ducking -12 dB; music −16 LUFS (MUS-010 −18, MUS-014 −15), peaks < −1 dBTP; SFX peak ≤ −3 dBFS; 16-voice limit with priority. **7 `HAP-*`** optional with toggle and non-haptic fallback; sound-off play fully supported.

## 12. Technical plan (owner: `technical-plan.md`)

- **Baseline:** Unity **6000.3 LTS** (verify patch at start), URP 2D Renderer, IL2CPP, Input System, UGUI + TextMeshPro, Unity Test Framework, JSON site data `fitboard-schema/1`, Git + LFS, addressable chapter groups. Android 8+/current required target API (POL-001), iOS 15+, Windows 10+, macOS 12+; no WebGL launch target.
- **Architecture:** `Game.Domain` pure rules → `Game.Application` commands/session → `Game.Infrastructure` save/adapters → `Game.Presentation` UI/VFX/camera → `Game.Content` loader/validator → `Game.Tests`. Key systems (`GAME-*`): input, content validator, board engine, transform, shift, session/snapshot, gate/form, solution/hint, progression/Album, save, audio, analytics, consent, localization, UI, tutorial, camera, VFX, error/diagnostics, flags; Ads/IAP/Notifications explicitly N/A.
- **Save:** `schema_version=1` stores sites/results/attempts/times, Album, forms, tutorial, story seen, finale, settings, consent, last safe screen; no clock-based data. Atomic write (tmp → replace), backup `.bak`, 128 KB cap, corruption fallback, migration chain with v1→v2 example, invariant reconciliation; incomplete site restarts on kill, completed progress never lost. No cloud/account; no restore-purchases needed.
- **Determinism:** no physics-dependent outcomes; pure reducer on enums/ints; 20 action sequences × 100 runs on two device classes + all 24 site replays. 30-minute soak required.
- **Budgets (`ASM`):** 60 FPS target / 30 FPS floor; ≤ 80/100/120/140 draw calls (low Android/mid/high/desktop); memory ≤ 300/400/500/600 MB; build ≤ 120/140/140/250 MB; cold start ≤ 3.5/3.0/2.5/2.5 s; site load ≤ 1.0/0.8/0.6/0.5 s; restart ≤ 1.0/1.0/0.8/0.8 s; GC ≤ 1 KB/frame; textures ≤ 160/200/240/320 MB; audio ≤ 40/40/40/60 MB; soak no leaks.
- **Build/CI/release:** semantic version + build number; CI compiles, runs EditMode/PlayMode, validates content (`tools/validate_package.py`, `verify_levels.py`) and assets, builds per target, checks size, uploads artifact. `ORG-PIPE-01` via CONFIGURE later. Debug/cheat overlay (`QA_CHEATS`/dev-only) stripped from release with CI symbol check. Rollback = previous store build + local content flag; no remote dependency.

## 13. Accessibility and localization (owner: `accessibility-localization.md`)

- **Measured/covered:** contrast pairs (see §9); colour-blind simulation + shape/pattern/label backups; optional high contrast (6 px outlines); sound-off complete; reduced-motion complete; 150 % text; screen-reader labels/roles/announcements; keyboard-only desktop play with 3 px focus ring; ≥ 48 dp targets (≥ 64 dp primary), one-hand layout; haptics toggle; photosensitivity ≤ 3 flashes/s, no full-screen white flash, soft ramps ≥ 80 ms; captions/story text always; accessible tutorial variants; safe pause/exit.
- **Localization:** launch **English (`en`)** only; all strings externalised under `ui.*`, `hint.*`, `story.stb_<NNN>.*`, `album.*`, `tutorial.*`, `credits.*`; no text baked in images (logo/store exceptions documented); fonts Fraunces + Nunito Sans (SIL OFL 1.1); 30–40 % expansion + pseudo-localization test; RTL `N/A — not launch`; formatting via localization service; content check for 8+ audience. Tests `TC-A11Y-001..009`, `TC-UI-004..007`.

## 14. Analytics and privacy (owner: `analytics-privacy.md`)

**25 consent-gated events `ANL-001..025`:** app_open, first_open, session_start, session_end, menu_action, chapter_start, level_start, piece_collected, board_enter, hint_used, undo_used, reset_used, placement_invalid, combine_used, split_used, design_shift, level_complete, story_beat_seen, finale_complete, album_open, tutorial_step, tutorial_complete, setting_changed, consent_changed, error_logged. Names snake_case/v1; params typed; dedupe keys; offline queue ≤ 200 drop-oldest; random per-session `session_id` only; no PII/device IDs/location/ads. Consent default **off**; reject as easy as accept (focus on reject); withdrawal stops events and clears queue; consent_changed is local audit only. Child-directed minimum data. KPIs/decision rules cover onboarding, site funnel (completion/retry/hint/Shift comprehension), session length, frustration, accessibility adoption, quality, optional satisfaction; warning thresholds trigger design fixes, never pressure/ads/grind.

## 15. QA, validation and gate outcomes (owner: `test-notes.md`)

- **86 test cases:** UI 8, GP 17, TUT 5, DAT 4, PRG 5, SAV 6, ANI 5, AUD 5, A11Y 9, ANL 5, PRF 5, PLT 4, ART 2, REL 2, ETH 4. Covers rules, levels, tutorial, save, accessibility, analytics, performance, platform, art, release, ethics. Smoke list of 16 P0 cases. N/A: ad/IAP/currency simulators.
- **Executed in this package (data-level only):** `tools/verify_levels.py` PASS 24/24; `tools/validate_package.py` PASS; asset prompt coverage PASS zero missing. **No build tests or playtests have been run.**
- **Playtest protocol:** Round 1 Gate 4 = 3-site greybox with 5 target players; Round 2 = Chapter 1 vertical slice with 5–8 players incl. ≥ 2 accessibility/low-skill testers. Measures: goal understanding, want-next, enjoyment/fairness 1–5, twist comprehension, Thank You Test, task success/time, hints/invalid attempts, session length. Thresholds: ≥ 4/5 understand P1, ≥ 4/5 want more, median enjoyment/fairness ≥ 4, ≥ 4/5 explain Design Shift unprompted, zero crashes/P0, input-to-feedback ≤ 100 ms. Failed threshold → fix + retest ≥ 3 testers.
- **Gate 4 outcome:** `HOLD — awaiting prototype test results` (OQ-016). **Gate 6 outcome:** `HOLD — verification pending`; required verification list in `test-notes.md` §6 (builds, 86 tests, save kill/corruption, a11y, performance/soak, ethics re-audit, legal/IP/policy, playtests).

## 16. Release, legal and production (owner: `release-legal.md`)

- **Policy register `POL-001..012`:** Google Play target API, Data safety, Families, store graphics; App Review/App Privacy; ESRB; PEGI; COPPA; GDPR; CCPA/CPRA; desktop store listing. Sources registered 2026-12-28; **live verification at submission pending OQ-014**.
- **Production:** MVP = core systems + Chapter 1; launch = 24 sites, 5 forms, 19 screens, 110 visual outputs, 6 sheets, 69 SFX variants, 14 music, English, premium. Cut list: macOS build, optional Ch4 polish, extra foreground detail, placeholder audio replacement, post-launch Update 1. Out of scope: ads/IAP/live ops/daily/notifications, multiplayer/social/UGC, leaderboards, VO, extra languages, gamepad, editor, runtime 3D, procedural, WebGL.
- **Milestones (`ASM`, 12–16 weeks):** M0 design sign-off 0.5 wk → M1 2-day prototype + Gate 4 (2–3 days) → M2 vertical slice 3 wks → M3 content 5–6 wks → M4 beta/Round 2 1.5 wks → M5 a11y/polish/store 1 wk → M6 soft launch 2–4 wks → M7 global launch 1 wk → M8 90-day plan. RACI: product owner, designer, programmer, artist, audio, QA, privacy/legal, producer. Budget (`ASM`): designer 12 pw, programmer 14 pw, artist 10 pw, audio $3–8k, QA/gifts $0.5–1.5k, devices $0–2.5k, store fees ~$125–250, legal $1–3k, 15 % contingency; no paid UA assumed.
- **Store plan:** short description "Collect, transform and place shapes to bring a broken world home."; long description, 6 bullets, What's New template, keywords/category, differentiation; preview storyboard 15–30 s (hook in 3 s); 6 real-gameplay screenshots; per-platform asset checklist (Android/iOS/desktop); no guaranteed-claims copy.
- **Soft launch & 90 days:** 2–4 weeks small market; metrics/gates Proceed/Tune/Fix/Stop (crash-free ≥ 99.5 %, tutorial completion ≥ 85 %, no site < 45 % completion, enjoyment ≥ 4/5, no P0/P1); weeks 1–2 hotfix, 3–4 tune, 5–8 optional free Update 1, 9–12 Update 2/satisfaction review; rollback/kill switches; no events/urgency.
- **Legal/privacy:** target 8+; ESRB E / PEGI 3 target; no ads/IAP/social/links; privacy policy outline + data inventory (only opt-in analytics, local save, consent; no PII/location/contacts/media; retention/aggregation ≤ 13 months; deletion via withdrawal/uninstall); parent gate N/A; licence register `LIC-001..012` (fonts OFL 1.1, Unity packages, project-owned art/audio, dev tools); IP clearance pending OQ-013; support/refund/incident process specified. Legal/privacy sign-off owner not yet named (OQ-017).

## 17. Reuse and asset engine (owners: `reuse-register.csv`, `asset-engine.md`)

- **Reuse audit (24 rows):** no reusable runtime code/assets existed; 21 `NEW` components (`GAME-*`, `ASSETS-01`), `ORG-PIPE-01` `CONFIGURE`, `ORG-SKILLS-01` + `ORG-STANDARDS-01` `REUSE` reference. Gate 2 PASS.
- **Asset engine:** **199 generated outputs** — 110 visual (`AST-*`), 6 animation sheets, 69 SFX variants (46 bases), 14 music — each with its own prompt row; **74 source-only items** — 2 fonts, 65 procedural ANM implementation rows, 6 captured screenshots, 1 preview storyboard. Prompt checks 0 failures; **coverage PASS — zero missing prompts**. No `TEMP-ASSET` in the pack; prototype placeholder mapping is in `test-notes.md` §5.

## 18. Registers snapshot

| Register | Rows / count | Snapshot |
|---|---|---|
| `registers/requirements.md` | 30 (`REQ-001..030`) | P0/P1/P2/P3; every requirement has acceptance criterion, verification method and test IDs; all Specified (build verification HOLD) |
| `registers/id-registry.md` | all families | Stable ID map; counts reconciled (24 reuse components, 199 prompts, 86 tests) |
| `registers/assumptions.md` | 22 (`ASM-001..022`) | Standard; mobile+desktop; premium; 8+; 24 sites; 10–20 min; no-fail; deterministic rules; 6 families; hybrid control; single ending; no VO; English; small team; sprites-on-2D; difficulty targets; assist thresholds; budgets; 25 analytics events; soft launch; budget; transform rules — all Active, unconfirmed |
| `registers/decision-log.md` | 22 (`DEC-001..022`) | Separate repo; title; axes; socket model; transforms; Shift; no-fail/no-score; art; fonts; form unlocks; linear story; progression plan; analytics; localization; reuse; Gate 4/6 HOLD; 8 samples; 199-output asset pack; 25 events; count reconciliation |
| `registers/open-questions.md` | 17 (`OQ-001..017`) | 14 user/owner confirmations + title/IP search + policy live check + difficulty tuning + **OQ-016 prototype results (blocks Gate 4)** + legal sign-off |
| `registers/risk-register.md` | 14 (`RSK-001..014`) | All Open with mitigations: core fun, Shift confusion, difficulty, hint drift, soft lock, content validation, accessibility, save, performance, scope, art, child privacy, policy, IP |
| `registers/policy-register.md` | 12 (`POL-001..012`) | Real source URLs registered; live verification pending OQ-014; owners and review dates set |
| `registers/traceability.csv` | 116 rows | 30 requirements + 19 screens + 24 levels + chapters/cast/story/reward/analytics/animation/audio/asset/accessibility families; all validated |

## 19. Traceability

`registers/traceability.csv` (116 rows) links every requirement to design sections, systems/components, asset/data IDs and test IDs, and adds entity-family rows (screens, 24 sites, chapters, cast, story families, rewards, analytics, 9 animation families, 7 audio families, 8 asset families, 3 accessibility families). `tools/validate_package.py` checks that every requirement ID, test ID, component ID, asset family range, screen ID, site ID, story group, animation/audio range and analytics/reward range resolves. **Traceability status: PASS at design level (0 unresolved links); build verification HOLD.**

## 20. Deliverable manifest summary (owner: `deliverable-manifest.md`)

- **Written (25):** `GAME-DESIGN.md`, `PROGRESS.md`, `profile.md`, `module-activation.md`, `reuse-register.csv`, `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `test-notes.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `economy.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `analytics-privacy.md`, `release-legal.md`, `asset-engine.md`, `deliverable-manifest.md`, `data/levels.json`, `data/asset-register.csv`, `registers/*` (8 files), `tools/*` (5 scripts).
- **N/A — reason (4):** `simulation.md` (deterministic rules only), `ai-procedural.md` (handcrafted content), `monetization.md` (premium one-off), `retention.md` (no daily loop) — four N/A deliverables, all recorded in `deliverable-manifest.md`.
- **Not delivered (correctly):** Unity project, generated art/audio binary files, build artifacts, executed test logs, signed legal/IP clearances — these are next actions, not claimed.

## 21. Final self-check

### 21.1 Gate status

| Gate | Status | Evidence |
|---|---|---|
| Gate 1 — Understand | **PASS (design)** | Complete profile, falsifiable hypothesis, classification, routing, assumptions/OQs |
| Gate 2 — Reuse audit | **PASS (design)** | 24-row register with evidence and decisions |
| Gate 3 — Design | **PASS (design)** | 19 active module files + asset engine; acceptance checklists in each file |
| Gate 4 — Prototype | **HOLD — awaiting prototype test results** | No build/playtest; OQ-016; scope/protocol ready |
| Gate 5 — Production/traceability | **PASS (design)** | 116-row traceability, 86 test cases, manifest, master rebuild |
| Gate 6 — Release readiness | **HOLD — verification pending** | Required verification list in `test-notes.md` §6 |

### 21.2 "Done when" checklist (SKILL)

- [x] Output root defaulted to the new repo's `.docs/gameplan/` (default) and recorded; no overwrite of the existing Laser Escape package.
- [x] Gates completed at most three checkpoints in one-go mode; Gate 4/6 honestly `HOLD` with open verification.
- [x] No `"continue"` waits in one-go mode; prototype testing not invented or allowed to block the complete plan.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`.
- [x] Every linked skill file exists; every active module has its file; rule/number ownership is pointed to one owner file.
- [x] Registers updated; traceability meets Standard depth; Ethics Audit has no open FIX.
- [x] `GAME-DESIGN.md` is the current master; `asset-engine.md` exists with zero missing prompts (199 generated outputs + 74 source-only).
- [x] Final handoff gives output path, folder tree, open `ASM`/`POL`/`OQ`/`DEC`/`RSK` counts, and next actions with owners (see final chat handoff + `PROGRESS.md`).

### 21.3 Open items summary

- **ASM 22:** all Active; user should confirm `OQ-001..012` (preset, platforms, premium model, 8+ audience, 24-site scope/team, no-fail, controls, single ending, no VO/English, hybrid art, opt-in analytics, budget).
- **OQ 17:** all open; `OQ-016` blocks Gate 4; `OQ-013` (trademark/IP), `OQ-014` (live policy check), `OQ-017` (legal/privacy sign-off) block release.
- **DEC 22, RSK 14, POL 12:** recorded; risks mitigated; policies need live re-verification at submission.
- **Test status:** 86 test cases specified; 0 executed on a build. Data-level validators pass (24/24 site replays, package consistency, prompt coverage).
- **Next action:** confirm defaults, start the Unity project, build the 3-site greybox prototype, run the 5-player Gate 4 playtest, then M2 vertical slice.

## 22. Final compliance note

This master document consolidates the complete Standard design package for Perfect Block Fit — The Shape of Home. It does not claim a Unity build, prototype pass, playtest result, legal clearance or release readiness. All design-stage deliverables are written; Gate 4 and Gate 6 are `HOLD` with the exact verification items listed in `test-notes.md` §5–6 and `PROGRESS.md`.
