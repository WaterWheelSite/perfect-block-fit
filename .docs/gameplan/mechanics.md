# Mechanics and Interaction

Owner module: `modules/mechanics-and-interaction.md`. Feedback timings and intensity levels are owned by `references/game-feel-and-reward.md`; screen IDs and layouts by `screens-and-ui.md`; content instances by `levels.md`; save rules by `technical-plan.md`.

## 1. Core loop and play layers

**Core loop (intention → action → system response → feedback → consequence → next decision):**

1. **Intention:** "This place is missing pieces. Which piece belongs here, and what shape do I need to be?"
2. **Action:** Explore the side-view site, collect loose pieces, shift Patch's form through a gate, then drag/rotate/resize/combine/split pieces on the Fit Board.
3. **System response:** Validity check returns valid snap or gentle refusal; Design Shift reconfigures a Shift board; completion check fires.
4. **Feedback:** Within 100 ms the piece squashes/glows, ticks or snaps; at completion a 3–6 s restoration sequence plays.
5. **Consequence:** The site restores, a Story Piece memory beat unlocks a Belonging Album page, save advances, next site opens.
6. **Next decision:** Continue to the next site, replay a memory in the Album, or stop at a clean site boundary.

**Second-by-second loop:** read socket → select/drag piece → rotate/resize/combine if needed → release over socket → see valid snap or soft refusal → next gap.

**Minute-by-minute loop:** enter site (10–20 s explore) → collect 1–4 pieces and pass 0–4 form gates (20–60 s) → solve Fit Board in 4–12 actions (60–180 s) → restoration + memory beat (8–12 s) → afterglow + next-site preview (3–6 s).

**Session loop:** 2–4 sites (10–20 min) → site complete → map → clean stopping point with saved progress and a non-pressuring next-site preview.

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Feel a piece answer | Drag, rotate, resize, drop | Soft tick, snap ring, family badge pulse, haptic | Competence, calm | Immediate causal feedback supports perceived control and flow (Research: self-determination; Heuristic: feedback clarity) |
| Site | 2–5 min | Make every socket belong | Collect, shift form, solve board | Restoration sequence, memory beat, Album page | Competence, curiosity | Insight and visible restoration create a peak-end payoff (Heuristic: peak-end; Limited: narrative transportation) |
| Session | 10–20 min | Complete 2–4 sites and stop cleanly | Choose next site or leave | Site-complete summary, map progress, gentle next preview | Autonomy, completion | Clear closure supports player-paced stopping (Heuristic: Zeigarnik/closure used responsibly) |
| Daily | 1 day | N/A — no daily loop, streak, event or notification exists | — | — | — | `N/A — premium story game; no return-pressure design` |
| Long-term | 12–16 sites / 4 chapters | Restore Forma and understand the Frame | Progress across chapters, Album completion | Chapter restoration, New Shape Frame, epilogue | Relatedness, ownership, completion | Ownership through visible world change and a story that reframes earlier sites (Heuristic: narrative transportation; Limited: ownership) |

**Natural stopping point:** the end of every site after the memory beat and afterglow, and the end of every chapter after the closing beat. No countdown, streak or "come back later" pressure exists.

## 2. Controls

Input is mapped to **intents** (`GAME-INPUT-01`), never directly to device events. Keyboard focus order is left-to-right, top-to-bottom within the active panel; all interactive elements have visible focus.

