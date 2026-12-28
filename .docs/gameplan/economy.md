# Progression and Economy

Owner module: `modules/progression-and-economy.md`. This game has **no currency, shop, upgrades or priced resources**; this file is the simpler progression plan for the meaningful unlocks that do exist (DEC-013). Content instances are owned by `levels.md`; narrative beats by `narrative.md`; save mechanics by `technical-plan.md`.

## 1. Progression goals and player choices

- **Goals:** complete each restoration site, restore each chapter, recover all 24 Story Pieces and Belonging Album pages, unlock Patch's five forms, and reach the Heart of the Great Frame.
- **Player choices that matter:** where to spend attention (read or skip a memory; replay an Album page); which unlocked form to travel in; which valid piece fills an Open socket; when to use a hint or Undo; when to stop. There are **no purchase choices, no consumable choices and no timed choices**.
- **No currencies:** `CURRENCY TABLE: N/A — no currency, resource, shop, booster, energy, lives or upgrade exists.` Nothing is bought, sold, earned as a quantity, capped or spent. Progress is boolean/enumerative and owned by `GAME-PROGRESSION-01`.

## 2. Whole-game progression plan

Every site completion awards exactly: 1 site completion, 1 Story Piece memory beat (first completion only), 1 Belonging Album page (first completion only), and the site's chapter-world restoration. There are no repeat rewards, no grind and no random drops.

| Chapter | Sites | Story Pieces / Album pages | Forms unlocked in chapter | Currency earned / spent | End balance | Expected sessions (`ASM`) | Expected first-play time (`ASM`) |
|---|---|---|---|---|---|---|---|
| CH-01 The Empty Space | 6 | 6 (`SP-01-01`..`SP-01-06`) | Circle (at 01-02); Square + Triangle (at 01-05) | 0 / 0 | 0 | 2 | 20–25 min |
| CH-02 Pieces of Everyone | 6 | 6 (`SP-02-01`..`SP-02-06`) | None (uses existing forms) | 0 / 0 | 0 | 2 | 26–32 min |
| CH-03 The Imperfect World | 6 | 6 (`SP-03-01`..`SP-03-06`) | Misfit (at 03-02) | 0 / 0 | 0 | 2–3 | 29–35 min |
| CH-04 The Final Piece | 6 | 6 (`SP-04-01`..`SP-04-06`) | None (Patch token available at 04-03, 04-05, 04-06) | 0 / 0 | 0 | 2–3 | 34–40 min |
| **Total** | **24** | **24** | **4 unlock events (5 forms incl. start Blob)** | **0 / 0** | **0** | **8–10** | **110–130 min** |

**Per-site cumulative table (whole launch game):**

| Site | Progress reward on first completion | Album cumulative | Forms available after | Expected session |
|---|---|---|---|---|
| `LVL-01-01` | Site complete · Album page `SP-01-01` · memory `STB-003` | 1/24 | Blob | 1 |
| `LVL-01-02` | Site complete · page `SP-01-02` · Circle form | 2/24 | Blob, Circle | 1 |
| `LVL-01-03` | Site complete · page `SP-01-03` | 3/24 | Blob, Circle | 1 |
| `LVL-01-04` | Site complete · page `SP-01-04` | 4/24 | Blob, Circle | 1 |
| `LVL-01-05` | Site complete · page `SP-01-05` · Square + Triangle forms | 5/24 | Blob, Circle, Square, Triangle | 2 |
| `LVL-01-06` | Site complete (NEW_SHAPE) · page `SP-01-06` · CH-02 opens after `STB-009` | 6/24 | + Misfit locked | 2 |
| `LVL-02-01` | Site complete · page `SP-02-01` | 7/24 | same | 3 |
| `LVL-02-02` | Site complete (NEW_SHAPE) · page `SP-02-02` | 8/24 | same | 3 |
| `LVL-02-03` | Site complete · page `SP-02-03` | 9/24 | same | 3 |
| `LVL-02-04` | Site complete · page `SP-02-04` | 10/24 | same | 4 |
| `LVL-02-05` | Site complete · page `SP-02-05` | 11/24 | same | 4 |
| `LVL-02-06` | Site complete (NEW_SHAPE) · page `SP-02-06` · CH-03 opens after `STB-017` | 12/24 | same | 4 |
| `LVL-03-01` | Site complete · page `SP-03-01` | 13/24 | same | 5 |
| `LVL-03-02` | Site complete · page `SP-03-02` · Misfit form | 14/24 | Blob, Circle, Square, Triangle, Misfit | 5 |
| `LVL-03-03` | Site complete (NEW_SHAPE) · page `SP-03-03` | 15/24 | all 5 forms | 5 |
| `LVL-03-04` | Site complete · page `SP-03-04` | 16/24 | all 5 forms | 6 |
| `LVL-03-05` | Site complete (NEW_SHAPE) · page `SP-03-05` | 17/24 | all 5 forms | 6 |
| `LVL-03-06` | Site complete (NEW_SHAPE) · page `SP-03-06` · CH-04 opens after `STB-025` | 18/24 | all 5 forms | 6 |
| `LVL-04-01` | Site complete · page `SP-04-01` | 19/24 | all 5 forms | 7 |
| `LVL-04-02` | Site complete · page `SP-04-02` | 20/24 | all 5 forms | 7 |
| `LVL-04-03` | Site complete · page `SP-04-03` · Patch token appears in satchel for this site | 21/24 | all 5 forms | 7 |
| `LVL-04-04` | Site complete (NEW_SHAPE) · page `SP-04-04` | 22/24 | all 5 forms | 8 |
| `LVL-04-05` | Site complete (NEW_SHAPE) · page `SP-04-05` | 23/24 | all 5 forms | 8 |
| `LVL-04-06` | Finale complete (NEW_SHAPE) · page `SP-04-06` · epilogue `STB-033` · Credits / Album completion | 24/24 | all 5 forms | 8–10 |

