# Level and Content Design

Owner module: `modules/level-content-design.md`. The content unit is a **restoration site** (`LVL-<CC>-<NN>`). Rules are owned by `mechanics.md`; the machine-readable source of truth is [`data/levels.json`](data/levels.json) (`fitboard-schema/1`), replayed by `tools/verify_levels.py` and `tools/validate_package.py`.

## 1. Structure

- **Launch content:** 4 chapters × 6 restoration sites = **24 sites** (`LVL-01-01`..`LVL-04-06`). Every site has one Story Piece (`SP-XX-XX`), one memory beat (`STB-*`) and one Belonging Album page.
- **Chapters:** `CH-01` The Empty Space (sites 01-01..01-06) · `CH-02` Pieces of Everyone (02-01..02-06) · `CH-03` The Imperfect World (03-01..03-06) · `CH-04` The Final Piece (04-01..04-06).
- **Difficulty tiers (exact):** Tutorial 4 sites · Easy 3 sites · Medium 8 sites · Hard 6 sites · Expert 3 sites.
- **Content types (exact):** `tutorial` 4 · `standard` 11 · `shift` 8 · `finale` 1. There are **no Relax, Daily, Endless, Bonus or timed level types**: every site is no-fail and untimed, and optional challenge modes do not exist. `LVL-04-06` is the single finale/spectacle site.
- **Relief sites:** `LVL-02-05` (lower-pressure emotional site before the Chapter 2 Hard site), `LVL-03-02` (Easy relief after Ledger Hall and Expert approach), `LVL-04-02` (Medium relief after the Stair of Shapes). **New-element cadence:** a new rule or combination appears in every site of Chapters 1–2 and then every 1–2 sites in Chapters 3–4 (see §2 and §5); no site introduces more than one rule family.
- **Standard sample count (DEC-019):** **8 full samples** in §5: LVL-01-01 (Tutorial), LVL-01-03 (Tutorial), LVL-01-06 (Medium Shift), LVL-02-01 (Easy Open), LVL-02-05 (Medium whole-only), LVL-03-03 (Hard Shift), LVL-03-06 (Expert Shift) and LVL-04-06 (Expert Finale). All 24 sites are also fully specified in `data/levels.json` and replayed by the validator.

## 2. Difficulty curve

First-try success and time targets are `ASM` starting values to be validated in Gate 4 and Round 2 playtest (ASM-016, OQ-015). All sites are untimed and no-fail; "limit" is always `N/A — untimed, no fail`. The sawtooth ramps over 2–3 sites, gives a relief site, then introduces a new element.