| Control ID | Action | Touch input | Mouse / keyboard equivalent | Tolerance / timing | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Move Patch left/right | Hold on-screen arrow button (bottom-left, ≥ 64 dp) | Hold `A`/`D` or `←`/`→` | Walk speed 420 px/s at 1080p; dead zone none | `ANM-CHAR-002` walk, `SFX-UI-001` soft step | Both directions held → cancel movement; released on pause |
| `CTRL-02` | Collect loose piece / interact | Tap piece or its **Collect** prompt within 96 px | `E` or `Space` near piece | Prompt appears within 96 px; 250 ms double-tap debounce | `ANM-OBJ-002`, `SFX-GP-001` (3 variants), `DM-001` | Repeated collect does not duplicate; piece already collected shows no prompt |
| `CTRL-03` | Shape-shift Patch | Tap form chip on the form bar, or tap the highlighted gate prompt | `1`–`4` for unlocked forms; `Q`/`E` cycles | Morph 250 ms; feedback ≤ 100 ms | `ANM-CHAR-003`, `SFX-CHAR-001..004`, `DM-003` | Locked forms hidden; switching disabled while dragging a piece |
| `CTRL-04` | Enter Fit Board | Tap Fit Board anchor when within 120 px | `F` or `Enter` near anchor | Board camera push 350 ms | `ANM-CAM-001`, `SFX-UI-004` | Re-entering resumes in-session board state; no duplicate entry |
| `CTRL-05` | Select piece in satchel | Tap piece card | `Tab`/`Shift+Tab` or `←`/`→` between cards, `Enter` | Card lifts 6 px; selected outline 4 px | `ANM-OBJ-003`, `SFX-UI-001` | Selection on empty satchel does nothing |
| `CTRL-06` | Drag and drop piece to socket | Drag from card or placed piece; release over socket | Mouse drag; or select piece, move focus to socket, `Enter` | Snap radius 72 px; drop outside returns; 300 ms navigation debounce does not affect drag | `ANM-OBJ-003`, `ANM-OBJ-008` or `ANM-OBJ-009`, `SFX-GP-006` or `SFX-GP-007` | Drag cancelled by pause/background returns piece; rapid two-finger drag uses first pointer only |
| `CTRL-07` | Rotate selected piece 90° clockwise | Tap **Rotate** action button (≥ 64 dp); long-press rotates counter-clockwise | `R` clockwise; `Shift+R` counter-clockwise | One step per 120 ms; animation 160 ms | `ANM-OBJ-004`, `SFX-GP-002` (3 variants), `DM-002` | Square/Round still rotate visually but sockets use `ANY`; rotation capped at 4 steps |
| `CTRL-08` | Resize selected piece Size I ↔ Size II | Tap **Size** button | `T` | Animation 180 ms; disabled if `can_resize=false` | `ANM-OBJ-005`, `SFX-GP-003` (2 variants), `DM-003` | Irregular cannot resize; disabled control shows reason; resizing a placed piece is not allowed until returned to satchel |
| `CTRL-09` | Combine or Split | Tap **Combine** on a selected Triangle or **Split** on a selected eligible Square | `C` | Animation 260 ms; feedback ≤ 100 ms | `ANM-OBJ-006`/`ANM-OBJ-007`, `SFX-GP-004`/`SFX-GP-005`, `DM-005`/`DM-006` | Combine pairs selected Triangle with lowest-ID matching Triangle in satchel; incompatible/whole-only shows disabled state and hint-card reason |
| `CTRL-10` | Undo | Tap **Undo** button | `Z` or `Ctrl+Z` | One action per tap; ≤ 1 frame logic + 160 ms animation | `ANM-OBJ-008` reverse, `SFX-UI-010` (2 variants), `DM-017` | Unlimited while on the board; disabled when history empty; Undo across Shift restores blueprint state |
| `CTRL-11` | Reset board | Tap **Reset** button | `Backspace` | Restores initial board in ≤ 1.0 s | `ANM-OBJ-012` quick, `SFX-UI-011`, `DM-017` | Reset is pushed to Undo history, so no confirmation is needed |
| `CTRL-12` | Hint | Tap **Hint** button | `H` | Opens `SCR-PLAY-05` in 180 ms; cycles tiers 1→2→3→1 | `ANM-UI-002`, `SFX-UI-009` (2 variants), `DM-014` | Free/unlimited; if tier 3 "Place for me" is used it performs one canonical step, undoable |
| `CTRL-13` | Pause / Back | Tap pause button; Android back | `Esc`; Android back | Opens Pause; no gameplay time runs while paused | `ANM-UI-002`, `SFX-UI-004` | In board, back opens Pause; in popup, closes popup first; in Explore, returns to Pause/Menu as per flow |
| `CTRL-14` | Skip / continue story beat | Tap **Skip** or **Continue** | `Space` or `Enter` | Immediate; max 2 lines | `SFX-UI-014` skip, `SFX-UI-001` continue | Skipping still saves the Album page; beat can be replayed from Album |
| `CTRL-15` | Map / Album navigation | Tap site node or Album card | Arrow keys + `Enter`; `Tab`/`Shift+Tab` focus | 300 ms navigation debounce | `ANM-MAP-003`, `SFX-UI-001` | Locked nodes show how to unlock, not a purchase prompt |
| `CTRL-16` | Confirm dialogs | Tap primary/secondary | `Enter` confirms, `Esc` cancels | 300 ms debounce on confirm | `SFX-UI-001`/`SFX-UI-002` | Double tap claims once; no purchase dialogs exist |
| `CTRL-17` | Settings toggles and sliders | Tap toggle / drag slider | Arrows adjust, `Space` toggles | Toggle 180 ms; value applied immediately | `SFX-UI-003` (2 variants) | Haptics toggle independent; reduced-motion applies immediately |
| `CTRL-18` | Focus navigation | External keyboard/switch | `Tab`/`Shift+Tab`, arrows, `Enter`, `Esc` | Focus ring 3 px `#2B6CB0`; focus never trapped | `ANM-UI-005` focus pulse | Focus returns to the invoking control when a popup closes |

One-hand phone reachability: primary exploration controls sit in the lower-left (move) and lower-right (Collect / Fit / form bar above thumb reach) zones; the Fit Board action bar (Rotate, Size, Combine/Split, Undo, Hint) sits along the lower-right and lower-centre. All targets ≥ 48 dp, primary targets ≥ 64 dp on phones.

## 3. Rules

### 3.1 Board and pieces

- A **Fit Board** is a visual 2.5D structure with an anchor (`OBJ-014`) and a set of **sockets** placed on a 6-column × 4-row logical layout grid. Layout `col`/`row` values are for presentation and validation bounds only; sockets are discrete and one piece occupies exactly one socket, so two pieces can never overlap by construction.
- A socket has: `id`, `family` ∈ {`SQUARE`, `TRIANGLE`, `ROUND`, `IRREGULAR`, `OPEN`, `PATCH`}, `size` ∈ {1, 2}, `rotation` ∈ {`ANY`, 0, 90, 180, 270}, `glyph_rule` ∈ {`ANY`, `NONE`, Story Piece ID}, `required_in` ⊆ {`blueprint`, `newshape`}, and optional `shift_socket` / `heart` flags.
- A piece has: `id`, `family` ∈ {`SQUARE`, `TRIANGLE`, `ROUND`, `IRREGULAR`, `PATCH`}, `size` ∈ {1, 2}, `rotation` ∈ {0, 90, 180, 270}, `glyph` ∈ {`NONE`, Story Piece ID}, `bond` ∈ {`GENERIC`, Story Piece ID}, `can_resize`, `can_split`, `can_combine`, `story` (bool). `PATCH` is a special token available only in the finale sites `LVL-04-03`, `LVL-04-05`, `LVL-04-06` and fits only a `PATCH` socket.
- **Belonging mark (`glyph`)**: the memory glyph of a Story Piece. Generic pieces have `glyph = NONE`. A combined or split piece inherits the `glyph` and `bond` of its source piece(s).
- **Active configuration:** `blueprint` at site start; `newshape` after Design Shift. The active sockets are those whose `required_in` contains the current configuration. A board is complete when **every active required socket holds a valid piece** — no gaps in the plan.
- **Inventory invariant:** at site start, every piece in the site inventory is in the satchel. Every transform or placement preserves the invariant that every physical piece unit is either in the satchel or in exactly one socket; no action creates or destroys a piece. Combined pieces count as one piece; split pieces count as two.