**Pacing checks:** no forced grind (each site awards its own page once); no soft lock (Reset/Restart/hints free; no currency); no negative balance (no currency); no dead end (chapter unlocks depend only on site completion); no random rewards; no time gates. **Free-player completion:** under the premium model (ASM-003) there is no paid tier and no purchase in the build; the whole game is completable in one purchase/offline session path (`REQ-024`, `TC-PRG-005`).

**Endowed progress / visible next reward:** the Belonging Album shows **0/24 pages with 24 silhouettes** from the start (partial progress visible before any play); the map shows the next locked site and chapter; each chapter closes with a restored map view and a gentle next-chapter preview. There is no fake progress, no "almost there" pressure and no purchasable shortcut.

## 3. Unlock schedule

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact level or currency cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-001` | `FORM-03` Circle | Complete `LVL-01-01`; tutorial prompt at `LVL-01-02` start | Free; no currency | Gate prompt shows a locked Circle silhouette if approached without it; `TUT-004` introduces it on arrival | Competence, curiosity |
| `UNL-002` | `FORM-02` Square | Complete `LVL-01-04`; tutorial prompt at `LVL-01-05` start | Free | Next-site preview teases "A new way to walk"; chip appears with glow | Competence, ownership |
| `UNL-003` | `FORM-04` Triangle | Complete `LVL-01-04`; tutorial prompt at `LVL-01-05` start | Free | Same preview as UNL-002; both chips appear together | Competence |
| `UNL-004` | `FORM-05` Misfit | Complete `LVL-03-01`; tutorial prompt at `LVL-03-02` start | Free | Crooked door visible in 03-02 explore; chip appears with Nix's line | Autonomy, acceptance |
| `UNL-005` | Chapter 2 — Pieces of Everyone | Complete all 6 CH-01 sites and view `STB-009` | Free | Locked chapter card shows 6/6 sites needed and a tiny Lantern Hollow vignette | Relatedness, curiosity |
| `UNL-006` | Chapter 3 — The Imperfect World | Complete all 6 CH-02 sites and view `STB-017` | Free | Locked chapter card shows 6/6 and a paper-bird archive vignette | Mystery |
| `UNL-007` | Chapter 4 — The Final Piece | Complete all 6 CH-03 sites and view `STB-025` | Free | Locked chapter card shows 6/6 and the Heart Socket silhouette | Anticipation, resolve |
| `UNL-008` | Patch token in finale sites | Enter `LVL-04-03`, `LVL-04-05`, `LVL-04-06` | Free (special satchel card appears only in these boards) | Site Preview shows a small Patch token icon beside the piece count | Anticipation, belonging |
| `UNL-009` | Site N+1 within a chapter | Complete site N | Free | Next node on the map opens; current node shows restoration flourish | Completion |
| `UNL-010` | Belonging Album pages | Complete the corresponding site (first time) | Free | Locked page shows a piece silhouette and "Memory waits here" | Ownership, completion |
| `UNL-011` | Epilogue `STB-033` + Credits | Complete `LVL-04-06` | Free | Finale preview promises "The Heart is open" | Closure |
| `UNL-012` | How to Play / Tutorial replay | Available from start (tutorial completion not required) | Free | Visible in Settings/Help | Autonomy |
| `UNL-013` | Album replay of memory beats | Unlock page | Free | Play button on unlocked Album cards | Relatedness |
| `UNL-014` | Patch forms free switching | Form unlocked | Free; no energy/cost | Form bar chips | Autonomy |

**Day 1 / Day 7 / Day 30 view (play windows, not login streaks; no retention system exists):**

| Day | What the player likely does | What they feel | What they see | Need served | KPI to watch |
|---|---|---|---|---|---|
| Day 1 | Completes LVL-01-01..01-06 (or first 2–4 sites) | Curiosity, first "aha", warmth | First restoration, first memory, first Design Shift, 4/24–6/24 Album | Competence, curiosity | Tutorial completion, site 01-06 completion, enjoyment rating |
| Day 7 | Plays Chapter 2–3 at their own pace; unlocks Misfit | Relatedness, growing resolve | Lantern Hollow/Stonebrow restored, Archive opened, 14–18/24 Album | Relatedness, autonomy | Sites per session, hint rate, mid-game first-try success |
| Day 30 | Finishes Chapter 4 or returns to finish; re-reads Album | Closure, belonging | Open Frame finale, 24/24 Album, credits | Completion, ownership | Finale completion, Thank You Test, review sentiment |

## 4. Upgrades, collection and restoration tree

- **Upgrades:** `N/A — no upgrades, boosters or stat changes exist.` Forms are unlocks that add verbs, not power upgrades; there is no trade-off cost or upgrade currency.
- **Collection — Belonging Album (`OBJ-020`):** 24 memory pages, one per site/Story Piece (`SP-CC-NN`). Each page shows the Story Piece family badge, its chapter motif backdrop, its memory title and the exact two-line memory text from `narrative.md` §4; unlocked pages can be replayed. 0/24 silhouettes are visible from the first launch; the next locked page is shown after the current site. Completion is tracked as `album_unlocked` booleans; no duplicates, no rarity, no trading, no chance.
- **Restoration tree (world, not power):** each site restores its own structure; each chapter's six restorations change the map layers; the finale restores the Great Frame as an open lattice. World changes are cosmetic/narrative and persist in the save; they never gate power or purchases.

## 5. Anti-exploit and integrity

| Risk | Rule / handling |
|---|---|
| Device clock changed forward/backward | No timers, streaks, daily rewards, energy or offline earnings exist; the clock is never read for progression. `TC-SAV-006` verifies a clock change has no effect. |
| Double reward / duplicate Album page | `CompleteSite(siteId)` and `UnlockAlbum(storyId)` are idempotent; save is written once per completion; rapid taps cannot re-trigger the completion overlay (input locked in `SYS-012`). |
| Save tamper (e.g., marking site complete without a page or vice versa) | On load, `GAME-PROGRESSION-01` reconciles: a completed site implies its Album page; an unlocked chapter requires all previous sites; unknown IDs are ignored; invalid data falls back to backup (`GAME-SAVE-01`). |
| Negative balance / overflow | No currency; all counts bounded by 24 sites / 24 pages / 5 forms / 33 beats. |
| Offline / interrupted claim | Completion + Album unlock + save are committed atomically on `SiteComplete`; if the app is killed before save, the site restarts and can be completed again; no partial page is possible. |
| Dominant strategy / inflation / grind | No repeatable reward or resource; the only "strategy" is solving sites; hints are free so hint usage cannot be exploited. |
| Site completion without the Story Piece | Runtime and validator refuse completion unless the Story Piece glyph is placed (`mechanics.md` §3.8). |
| Economy simulator | `N/A — no currency, resource or random reward; no economy simulation is required by the Standard preset.` Progression invariants are tested by `TC-PRG-001..005` and `TC-SAV-001..006`. |

## 6. Psych rationale and evidence strength

- **Autonomy:** form switching is free; Open sockets allow multiple valid families; hints are optional and free; no lives/energy. Self-determination theory (Research) supports choice and volition.
- **Competence:** linear unlock of new verbs (Circle → Square/Triangle → Misfit) gives a visible skill ladder; sites introduce one idea at a time. Flow/sawtooth (Heuristic) and self-determination (Research).
- **Relatedness:** every unlock is tied to a character or memory beat; Album pages keep the people of Forma present. Narrative transportation (Limited/Heuristic).
- **Ownership / completion:** 0/24 silhouettes visible from the start (endowed progress, Limited/Heuristic); each restored site changes the visible world; the Album records what the player brought home.
- **No pressure:** no streaks, daily rewards, notifications, sales, timers or paid shortcuts; the player can stop at any site boundary. Zeigarnik/closure used gently (Limited).

## 7. Acceptance criteria

- [x] Every currency/source/sink has an ID and a test — `N/A — no currency/source/sink exists; verified by TC-PRG-005` (no shop/currency surfaces).
- [x] Whole-game progression table is complete through launch end (24 sites, §2).
- [x] Free-player completion is verified per `references/ethics.md` rule 5 — no paid tier exists (REQ-024, ASM-003).
- [x] Save-tamper, duplicate-claim, interrupted-claim and clock-change handling are specified (§5; no clock use).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 views (§3).
- [x] Simulator run counts: `N/A — no currency or priced resource; no economy simulator required` (Standard rule).
- [x] Every progression mechanic has a Psych Rationale and evidence strength (§6).
- [x] No progression rule violates `references/ethics.md` hard rules 1–5; no paid randomness, no pay-to-win, no paywall.

**Compliance note:** this file owns progression, unlocks, the Belonging Album and anti-exploit rules. It contains no currency, shop or upgrade system. It defers site content to `levels.md`, memory text to `narrative.md`, save implementation to `technical-plan.md` and monetization (none) to `module-activation.md`. Design-stage progression tests are `Specified`; build verification is `HOLD`.