| Level range | Tier | New element | Target first-try success | Avg. time | Moves / time limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | Tutorial | Move, collect, place | 95 % | 2:00 | N/A — untimed | Curiosity, first snap | Single socket; safe practice; no gates |
| `LVL-01-02` | Tutorial | Circle form gate; Resize | 93 % | 3:00 | N/A | Competence, agency | Second socket is a plain Square; no Open socket yet |
| `LVL-01-03` | Tutorial | Combine two Triangles | 93 % | 3:00 | N/A | Insight ("they make a square") | Only two matching Triangles; combine is the solution |
| `LVL-01-04` | Tutorial | Split a Square; rotate | 90 % | 3:30 | N/A | Insight, flexibility | Split then rotate second Triangle 180° |
| `LVL-01-05` | Easy | Square + Triangle forms; fixed orientation; Size II | 85 % | 4:00 | N/A | Competence | First mixed socket board; gentle ramp |
| `LVL-01-06` | Medium | Design Shift | 75 % | 4:30 | N/A | Surprise, curiosity | First Shift; explicit TUT-009 prompt; chapter closer |
| `LVL-02-01` | Easy | Open socket | 85 % | 3:30 | N/A | Relief, openness | After first shift, an Open socket welcomes any family |
| `LVL-02-02` | Medium | Shift + Size II + rotation | 75 % | 4:30 | N/A | Insight | Tovan's mountain shelter; new-shape sockets need a grown, turned Triangle |
| `LVL-02-03` | Medium | Combine + split in one board | 72 % | 4:30 | N/A | Competence | Two banks, two plans; all four transform verbs in play |
| `LVL-02-04` | Medium | Open sockets + rotation planning | 70 % | 4:30 | N/A | Autonomy | Players choose which family fills Open sockets |
| `LVL-02-05` | Medium | Whole-only Story Piece | 80 % | 4:00 | N/A | Empathy, restraint | Relief/emotional site before the workshop; Split is disabled on the tiny square |
| `LVL-02-06` | Hard | Shift + combine + split + size | 60 % | 5:30 | N/A | Mastery, awe | Chapter 2 climax; 5 new-shape sockets |
| `LVL-03-01` | Medium | Irregular family; 4 orientations | 75 % | 4:00 | N/A | Competence, curiosity | After Hard, a mid ramp; Irregular rotates like a key |
| `LVL-03-02` | Easy | Misfit form gate | 82 % | 3:30 | N/A | Relief, belonging | No shift; teaches Misfit form with a crooked door |
| `LVL-03-03` | Hard | Shift + Irregular + Open | 57 % | 5:30 | N/A | Insight, surprise | Story Irregular fits the Open Heart; two Size II Triangles follow |
| `LVL-03-04` | Medium | Combine + split (Mara's memory) | 68 % | 5:00 | N/A | Relatedness | Familiar transforms in a 5-socket emotional site |
| `LVL-03-05` | Hard | Shift with 5 New Shape sockets | 55 % | 5:30 | N/A | Competence | Village model bends into a new arrangement |
| `LVL-03-06` | Expert | Midpoint reveal; 6-socket Shift | 50 % | 6:30 | N/A | Awe, reframing | Chapter 3 climax; Curator's blueprint revealed |
| `LVL-04-01` | Hard | All four form gates; mixed Size II | 60 % | 5:30 | N/A | Competence | Chapter 4 opening gauntlet; no shift, pure transform mastery |
| `LVL-04-02` | Medium | All-Open board | 65 % | 5:00 | N/A | Relief, autonomy | Any family fits any Open socket of the right size |
| `LVL-04-03` | Hard | Patch Socket token | 57 % | 5:30 | N/A | Anticipation | Patch's Misfit token can be placed like a piece in a PATCH socket |
| `LVL-04-04` | Hard | Shift + combined Size II | 55 % | 6:00 | N/A | Mastery | Combined Square grows to Size II for the new plan |
| `LVL-04-05` | Expert | Shift + 7 sockets + Patch Socket | 48 % | 6:30 | N/A | Mastery, awe | Two-part penultimate test; every verb used |
| `LVL-04-06` | Expert | Finale: every mechanic; Heart Socket | 45 % | 7:00 | N/A | Closure, belonging | 8-socket New Shape plan; Patch fills the Heart Socket; STB-032/033 |

**Chapter pacing:** Chapter 1 = 20–25 min (tutorial + first shift) · Chapter 2 = 26–32 min (settlement stories + Hard shift) · Chapter 3 = 29–35 min (archive, Irregular, midpoint reveal) · Chapter 4 = 34–40 min (ascent, finale) → total 110–130 min for a first playthrough (`ASM`). A session of 10–20 min covers 2–4 sites.

## 3. Content unit specification and data format (`fitboard-schema/1`)

Every site is an object in `data/levels.json` under `sites`. The schema version is `"fitboard-schema/1"`; `version` is `1`.

| Field | Rule |
|---|---|
| `id` | `LVL-<CC>-<NN>`; unique; `CC` = chapter 01–04, `NN` = 01–06; chapter index contiguous. |
| `chapter`, `index` | `CH-01`..`CH-04`; `index` 1..6 unique within chapter. |
| `title`, `place`, `memory_title` | Non-empty localisation keys/strings; displayed on Site Preview and Album. |
| `tier`, `type` | `tier` ∈ {`Tutorial`,`Easy`,`Medium`,`Hard`,`Expert`}; `type` ∈ {`tutorial`,`standard`,`shift`,`finale`}. |
| `story_piece_id`, `story_beat_id` | `SP-<CC>-<NN>` unique; `STB-<NNN>` existing in `narrative.md`; one per site. |
| `new_element` | One teaching idea/combination, non-empty. |
| `gate_forms` | Array of `SQUARE`, `CIRCLE`, `TRIANGLE`, `MISFIT`; all forms must be unlocked at or before this site per `economy.md` §3. |
| `npc`, `music` | Existing `CH-*` or `null`; existing `MUS-*`. |
| `estimated_time_s`, `target_success` | Positive integer seconds; `0 < target_success ≤ 1`; `ASM` until measured. |
| `start_config` | Always `blueprint`. |
| `sockets[]` | Unique `id`; `family` ∈ {`SQUARE`,`TRIANGLE`,`ROUND`,`IRREGULAR`,`OPEN`,`PATCH`}; `size` ∈ {1,2}; `rotation` ∈ {`ANY`,0,90,180,270}; `glyph_rule` ∈ {`ANY`,`NONE`,site story ID}; `required_in` non-empty subset of {`blueprint`,`newshape`}; `col` 0–5, `row` 0–3, unique position per configuration. `shift_socket` must be `OPEN`, `glyph_rule = story_piece_id`, active in both configurations; `heart` only on a `PATCH` socket. |
| `pieces[]` | Unique `id`; `family` ∈ {`SQUARE`,`TRIANGLE`,`ROUND`,`IRREGULAR`,`PATCH`}; `size` ∈ {1,2}; `rotation` ∈ {0,90,180,270}; `glyph` ∈ {`NONE`, site story ID}; `bond` ∈ {`GENERIC`, site story ID}; boolean `can_resize`, `can_split`, `can_combine`, `story`; `whole_only` optional. Irregular is always Size I with `can_resize=false`; `PATCH` token has `patch=true`; at least one piece carries the story glyph; story pieces have `bond == glyph`. |
| `solution[]` | Non-empty ordered list of canonical steps: `rotate` (`piece`,`turns` 0–3), `resize` (`piece`,`size` 1|2), `combine` (`piece`,`with`,`result`), `split` (`piece`,`results` [2]), `place` (`piece`,`socket`). Replays to completion, with the story piece placed, and finishes in `newshape` iff the site is `shift` or `finale`. |

**Validation rules (automated, `TC-DAT-001..004`):** unique IDs; allowed enums; in-bounds positions; no overlapping socket positions in the same configuration; all referenced pieces/sockets exist; every transform obeys the flags; every placement obeys the §3.2 matrix; completion occurs only on the final canonical step; Shift sites end in `newshape`; non-shift sites end in `blueprint`; the finale places the `PATCH` token in the `heart` socket; `story_beat_id` and `music` reference existing IDs; `gate_forms` forms are unlocked by that site. A file with an unknown enum, out-of-bounds socket, missing story glyph, invalid transform or unreachable solution is rejected before build.

**Hint derivation:** the canonical `solution[]` is the single source for all three hint tiers. For the next unexecuted step: tier 1 names the piece (and its raw attributes); tier 2 names the socket and transform; tier 3 shows the ghost placement and "Place for me" applies the step. Because the replay validator executes the same steps, hints cannot disagree with a valid solution (`TC-DAT-002`, `TC-GP-014`).

## 4. All 24 sites (summary)

| ID | Title | Place | Tier | Type | First-try target | Time | New element |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | The First Loose Piece | The Empty Space — Broken Doorstep | Tutorial | tutorial | 95% | 2:00 | Move, collect, place |
| `LVL-01-02` | A Round Door | The Empty Space — Round Garden Wall | Tutorial | tutorial | 93% | 3:00 | Circle form gate; Resize Size I to Size II |
| `LVL-01-03` | Two Halves | The Empty Space — Split Archway | Tutorial | tutorial | 93% | 3:00 | Combine two matching Triangles |
| `LVL-01-04` | The Split Square | The Empty Space — Roofless Chapel | Tutorial | tutorial | 90% | 3:30 | Split a Square; rotate a Triangle |
| `LVL-01-05` | Patch's Own Shape | The Empty Space — Three-Way Crossing | Easy | standard | 85% | 4:00 | Square and Triangle forms; fixed orientation sockets |
| `LVL-01-06` | The House That Left a Space | The Empty Space — House with an Open Heart | Medium | shift | 75% | 4:30 | Design Shift |
| `LVL-02-01` | Mara's Missing Turn | Lantern Hollow — Mara's Round Workshop | Easy | standard | 85% | 3:30 | Open socket |
| `LVL-02-02` | The Mountain's Missing Corner | Stonebrow — Mountain Shelter | Medium | shift | 75% | 4:30 | Design Shift with Size II and rotation |
| `LVL-02-03` | The Bridge of Two Banks | Stonebrow — River Bridge | Medium | standard | 72% | 4:30 | Combine and split in one board |
| `LVL-02-04` | A Roof for the Rain | Lantern Hollow — Rain Hall | Medium | standard | 70% | 4:30 | Open sockets with rotation planning |
| `LVL-02-05` | The Family's Last Square | Lantern Hollow — The Little House | Medium | standard | 80% | 4:00 | Whole-only Story Piece |
| `LVL-02-06` | The Lantern Workshop | Lantern Hollow — Great Lantern Workshop | Hard | shift | 60% | 5:30 | Design Shift with combine, split and size |
| `LVL-03-01` | The Rejection Ledger | The Quiet Archive — Ledger Hall | Medium | standard | 75% | 4:00 | Irregular family; four orientations |
| `LVL-03-02` | The Crooked Door | The Quiet Archive — Crooked Passage | Easy | standard | 82% | 3:30 | Misfit form gate; relief after Ledger Hall |
| `LVL-03-03` | The Wall That Wouldn't Flex | The Quiet Archive — The Rigid Wall | Hard | shift | 57% | 5:30 | Design Shift with Irregular and Open sockets |
| `LVL-03-04` | The Round That Remembered | The Quiet Archive — Memory Workshop | Medium | standard | 68% | 5:00 | Mara's memory; combine and split |
| `LVL-03-05` | The Village That Bent | The Quiet Archive — Bent Village Model | Hard | shift | 55% | 5:30 | Design Shift with five New Shape sockets |
| `LVL-03-06` | The Curator's Blueprint | The Quiet Archive — The First Blueprint | Expert | shift | 50% | 6:30 | Midpoint reveal; six-socket New Shape plan |
| `LVL-04-01` | The Stair of Shapes | The Great Frame — Stair of Shapes | Hard | standard | 60% | 5:30 | All four form gates; mixed Size II board |
| `LVL-04-02` | The Frame's Open Heart | The Great Frame — Open Gallery | Medium | standard | 65% | 5:00 | All-Open board; relief after Stair |
| `LVL-04-03` | The Shape Patch Chose | The Great Frame — Mirror Landing | Hard | standard | 57% | 5:30 | Patch Socket token |
| `LVL-04-04` | The Keeper's Last Fit | The Great Frame — Keeper's Gallery | Hard | shift | 55% | 6:00 | Design Shift with combined Size II |
| `LVL-04-05` | The Frame Remembers | The Great Frame — Memory Core | Expert | shift | 48% | 6:30 | Design Shift with seven New Shape sockets and Patch Socket |
| `LVL-04-06` | The Shape of Home | The Great Frame — Heart of the Frame | Expert | finale | 45% | 7:00 | Every mechanic; Patch fills the Heart Socket; New Shape finale |

## 5. Full sample sites (8)

Each sample matches `data/levels.json` exactly. "Limits" is always `N/A — no timer, no move limit, no fail`. The canonical solution is replayed by `tools/verify_levels.py`.

### 5.1 `LVL-01-01` — The First Loose Piece (Tutorial, tutorial)

- **Goal:** collect one Square Story Piece and place it in the only socket.
- **Place / story:** The Empty Space — Broken Doorstep; Story Piece `SP-01-01`; memory beat `STB-003` "The First Tile"; no gate, no NPC; music `MUS-003`; target 95% first-try, 2:00.
- **Sockets:** `S1` — Square, Size I, rotation ANY, glyph rule ANY, blueprint, col 2 row 2.
- **Pieces:** `P1` — Square Size I, rot 0, glyph/bond `SP-01-01`, story, cannot resize/split/combine.
- **Intended solution:** `place P1 → S1`.
- **Hint tiers:** 1 = highlight Square card; 2 = highlight `S1`; 3 = ghost Square in `S1` + Place for me.
- **Teaching purpose / Psych rationale:** teach move → collect → enter board → place; immediate snap and restoration give competence and ownership (Research: self-determination; Heuristic: feedback clarity). **Result:** `STANDARD`.
- **Boundary/QA notes:** 1 socket, 1 piece; no invalid orientation is possible; this is the first prototype site (P1).

### 5.2 `LVL-01-03` — Two Halves (Tutorial, tutorial)

- **Goal:** combine two Story Triangles into one Story Square and place it.
- **Place / story:** The Empty Space — Split Archway; `SP-01-03`; `STB-005` "Two Halves"; no gate; music `MUS-003`; target 93%, 3:00.
- **Sockets:** `S1` — Square Size I, ANY, glyph `SP-01-03`, blueprint, col 2 row 2.
- **Pieces:** `P1`, `P2` — Triangle Size I, rot 0, glyph/bond `SP-01-03`, story, can combine, cannot resize/split.
- **Intended solution:** `combine P1 + P2 → C1`; `place C1 → S1`.
- **Hint tiers:** 1 = highlight Triangle card; 2 = highlight the matching Triangle + Combine; 3 = ghost combined Square in `S1` + Place for me.
- **Teaching purpose / Psych rationale:** the "aha" that two halves become a belonging whole; competence + relatedness (Limited: narrative transportation). **Result:** `STANDARD`.
- **Boundary/QA notes:** combining the two halves yields a Square with glyph `SP-01-03`; no other socket accepts a Triangle; this is prototype site P2.

### 5.3 `LVL-01-06` — The House That Left a Space (Medium, shift)

- **Goal:** place the Story Square in the Shift Socket; the board reconfigures to its New Shape plan; fill the three New Shape sockets.
- **Place / story:** The Empty Space — House with an Open Heart; `SP-01-06`; `STB-008`; no gate; `MUS-003`; target 75%, 4:30.
- **Sockets:** `S1` Square I ANY NONE (blueprint only, 0,2); `S2` Triangle I rot 0 NONE (blueprint only, 1,2); `S3` Triangle I rot 180 NONE (blueprint only, 2,2); `S4` Open I ANY glyph `SP-01-06`, **shift socket**, both configs, (3,1); `S5` Square I ANY NONE (newshape only, 1,2); `S6` Triangle I rot 90 NONE (newshape only, 2,2).
- **Pieces:** `P1` Square I Story `SP-01-06`; `P2` Square I generic; `P3` Triangle I generic rot 0.
- **Intended solution:** `place P1 → S4` (triggers Shift; blueprint-only `S1`–`S3` close; any pieces there return to satchel); `place P2 → S5`; `rotate P3 90°`; `place P3 → S6`.
- **Hint tiers (after shift):** 1 = highlight `P2`; 2 = highlight `S5`; 3 = ghost placement; then `P3` + Rotate + `S6`.
- **Teaching purpose / Psych rationale:** first Design Shift — the Story Piece literally changes the plan; surprise + autonomy + relatedness (Research: reward prediction error; Heuristic: narrative transportation). **Result:** `NEW_SHAPE`.
- **Boundary/QA notes:** blueprint cannot complete (4 blueprint sockets, only 3 pieces, and the Story Piece cannot fill `S1`–`S3`); pieces pre-placed on `S2`/`S3` return intact; Undo restores blueprint; this is prototype site P3.

### 5.4 `LVL-02-01` — Mara's Missing Turn (Easy, standard)

- **Goal:** fill two round sockets (one Story, one generic Size II) and one Open socket.
- **Place / story:** Lantern Hollow — Mara's Round Workshop; `SP-02-01`; `STB-011` "Mara's Missing Turn"; NPC `CH-03` Mara; `MUS-005`; target 85%, 3:30.
- **Sockets:** `S1` Round II ANY glyph `SP-02-01` (1,2); `S2` Open I ANY glyph ANY (2,2); `S3` Round II ANY NONE (4,2).
- **Pieces:** `P1` Round I Story `SP-02-01` can resize; `P2` Square I generic; `P3` Round I generic can resize.
- **Intended solution:** `resize P1 → II`; `place P1 → S1`; `place P2 → S2`; `resize P3 → II`; `place P3 → S3`.
- **Hint tiers:** 1 = `P1`; 2 = `S1` + "Grow to Size II"; 3 = ghost; then `P2 → S2`, `P3 → S3` after resize.
- **Teaching purpose / Psych rationale:** Open socket welcomes any family of the matching size; story piece has a belonging mark; competence + curiosity (Research: self-determination). **Result:** `STANDARD`.
- **Boundary/QA notes:** `P2` could also go to `S2` before `S1`; completion requires all three; `P1`/`P3` must be Size II for their sockets.

### 5.5 `LVL-02-05` — The Family's Last Square (Medium, standard)

- **Goal:** keep the tiny Story Square whole; split a generic Square into two Triangles and rotate them into the two Triangle sockets.
- **Place / story:** Lantern Hollow — The Little House; `SP-02-05`; `STB-015` "The Family's Last Square"; NPC `CH-03`; `MUS-005`; target 80%, 4:00.
- **Sockets:** `S1` Square I ANY glyph `SP-02-05` (0,2); `S2` Triangle I rot 180 NONE (1,2); `S3` Triangle I rot 270 NONE (2,2).
- **Pieces:** `P1` Square I Story `SP-02-05`, **whole_only** (`can_resize=false`, `can_split=false`, `can_combine=false`); `P2` Square I generic, can split.
- **Intended solution:** `split P2 → T1,T2`; `rotate T1 180°`; `rotate T2 270°`; `place T1 → S2`; `place T2 → S3`; `place P1 → S1`.
- **Hint tiers:** 1 = highlight generic Square `P2`; 2 = highlight Split, then Rotate; 3 = ghost `T1` in `S2`; then `P1 → S1`.
- **Teaching purpose / Psych rationale:** whole-only Story Pieces cannot split; respect for a piece's history creates empathy and restraint (Limited: narrative transportation; Heuristic: autonomy). **Result:** `STANDARD`.
- **Boundary/QA notes:** Split disabled when `P1` selected, with reason "Some pieces stay whole."; generic Square must be split first; both rotated Triangles are required.

### 5.6 `LVL-03-03` — The Wall That Wouldn't Flex (Hard, shift)

- **Goal:** place the Story Irregular in the Open Shift Socket; the wall bends into a New Shape plan with an Open socket and two Size II Triangles.
- **Place / story:** The Quiet Archive — The Rigid Wall; `SP-03-03`; `STB-021`; NPC `CH-05` Nix; `MUS-006`; target 57%, 5:30.
- **Sockets:** blueprint-only `S1` Square I NONE (0,2); `S2` Triangle I rot 0 NONE (1,2); `S3` Triangle I rot 180 NONE (2,2); both `S4` Open I ANY glyph `SP-03-03` **shift** (3,1); newshape-only `S5` Open I ANY NONE (0,2); `S6` Triangle II rot 90 NONE (1,2); `S7` Triangle II rot 270 NONE (2,2).
- **Pieces:** `P1` Irregular I Story `SP-03-03` (fixed size); `P2` Square I generic; `P3` Triangle I generic can resize; `P4` Triangle I generic can resize.
- **Intended solution:** `place P1 → S4`; `place P2 → S5`; `resize P3 → II`; `rotate P3 90°`; `place P3 → S6`; `resize P4 → II`; `rotate P4 270°`; `place P4 → S7`.
- **Hint tiers:** 1 = `P1`; 2 = `S4`; 3 = ghost; then `P2 → S5`; then `P3`/`P4` resize+rotate.
- **Teaching purpose / Psych rationale:** an irregular, once-rejected piece is the key that changes the rigid wall; autonomy + relatedness + insight (Research: self-determination; Heuristic: narrative transportation). **Result:** `NEW_SHAPE`.
- **Boundary/QA notes:** blueprint cannot complete; `P2` fits the new Open socket because family is Open; both Triangles must be Size II and oriented 90°/270°.

### 5.7 `LVL-03-06` — The Curator's Blueprint (Expert, shift)

- **Goal:** shift the six-socket New Shape plan: one Size II Round, one combined Square, two rotated Triangles, one rotated Irregular; Story Round occupies the Open Heart.
- **Place / story:** The Quiet Archive — The First Blueprint; `SP-03-06`; `STB-024` (midpoint reveal); NPC `CH-06` Curator; `MUS-006`; target 50%, 6:30.
- **Sockets:** blueprint-only `S1` Round I NONE (0,2); `S2` Triangle I rot 0 NONE (1,2); `S3` Triangle I rot 180 NONE (2,2); `S5` Square I NONE (4,2); both `S4` Open I ANY glyph `SP-03-06` **shift** (3,1); newshape-only `S6` Round II NONE (0,2); `S7` Square I NONE (1,2); `S8` Triangle I rot 90 NONE (2,2); `S9` Triangle I rot 270 NONE (3,2); `S10` Irregular I rot 180 NONE (4,2).
- **Pieces:** `P1` Round I Story `SP-03-06`; `P2` Square I generic can split; `P3`,`P4` Triangle I generic can combine; `P5` Irregular I generic; `P6` Round I generic can resize.
- **Intended solution:** `place P1 → S4`; `resize P6 → II`; `place P6 → S6`; `split P2 → T1,T2`; `rotate T1 90°`; `rotate T2 270°`; `place T1 → S8`; `place T2 → S9`; `combine P3 + P4 → C1`; `place C1 → S7`; `rotate P5 180°`; `place P5 → S10`.
- **Hint tiers:** progress through `P1 → S4`; `P6` + Size II → `S6`; `P2` Split → `S8`/`S9`; `P3+P4` Combine → `S7`; `P5` Rotate ×2 → `S10`. Tier 1 names the piece; tier 2 names socket and transform; tier 3 ghost/place.
- **Teaching purpose / Psych rationale:** midpoint reveal — the "perfect" first blueprint had no room for Irregular pieces; players use every transform to build a different, better plan (autonomy + curiosity + relatedness; Heuristic: narrative transportation). **Result:** `NEW_SHAPE`.
- **Boundary/QA notes:** 12 canonical steps; blueprint cannot complete; the combined Square uses `P3+P4`; the Irregular rotates 180°; this is the longest Chapter 3 sample.

### 5.8 `LVL-04-06` — The Shape of Home (Expert, finale)

- **Goal:** trigger Design Shift with the Story Square, complete the eight-socket New Shape plan using rotate, resize, combine and split, and place the Patch token in the Heart Socket (`S12`).
- **Place / story:** The Great Frame — Heart of the Frame; `SP-04-06`; `STB-032` "The Shape of Home" (+ epilogue `STB-033`); NPC `CH-06` Curator; `MUS-007`; target 45%, 7:00.
- **Sockets:** blueprint-only `S1` Square I NONE (0,2); `S2` Round I NONE (1,2); `S3` Triangle I rot 0 NONE (2,2); `S5` Irregular I rot 270 NONE (4,2). Both `S4` Open I ANY glyph `SP-04-06` **shift socket** (3,1). Newshape-only `S6` Round II NONE (0,2); `S7` Square I NONE (1,2); `S8` Triangle I rot 90 NONE (2,2); `S9` Triangle II rot 270 NONE (3,2); `S10` Triangle II rot 180 NONE (4,2); `S11` Irregular I rot 90 NONE (5,2); `S12` **PATCH Heart Socket** I ANY ANY (3,0).
- **Pieces:** `P1` Square I Story `SP-04-06`; `P2` Round I generic can resize; `P3`,`P4` Triangle I generic can combine; `P5` Square I generic can split and has `can_resize=true`; `P6` Irregular I generic; `P7` Triangle I generic can resize; `P8` **PATCH** token (Patch in Misfit form).
- **Intended solution (17 steps):** `place P1 → S4` [Shift]; `resize P2 → II`; `place P2 → S6`; `combine P3+P4 → C1`; `place C1 → S7`; `split P5 → T1,T2`; `resize T2 → II`; `rotate T2 270°`; `rotate T1 90°`; `place T1 → S8`; `place T2 → S9`; `resize P7 → II`; `rotate P7 180°`; `place P7 → S10`; `rotate P6 90°`; `place P6 → S11`; `place P8 → S12`.
- **Hint tiers:** step-by-step from the canonical solution: tier 1 names the next piece card; tier 2 names the socket + transform (e.g. "Split the square, then grow the second triangle to Size II."); tier 3 ghost/Place for me. The final hint on `P8` says "Patch does not need a different shape. The Heart Socket is open to Misfit." and places the Patch token only on confirmation.
- **Teaching purpose / Psych rationale:** the finale uses every mechanic and makes the belonging theme mechanical: the last piece is Patch as Misfit, and the Frame holds him without reshaping him. Closure, relatedness and ownership (Limited: narrative transportation; Heuristic: peak-end). **Result:** `NEW_SHAPE` (finale; triggers `STB-032`, epilogue `STB-033`, `DM-018`).
- **Boundary/QA notes:** 8 active New Shape sockets; `P5` must have `can_resize=true` for its split Triangle to grow; `P8` fits only the PATCH socket; the Heart Socket is empty until the last canonical steps; blueprint cannot complete; this is the worst-case site for performance/profiling (`TC-PRF-*`).

## 6. Content pipeline

- **Authoring:** sites are authored in `data/levels.json` (or a designer-friendly editor that exports the same JSON) using a reusable template: 1–8 sockets, 1–8 pieces, a Shift Socket when relevant, and a canonical solution list. The content grammar is: *read the structure → choose pieces → apply listed transforms → place into valid sockets → trigger shift if applicable → verify completion*.
- **Automated validation before build:** `tools/verify_levels.py` validates schema, bounds, IDs, transform flags, placement matrix, story-piece placement, Shift end state and finale PATCH placement by replaying every canonical solution (`TC-DAT-001..003`). Any failure blocks the build (`GAME-CONTENT-01` / `GAME-SOLUTION-01`).
- **Hint validation:** hint tiers are generated from the same canonical `solution[]`; `TC-DAT-002` asserts that following tier-3 hints to the end transforms the initial state to the canonical completed state.
- **Human play check:** each new site is played on a phone-class device and desktop by someone who did not author it; acceptance = goal understood without prompting, time within ±40% of `estimated_time_s`, no accidental invalid dead end, hint copy matches the actual next step.
- **Rejection criteria:** unsolvable; ambiguous active socket set; canonical solution completes early; story piece not placed; Shift site ends in blueprint; a transform not allowed by flags; hint step differs from solution; time > 1.5× target after two tuning passes; duplicate teaching idea; any paid-hint/purchase requirement.
- **Production rate estimate:** 3 sites per week for a designer + programmer pair after the template and validator exist (`ASM`; RSK-006). At that rate 24 sites take ~8 weeks; this is the content-critical path in `release-legal.md` §2.
- **Versioning and rollback:** `schema` and `version` fields; site data bundled with build; content updates are additive (`v2` schema migration owned by `GAME-CONTENT-01`); a bad site package can be disabled by a local content flag (no remote kill switch exists in the premium offline build) and rolled back in the next build; save data stores completion by stable site ID, never array index.
- **Quality bar for release:** 100% of 24 sites pass `verify_levels.py`; 8 samples match `levels.md` §5; 5-player prototype passes Gate 4; Round 2 playtest meets the `ASM` time/success bands or records a tuning decision (`OQ-015`).

## 7. Post-launch content

Premium offline pack (ASM-003); no live ops, events, daily puzzles or paid content are planned. If the game meets its satisfaction and completion goals, the following optional free updates may be scoped (each needs new requirements, data and tests):

| Update | New content | New mechanic/object | Window (`ASM`) | Target outcome | Go/no-go rule |
|---|---|---|---|---|---|
| Update 1 — "Lost & Found" | 3 extra sites in a Lamplight Attic epilogue chapter | Whole-only Round Story Piece + Open Shift | 6–8 weeks after launch | Returning players replay and complete the new sites; store rating stays ≥ 4.2 (`ASM`) | Go only if bug backlog has zero P0/P1 and Update 1 data passes validator |
| Update 2 — "The Mender's Garden" | 3 extra sites in a garden chapter | Two-sided sockets (must be filled from both sides) | 12–16 weeks after launch | New transform idea; positive sentiment on surprise | Go only if Update 1 completion is ≥ 40% of players who started it (`ASM`) |
| Update 3 — "Shapes of Home" artbook | Album extra pages and sketches, no new puzzles | None (cosmetic/story only) | Optional, after Update 2 | Thank-you content for completionists | Go only if cost is covered by existing art budget; no paid-only progress |

## 8. Level acceptance criteria

- [x] Every site has an ID, tier, type, intended solution, Story Piece and memory beat (`data/levels.json`).
- [x] Every launch site passes automated schema validation and canonical replay (`tools/verify_levels.py`: 24/24 PASS, 9 shift/finale).
- [x] The 8 Standard sample sites are specified in full in §5 and match the data.
- [x] Every hint tier derives from the same canonical solution used by the validator.
- [x] Difficulty curve shows sawtooth ramps and relief sites; first-try targets are `ASM`.
- [x] No site requires a paid hint or purchase.
- [x] Relax/fail states do not exist; every site is no-fail and untimed.
- [ ] Every site's target duration is validated in playtest within tolerance — **HOLD until Gate 4 / Round 2** (OQ-015/OQ-016).
- [x] All 24 content units are checked for solvability and broken data at design/data level.

**Compliance note:** this file owns the content structure, difficulty curve, `fitboard-schema/1`, site inventory and 8 full samples. It defers rule semantics to `mechanics.md`, narrative beats to `narrative.md`, form unlocks to `economy.md`, and assets to `art-assets.md`. Data-level validation evidence is `tools/verify_levels.py` PASS (24 sites); device/playtest verification remains `HOLD`.