### 3.2 Placement validation matrix

A drop is valid **if and only if all** of the following are true (checked in this order; the first failure gives the refusal message):

| # | Check | Rule | Refusal message key (copy in `screens-and-ui.md`) |
|---|---|---|---|
| 1 | Socket active | Socket's `required_in` contains the current configuration | `hint.err.closed` — "That place is sleeping for now." |
| 2 | Socket empty | Socket has no piece | `hint.err.occupied` — "Something already belongs here." |
| 3 | Size | `piece.size == socket.size` | `hint.err.size` — "This piece needs to be Size I / Size II." |
| 4 | Family | `socket.family == OPEN` (accepts any family except `PATCH`) **or** `piece.family == socket.family` | `hint.err.family` — "This shape has a different home." |
| 5 | Orientation | `socket.rotation == ANY` **or** `piece.rotation == socket.rotation` | `hint.err.rotate` — "Turn the piece to match the notch." |
| 6 | Belonging mark | `glyph_rule == ANY` **or** (`glyph_rule == NONE` and `piece.glyph == NONE`) **or** `piece.glyph == glyph_rule` | `hint.err.mark` — "This piece remembers a different place. Look for its open heart." |

- `OPEN` sockets always use `rotation = ANY` (visual rotation is allowed but never required).
- `PATCH` sockets accept only the `PATCH` token; `OPEN` sockets never accept `PATCH`.
- An invalid drop never removes, consumes, rotates or charges anything: the piece animates back to its satchel card (`ANM-OBJ-009`, `SFX-GP-007`, `DM-007`) and the matching hint-card line appears for 1.8 s.
- **Retrieving a piece:** tapping a placed piece or dragging it back to the satchel returns it to the satchel with its current attributes; this is undoable as one action.

### 3.3 Rotate

- `Rotate` advances a selected satchel piece by 90° clockwise (`rotation = (rotation + 90) mod 360`); counter-clockwise subtracts 90°. Only 0/90/180/270 are legal values.
- Orientation is **enforced** for `TRIANGLE` and `IRREGULAR` sockets with a fixed rotation, and **ignored** for `ANY` sockets and for `SQUARE`/`ROUND` pieces.
- Visual angle convention: Triangle at 0° points up, 90° right, 180° down, 270° left. Irregular at 0° has its shoulder opening top-right, 90° bottom-right, 180° bottom-left, 270° top-left.
- Feedback: 160 ms rotation tween, `ANM-OBJ-004`, `SFX-GP-002`, combo step 1–2.

### 3.4 Resize

- `Size` toggles `size` between 1 (Size I) and 2 (Size II) for `SQUARE`, `TRIANGLE` and `ROUND` pieces when `can_resize = true`.
- `IRREGULAR` pieces always have `size = 1` and `can_resize = false`. Story Pieces marked `can_resize = false` (for example the tiny whole square `SP-02-05`) cannot resize.
- Resize is only available while the piece is in the satchel; resizing an already placed piece requires returning it first. The visual footprint scales 1.0× (Size I) to 2.0× (Size II), with the 256 px sprite swapped for the 384 px Size II sprite.
- Feedback: 180 ms scale-and-puff, `ANM-OBJ-005`, `SFX-GP-003`.

### 3.5 Combine and Split

- **Combine:** valid on two `TRIANGLE` pieces with the **same size**, the **same glyph** and the **same bond**, both with `can_combine = true`. The selected Triangle pairs with the lowest-ID matching Triangle in the satchel. Result: one `SQUARE` of the same size, `rotation = 0`, same `glyph` and `bond`, `can_split = true`, `can_resize` = both inputs' `can_resize`; the two Triangles are removed. Generic + generic → generic Square (`glyph = NONE`); story halves with the same Story Piece bond → Story Square with that glyph. Combining a generic Triangle with a story Triangle is refused.
- **Split:** valid on a `SQUARE` with `can_split = true`. Result: two `TRIANGLE` pieces of the same size, `rotation = 0`, same `glyph` and `bond`, `can_combine = true`, `can_resize` inherited from the Square; the Square is removed. Result IDs are `<pieceId>-a` and `<pieceId>-b`.
- **Whole-only Story Pieces** (`can_split = false`): Split and Combine are disabled; the hint-card reason says "Some pieces stay whole." A Story Piece's memory mark is never lost: splitting and re-combining a Story Piece (where allowed) restores the same glyph.
- **Inverse property:** Combine then Split returns the same family, size, glyph and bond with two Triangles; Split then Combine returns an equivalent Square (new component IDs, same attributes). Piece-unit count is invariant.
- Feedback: 260 ms flash/pop, `ANM-OBJ-006/007`, `SFX-GP-004/005`, `DM-005/006`.

### 3.6 Shape-shift, Patch forms and Shape Gates

| Form ID | Name | Unlock | Visual | Gate / world use | Notes |
|---|---|---|---|---|---|
| `FORM-01` | Blob (neutral) | Start | Round-ish soft blob with amber core | Default walking form; cannot pass gates | No failure; purely neutral |
| `FORM-02` | Square | LVL-01-05 | Compact square body, coral edge | Passes Square passages; weighs down Square Pressure Plates | Heavy landing squash |
| `FORM-03` | Circle | LVL-01-02 | Rolling round body, sun-yellow band | Passes Round tunnels; rolls along Round rails | Slight roll rotation while walking |
| `FORM-04` | Triangle | LVL-01-05 | Wedge body, teal edge | Passes Triangle gaps | Wedge slide animation |
| `FORM-05` | Misfit | LVL-03-02 | Plum irregular L-shape with mismatched eyes | Passes crooked Misfit doors; key narrative form | Cannot resize; celebrates asymmetry |

- Form changes are free, instantaneous and never cause failure. On touch, tap a form chip or the pulsing gate prompt; on keyboard, press the number key or cycle. A locked form is not shown; a gate whose required form is not yet unlocked never blocks a required path before its unlock site.
- A gate (`OBJ-010..013`) passes Patch automatically when Patch is in the matching form and moves into the gate. In a non-matching form, Patch stops at the gate, `ANM-OBJ-009` + `SFX-GP-007` play, and the required form chip pulses (if unlocked) with copy "Shift to Circle to pass." There is no damage, timer or fail.
- Square Pressure Plates (`OBJ-018`) are held down only by `FORM-02`; stepping off releases them safely. No timing puzzles depend on them in launch content except the simple Square gate sequence in `LVL-01-05`.

### 3.7 Design Shift (the twist)

- A Shift site starts in `blueprint` configuration. Its **Shift Socket** (`OBJ-008`, visually an open heart-shaped socket with a soft glow) is active in both configurations and has `family = OPEN`, `glyph_rule = story_piece_id`, `size = 1`. All other blueprint sockets have `glyph_rule = NONE` (or a matching generic rule) so the Story Piece cannot be placed in them.
- When the Story Piece is validly placed into the Shift Socket, after the 180 ms snap the board enters `SYS-011 ShiftTransition`:
  1. Input locks for 700 ms while `ANM-OBJ-011` runs (blueprint lines fold away, new sockets unfold).
  2. Active configuration becomes `newshape`.
  3. Any piece sitting in a socket that is no longer active returns to the satchel with its attributes intact (no loss, no duplication); the Story Piece stays in the Shift Socket.
  4. Newshape-only sockets open with `ANM-OBJ-010` and `SFX-OBJ-004`.
  5. Completion is checked: a Shift site completes only when every active `newshape` socket is filled.
- The Shift action is one undoable step: Undo restores the pre-placement blueprint state, all pieces (including any returned pieces) and the Story Piece in satchel. Reset restores the initial board.
- Because every blueprint socket that is not in `newshape` closes and the Shift Socket itself only accepts the Story Piece (which triggers the shift), **a blueprint configuration cannot complete**. No dead end exists: pieces returned to the satchel can always be re-placed, and Undo/Reset are free.
- Feedback: `ANM-OBJ-011`, `SFX-GP-008`, `SFX-GP-009`, `DM-008`, memory clue copy in the hint card: "The old wall is making room." If a player tries the Story Piece in a closed blueprint socket first, the refusal message is `hint.err.mark`: "This piece remembers a different place. Look for its open heart."

### 3.8 Goal, completion, scores and results

- **Goal:** fill every active required socket on the site's Fit Board with a valid piece. No move limit, no time limit, no fail state.
- **Completion:** after any state change, `IsComplete(state)` is true iff every active socket has a valid piece. The game waits 250 ms (to let the last snap read), locks board input, plays the restoration sequence, then enters `SiteComplete`.
- **Result type:** `STANDARD` for non-shift sites; `NEW_SHAPE` for Shift sites (the New Shape plan completed). There are **no stars, no score, no move count and no time grade**. The Belonging Album page is awarded once per site on first completion; replays do not duplicate it.
- **Story Piece check:** on completion, the site's Story Piece (`story_piece_id`) must be represented by at least one placed piece whose `glyph` equals that ID. The authored sites guarantee this because the Story Piece socket is required; if a future site violates this, the validator rejects the site data.
- **Simultaneous win/lose:** no lose condition exists. Completion has priority over all other checks; if completion occurs on the same state change as a Shift, the Shift resolves first and then completion is checked.
- **Restart/quit:** Reset and Restart are free; leaving mid-site keeps in-memory board state until the app is killed, in which case the site restarts from its initial board and no completed site progress is lost. Pause and backgrounding never lose progress.

### 3.9 State model and transitions

| State ID | State | Entry condition | Exit condition | Notes |
|---|---|---|---|---|
| `SYS-001` | Boot / Loading | App start | Assets + save loaded or safe error | No ads; `SCR-BOOT-01` |
| `SYS-002` | Main Menu | Boot complete | Continue / New Game / Album / Settings | Primary action **Continue** or **Play** |
| `SYS-003` | Chapter Map | Menu / site complete / site preview back | Select site / open Album / pause | `SCR-MAP-01` |
| `SYS-004` | Site Preview | Select unlocked site | **Enter Site** / Back | `SCR-MAP-02`; shows goal, pieces count, story teaser, best result |
| `SYS-005` | Explore | Enter site or return from board | Enter Fit Board / pause | Side-view walking, collect, gates; `SCR-PLAY-01` |
| `SYS-006` | Gate Prompt | Non-matching form at gate | Shift to matching form or walk away | Non-blocking; `OBJ-010..013` |
| `SYS-007` | Fit Board Idle | Enter board | Select piece / hint / pause / complete | `SCR-PLAY-02`; all pieces in satchel at initial state |
| `SYS-008` | Piece Selected | Tap piece card | Drag / transform / another selection / deselect | Action bar enabled per flags |
| `SYS-009` | Piece Dragging | Drag begins | Valid drop → `SYS-007`; invalid drop → `SYS-007` + refusal feedback; cancel → `SYS-007` | One pointer only; first pointer wins |
| `SYS-010` | Transform | Rotate / resize / combine / split action | Animation end (≤ 260 ms) → `SYS-008` or `SYS-007` | Input for same piece debounced 120 ms |
| `SYS-011` | ShiftTransition | Story Piece placed in Shift Socket | 700 ms sequence end → completion check → `SYS-007` or `SYS-012` | Input locked; Undo available after transition |
| `SYS-012` | Site Complete | Completion check true | Restoration + memory beat end (or skip) | Locks board input; no fail branch |
| `SYS-013` | Memory Beat | Site Complete after restoration (first completion) | Continue / Skip | Max 2 lines; saves Album page; `SCR-PLAY-03` |
| `SYS-014` | Pause | Pause/Back from Explore, Board, Map or Beat | Resume / Settings / Restart / Quit to Map | `SCR-SYS-01`; board state preserved |
| `SYS-015` | Error / Save Recovery | Save or asset error | Retry / Continue with backup / safe reset | `SCR-SYS-06`; never exposes raw error codes |

### 3.10 Edge cases

| Edge case | Rule |
|---|---|
| Rapid same-button taps | Rotate/Resize/Combine/Split accept one action per 120 ms; navigation and confirm buttons debounce 300 ms; reward claims/collect are idempotent per piece/site. |
| Drop outside a socket or on an occupied socket | Piece animates back to its satchel card; no state change; optional refusal line. |
| Two-finger drag / multi-touch | First pointer owns the drag; additional pointers ignored until release. |
| App backgrounded during drag | Drag cancels, piece returns to satchel, board state preserved; audio ducks and resumes per `technical-plan.md`. |
| App killed mid-site | Site restarts from its initial board on next launch; all previously completed sites, memories, forms and settings remain saved. |
| Undo after Shift | Restores blueprint configuration and all pieces, including those returned by the Shift. |
| Split a story Square then try to split a whole-only piece | Split disabled; refusal copy "Some pieces stay whole."; no piece change. |
| Combine with extra Triangle that is the Story Piece | Only same glyph + same bond pairs combine; incompatible pair refused with `hint.err.mark`. |
| Zero valid moves | Cannot occur: every site has a canonical replay-valid solution, Reset/Restart are always available, and Undo is unlimited. |
| Board with no story piece placed after completion | Rejected by site validator; runtime flags `story_missing` and refuses completion until fixed (defensive). |
| Storage full | Save shows friendly error and keeps current session alive; retry/continue; test `TC-SAV-005`. |
| No network | Game is 100% offline playable; no network feature exists. |

## 4. Objects, obstacles, collectibles and power-ups

Physics column: `N/A — not a physics game; deterministic socket and state rules apply`. There are no power-ups, boosters, lives, currencies or consumable items.

| Object ID | Name | Category | First level | Behaviour and states | Physics values | Counter-play / resolution | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Loose Piece | Collectible | LVL-01-01 | Idle glow → collected → removed from site → satchel card | N/A — state rules | Walk within range and collect | One per physical piece; cannot be lost or sold | Competence, ownership (Heuristic) | `ANM-OBJ-001/002`, `SFX-GP-001` |
| `OBJ-002` | Story Piece | Collectible (narrative) | LVL-01-01 | Loose → satchel → placed → triggers memory beat on completion; carries `glyph` | N/A — state rules | Must be placed where belonging mark matches (or Shift Socket) | One per site; whole-only flag possible; stored in Album | Relatedness, curiosity (Limited: narrative transportation) | `ANM-VFX-007`, `SFX-OBJ-005`, `DM-009` |
| `OBJ-003` | Square Socket | Board socket | LVL-01-01 | Empty → highlighted → filled → locked while filled | N/A | Match Square family + size + glyph rule | One piece | Competence (Research: self-determination) | `ANM-OBJ-008/009/010`, `SFX-GP-006/007` |
| `OBJ-004` | Triangle Socket | Board socket | LVL-01-04 | Empty → highlighted → filled | N/A | Match Triangle family + size + fixed rotation + glyph rule | One piece | Competence | `ANM-OBJ-008/009`, `SFX-GP-006/007` |
| `OBJ-005` | Round Socket | Board socket | LVL-01-02 | Empty → highlighted → filled | N/A | Match Round family + size + glyph rule | One piece | Competence | `ANM-OBJ-008/009`, `SFX-GP-006/007` |
| `OBJ-006` | Irregular Socket | Board socket | LVL-03-01 | Empty → highlighted → filled | N/A | Match Irregular family Size I + fixed rotation + glyph rule | One piece | Competence, autonomy | `ANM-OBJ-008/009`, `SFX-GP-006/007` |
| `OBJ-007` | Open Socket | Board socket | LVL-02-01 | Empty → highlighted → filled | N/A | Accepts any family (not `PATCH`) at the required size; glyph rule still applies | One piece | Autonomy, surprise | `ANM-OBJ-008/010`, `SFX-GP-006` |
| `OBJ-008` | Shift Socket (Open Heart) | Board socket (narrative) | LVL-01-06 | Dormant glow → highlighted → Story Piece placed → Shift wave → stays filled | N/A | Only the site's Story Piece fits; placement triggers Design Shift | One per Shift site | Curiosity, relatedness, autonomy (Heuristic) | `ANM-OBJ-011`, `SFX-GP-008/009`, `DM-008` |
| `OBJ-009` | Patch Socket (Heart of the Frame) | Board socket (finale) | LVL-04-03 | Empty → highlighted → Patch token placed → finale bloom | N/A | Accepts only the `PATCH` token | One per special site | Relatedness, belonging (Limited) | `ANM-END-003`, `SFX-OBJ-006`, `DM-018` |
| `OBJ-010` | Shape Gate — Round | Gate | LVL-01-02 | Closed → open while `FORM-03` | N/A | Shift to Circle and walk through | No cost; no damage on wrong form | Competence, autonomy | `ANM-CHAR-003`, `SFX-GP-010` |
| `OBJ-011` | Shape Gate — Square | Gate | LVL-01-05 | Closed → open while `FORM-02` | N/A | Shift to Square and walk through | No cost | Competence | `ANM-CHAR-003`, `SFX-GP-010` |
| `OBJ-012` | Shape Gate — Triangle | Gate | LVL-01-05 | Closed → open while `FORM-04` | N/A | Shift to Triangle and walk through | No cost | Competence | `ANM-CHAR-003`, `SFX-GP-010` |
| `OBJ-013` | Shape Gate — Misfit | Gate | LVL-03-02 | Closed → open while `FORM-05` | N/A | Shift to Misfit and walk through | No cost | Autonomy, acceptance | `ANM-CHAR-003`, `SFX-GP-010` |
| `OBJ-014` | Fit Board Anchor | Interactive world object | LVL-01-01 | Idle pulse → enter board | N/A | Tap/press when within 120 px | — | Competence, curiosity | `ANM-CAM-001`, `SFX-UI-004` |
| `OBJ-015` | Living Structure | World state object | LVL-01-01 | Broken/quiet → restoration sequence → restored/active | N/A | Completing the Fit Board restores it | No upkeep | Ownership, relatedness (Heuristic) | `ANM-OBJ-012`, `ANM-AMB-*`, `SFX-GP-011`, `DM-011` |
| `OBJ-016` | Loose-piece Nest | Marker | LVL-01-01 | Idle glow while piece uncollected → off after collect | N/A | — | — | Curiosity | `ANM-OBJ-001` |
| `OBJ-017` | Hint Ghost | UI overlay | LVL-01-01 | Hidden → visible at tier 3 | N/A | Shows canonical next placement | Free | Competence, autonomy | `ANM-UI-002`, `SFX-UI-009` |
| `OBJ-018` | Square Pressure Plate | World trigger | LVL-01-05 | Up → pressed only by `FORM-02` → up on leave | N/A | Shift to Square and stand | — | Competence | `SFX-GP-010` |
| `OBJ-019` | Satchel Tray | UI container | LVL-01-01 | Empty → piece cards → selected card highlights | N/A | Tap/drag a card | Holds all site pieces; no cap | Autonomy | `ANM-UI-002`, `SFX-UI-001` |
| `OBJ-020` | Belonging Album Page | Collection entry | After LVL-01-01 | Locked → unlocked → replayable | N/A | Awarded on site completion | 24 pages; no duplicates | Relatedness, completion | `ANM-UI-008`, `SFX-UI-013` |
| `OBJ-021` | Form Chip | UI control | After LVL-01-02 | Locked/hidden → available → selected | N/A | Tap or number key | No cost | Autonomy | `ANM-CHAR-003`, `SFX-CHAR-001..004` |
| `OBJ-022` | New Shape Blueprint Overlay | Visual state | LVL-01-06 | Hidden → visible during Design Shift | N/A | — | — | Curiosity, surprise | `ANM-OBJ-011` |

## 5. Physics and determinism

- **Physics:** `N/A — not a physics game; deterministic socket and state rules are defined in §3.` No Rigidbody/Physics2D dynamics affect outcomes. Walking and camera motion are kinematic presentation; collisions with gates are simple overlap checks driven by form ID.
- **Deterministic evaluation order:** (1) validate placement against the active socket + piece attributes; (2) if valid, move piece to socket; (3) if the socket is a Shift Socket, apply Design Shift and return displaced pieces in ascending socket-ID order; (4) recompute active sockets; (5) evaluate completion. No random numbers are used in rules. A seeded RNG is used only for cosmetic particle/pitch variation and never affects state.
- **Repeatability:** identical `SiteDefinition` + action list yields identical `BoardState` on every device. Unit test `TC-GP-017` runs 20 action sequences 100 times and compares serialized state; no float tolerances are needed because all rule values are integers/enums.
- **Undo:** before every mutating action the session pushes a deep snapshot of board state (pieces, placed map, configuration, result flags). Undo pops one snapshot. Reset pushes a snapshot then restores initial state. Shift is one snapshot.
- **Soft-lock detection (defensive):** if `IsComplete` is false and no piece in the satchel or board can validly fill any active socket, the runtime logs `board_stuck` (QA only) and shows the hint card's free Reset; the validator rejects any authored site that can reach this state along its canonical solution.
- **Low FPS / resume:** rules are frame-rate independent; input events are queued and applied once; animations are presentation-only and can finish instantly on resume. Backgrounding cancels active drags.

## 6. Tutorial and onboarding

Tutorial is **learn-by-doing**, one new idea at a time, in a safe setting with no timer, no ads and no punishment. All tutorial prompts can be skipped at any time; once `tutorial_complete` is saved, a returning player sees only a one-time "Need a reminder? Open How to Play" toast on the map, and can replay any tutorial from `SCR-SYS-04` (How to Play). Wrong input gets a gentle pulse on the correct control, never a scold.

| TUT ID | Site | Exact short prompt (string key) | Hand / arrow position | One idea taught | Safe practice moment | Exit condition |
|---|---|---|---|---|---|---|
| `TUT-001` | LVL-01-01 | "Walk to the glowing piece with the arrows." | Hand taps bottom-left right arrow | Move Patch | Empty path, no gate | Patch reaches loose piece (within 96 px) |
| `TUT-002` | LVL-01-01 | "Tap Collect. This square wants to go home." | Arrow pulses piece + Collect prompt | Collect a piece | Only one piece, no time limit | Piece enters satchel |
| `TUT-003` | LVL-01-01 | "Tap the Fit Board. Then drag the square into the glowing socket." | Arrow points to board anchor, then hand drags card to socket | Enter board and place | Single socket, any orientation accepted | Board completes, restoration plays |
| `TUT-004` | LVL-01-02 | "This round gap needs a round Patch. Tap the Circle chip." | Circle form chip pulses | Shape-shift to Circle | Round tunnel with no other hazards | Patch passes round tunnel |
| `TUT-005` | LVL-01-02 | "Tap Size to grow the round piece to Size II." | Size button pulses | Resize | Round socket needs Size II; a generic Square fills the second socket | Both sockets filled |
| `TUT-006` | LVL-01-03 | "Two triangles can hold hands. Select one, then tap Combine." | Combine button pulses; paired triangle cards highlight | Combine | Only two matching triangles in satchel | Combined Square exists |
| `TUT-007` | LVL-01-04 | "Tap Split to make two triangles. Tap Rotate to turn the second one." | Split button, then Rotate button pulses | Split and rotate | Two triangle sockets at 0° and 180° | Both sockets filled |
| `TUT-008` | LVL-01-05 | "Square, round, triangle — tap the chip the gate asks for." | Matching form chip pulses at each gate | Cycling unlocked forms | Three gates in sequence with generous spacing | Patch reaches Fit Board |
| `TUT-009` | LVL-01-06 | "This piece remembers a different home. Try the open heart socket." | Shift Socket pulses; Story Piece card glows | Design Shift | No blueprint socket accepts the Story Piece; board reconfigures safely | New Shape board completes |
| `TUT-010` | LVL-02-01 | "An Open socket welcomes any shape that fits its size." | Open socket pulses | Open sockets | One Open socket + two family sockets | Board completes |
| `TUT-011` | LVL-02-05 | "Some pieces stay whole. This tiny square is already home." | Whole-only Story Square card shows a heart lock; Split button disabled | Whole-only Story Pieces | Generic Square can split; Story Square stays intact | Board completes |
| `TUT-012` | LVL-03-01 / 03-02 | "Irregular shapes turn too. And Patch can be a Misfit — try the crooked door." | Rotate button pulses; Misfit chip pulses at crooked gate | Irregular rotation and Misfit form | No-fail gate + one Irregular socket | Patch passes gate and board completes |

**Accessibility variants for every prompt:** larger text at 150%, captions always on, reduced-motion static outline instead of hand bounce, sound-off visual pulse, keyboard equivalent (`1`–`4` form chips, `R` rotate, `C` combine, `T` size, `Enter` focus).

## 7. Hints, undo and assist

- **Hint button** sits in the Fit Board action bar (bottom-right, `OBJ-021` area, ≥ 64 dp) and in Explore only when a gate is locked (opens a gate-specific hint). Free, unlimited, no currency, no rewarded offer.
- **Hint source:** every hint is derived from the site's canonical solution in `data/levels.json`, the same solution the replay validator checks. A hint can never point to an invalid step.
- **Three tiers** (cycle by tapping again; tier resets on site change or after a valid placement):
  1. **Nudge:** highlights the next piece card and family/transform state: "This piece has a place here." No socket revealed.
  2. **Locate:** highlights the target socket and states the required transform: "Turn it once." / "Grow it to Size II." / "Combine it with its other half."
  3. **Show & place:** shows a translucent ghost of the piece in the socket (`ANM-UI-002`) and offers **Place for me**, which performs the canonical placement step (including any transform steps first) and can be Undone. On touch, the hand/arrow shows the drag path (`ANM-TUT-002`).
- **Auto-assist:** after 3 invalid placement attempts or 120 s idle on a Fit Board, the Hint button pulses gently once (`ANM-UI-005`) with a 4 s soft glow; it does not block input, does not open a popup, does not nag and is not repeated more than once every 60 s. The player's choice is recorded only as `hint_used`/`assist_shown` if analytics consent is on.
- **Undo:** unlimited, one action per tap, free; works for place, retrieve, rotate, resize, combine, split, Shift, Reset and "Place for me". Undo never affects progress or Album pages already awarded.
- **Reset/Restart:** free; Reset restores the initial board and is undoable; Restart returns to the site's Explore start (or Fit Board initial state) in ≤ 1.0 s with no confirmation because no completed progress is lost.
- **Paid hints:** none exist.

## 8. Failure and recovery

- There is **no failure state**. An invalid placement, a non-matching gate, a disabled transform or a refused combine are all gentle, reversible events: piece returns, soft wobble plays, refusal line appears, nothing is lost.
- **Near-miss / progress feedback:** truthful only — for example, the hint card may state "2 of 5 places filled" using the actual active socket count. No fake percentage, no "one move short" unless literally true in moves, and no chance-based outcome exists.
- **Recovery from any stuck feeling:** Undo, Reset, Hint and Place for me are always one tap away; Hints never run out; there is no lose screen, interstitial or purchase prompt.
- **Save/asset failure:** `SCR-SYS-06` offers Retry, Continue with backup, or safe restart; completed sites, form unlocks and Album pages are preserved where the backup is readable.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced site | Mastery arc (first learned → practiced → expert) | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Shape Collection | Walk to a loose piece, tap Collect; piece enters satchel once; Story Pieces carry a glyph. | LVL-01-01 | Collect one → collect several and notice marks → plan inventory before placing | Competence, ownership; self-determination (Research) | Risk: collecting feels like busywork → keep segments short (10–20 s), clear glow, immediate trail into satchel |
| `MECH-002` | Explore a Living Site | Side-view walking, NPC/vignette observation, Fit Board entry, story skip/read. | LVL-01-01 | Walk and enter → read gate cues → move fluidly and choose when to read story | Autonomy, curiosity; narrative transportation (Limited) | Risk: walking slows puzzle flow → sites are compact (≤ 1.5 screens); Fit Board is one tap |
| `MECH-003` | Shape Shift & Gates | Five forms; gates accept only matching form; free switch; locked forms hidden until unlock. | LVL-01-02 / 01-05 / 03-02 | Circle gate → cycle three gates → Misfit identity choice in finale | Autonomy, competence; self-determination (Research) | Risk: form chips clutter HUD → max 4 visible chips; gate pulse points to the right one |
| `MECH-004` | Fit Placement | Drag piece to socket; validation order §3.2; invalid returns gently. | LVL-01-01 | Single socket → mixed sockets → belonging marks and Shift Socket | Competence; clear feedback (Research: self-determination) | Risk: refusal feels punishing → piece never lost, soft wobble, one short hint line, no fail sound |
| `MECH-005` | Rotate | 90° steps; orientation enforced for Triangle/Irregular fixed sockets; ignored for `ANY`. | LVL-01-04 | One triangle turn → several oriented sockets → reading orientation at a glance | Competence; flow (Heuristic) | Risk: tiny orientation differences unreadable → notch highlight on socket + dashed guide + rotate preview |
| `MECH-006` | Resize | Toggle Size I ↔ Size II for Square/Triangle/Round; Irregular fixed; `can_resize=false` respected. | LVL-01-02 | One round grow → mixed sizes → planning size before placement | Competence, autonomy | Risk: players forget size → size badge on card and socket, refusal line names the needed size |
| `MECH-007` | Combine / Split | Two matching Triangles ↔ one Square; inherits glyph/bond; whole-only Story Pieces stay whole. | LVL-01-03 / 01-04 | Combine halves → split and rotate → choose transformations to fit a new plan | Competence, creativity; self-determination (Research) | Risk: combine pair selection unclear → button pairs the lowest-ID matching Triangle and highlights both cards before confirming |
| `MECH-008` | Perfect Fit | All active required sockets filled validly; completion → restoration. | LVL-01-01 | Fill one → fill several → orchestrate a full 8-socket plan | Competence, completion; goal gradient (Limited) | Risk: too easy → size/rotation/glyph constraints and Shift layers create readable depth |
| `MECH-009` | Design Shift | Story Piece in Shift Socket reconfigures the board to New Shape; displaced pieces return; no blueprint completion. | LVL-01-06 | See one shift → use shift after partial fill → anticipate new-shape pieces before shifting | Curiosity, autonomy, relatedness; reward prediction error (Research for surprise; Heuristic for meaning) | Risk: feels like a trick or loses work → old sockets fold visibly, pieces fly back to satchel, Undo restores blueprint, hint line explains |
| `MECH-010` | Living Restoration | Completion plays a 3–6 s restoration: structure lights, layers shift palette, ambient loop wakes, memory petal motif appears. | LVL-01-01 | One restoration → chapter accumulations → New Shape Frame finale | Ownership, relatedness, awe; peak-end (Heuristic) | Risk: long unskippable animation → 3–6 s, skippable after first 1.2 s, reduced-motion static card |
| `MECH-011` | Memory Beat & Belonging Album | Two-line skippable memory on completion; saved once to Album; replay any time. | LVL-01-01 | Read one beat → choose to replay → understand Patch through collected memories | Relatedness, curiosity; narrative transportation (Limited) | Risk: text interrupts flow → max 2 short lines, Skip always visible, replay in Album |
| `MECH-012` | Hints & Assist | 3-tier hints from validated solution; free unlimited; gentle assist pulse after 3 invalid attempts or 120 s idle. | LVL-01-01 | Use nudge → use locate → understand solution pattern without hints | Autonomy, competence; scaffolding (Limited) | Risk: hints spoil or nag → tiered reveal, only pulses once per 60 s, never blocks, no purchase |
| `MECH-013` | Undo / Reset / Restart | Unlimited Undo incl. Shift; Reset undoable; Restart ≤ 1.0 s; no fail. | LVL-01-01 | Recover one action → experiment freely → test hypotheses without fear | Autonomy, competence; self-determination (Research) | Risk: players fear irreversible mistakes → always-visible Undo, Reset, no penalties |
| `MECH-014` | Belonging Album | Collection of 24 memory pages and story pieces; partial progress visible from start; replays. | After LVL-01-01 | Unlock first page → browse pages → complete Album and re-read the story | Ownership, completion, relatedness; endowed progress (Limited) | Risk: collection feels like a checklist → each page shows piece art + memory line, no currency or score |

## 10. Prototype acceptance criteria

- [x] Core mechanic can be explained simply and played in the prototype (collect → transform → place → shift).
- [x] Player goal, rules, feedback and consequence are clear (goal = fill active sockets; feedback ≤ 100 ms; consequence = restoration + memory).
- [x] Win/retry/pause/exit paths work where applicable (no fail by design; Undo/Reset/Restart/Pause specified; focus-loss resume specified).
- [x] The one thing that must be fun — making a piece belong and seeing the plan change — is the thing tested first (prototype P1/P2/P3).
- [x] Every mechanic has a Psych Rationale and edge cases recorded.
- [x] No unsupported feature is included only because it is common in the genre (no timers, lives, stars, boosters, shop, ads, daily loop).
- [ ] Prototype gate passes per `references/quality-gates-and-validation.md` — **not yet run** (`HOLD`, OQ-016).

**Compliance note:** this file owns the game's rule matrix, controls, objects, tutorial prompts, hint/assist and state machine. Feedback timings reference `references/game-feel-and-reward.md` and `reward-map.md`; screen IDs reference `screens-and-ui.md`; content instances reference `levels.md`; save/persistence references `technical-plan.md`. All requirements REQ-001..REQ-015, REQ-025 and REQ-029 trace to this file. Prototype build verification remains `HOLD`.
