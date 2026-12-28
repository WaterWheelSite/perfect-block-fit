# Release, Legal and Production

Owner module: `modules/release-and-legal.md`. Policy sources: `registers/policy-register.md`; risks: `registers/risk-register.md`; open questions: `registers/open-questions.md`; test evidence: `test-notes.md`; ethics: `ethics-audit.md`. Standard preset produces **checklist-level** release/legal outputs; legal sign-off and live policy verification remain open (`OQ-013`, `OQ-014`, `OQ-017`).

## 1. Policy register summary

All platform limits point to `POL-001`..`POL-012` (full source URLs, conservative values, owners, review dates in `registers/policy-register.md`). Key policies: Android target API (`POL-001`), Data safety (`POL-002`), Families (`POL-003`), store graphics (`POL-004`); iOS App Review (`POL-005`), App Privacy (`POL-006`); ESRB (`POL-007`), PEGI (`POL-008`); COPPA (`POL-009`), GDPR (`POL-010`), CCPA/CPRA (`POL-011`); desktop store listing (`POL-012`). **Verify current platform policy at submission** (`OQ-014`). Nothing in this package claims a live policy page was re-checked beyond registering its source on 2026-12-28.

## 2. Production plan and scope

### 2.1 MVP scope and cut list

- **MVP (vertical slice + core game):** all core systems (`GAME-*` in `reuse-register.csv`), **Chapter 1 complete (6 sites)**, Explore + Fit Board + Shift + memory beat + Belonging Album + settings/consent + save/resume. MVP proves the core loop and the twist on target devices.
- **Launch scope:** 4 chapters × 6 sites = 24 sites, 24 Story Pieces/Album pages, 5 Patch forms, 19 screens, 110 `AST-*` visual outputs, 6 animation sheets, 69 SFX variants, 14 music tracks/layers, English only, premium one-off, Android/iOS/Windows/macOS.
- **Cut list (out of launch, in priority order if schedule slips):**
  1. Desktop macOS build (ship Windows first; macOS if notarization/testing fits).
  2. Chapter 4 optional polish frames / extra ambient variants (keep core finale).
  3. Some chapter foreground ambient detail (keep 16 layer rows but simplify loops to 4 variants each).
  4. Contract composer replacements of placeholder SFX/music (only if rights-cleared; must not ship unlicensed placeholders).
  5. Update 1 content ("Lost & Found") — post-launch only.
- **Out of scope explicitly:** ads, IAP, subscriptions, live ops, daily puzzles/streaks/notifications, multiplayer/social/chat/UGC, leaderboards, voice-over, extra launch languages, gamepad, level editor/sandbox, runtime 3D, procedural generation, WebGL/browser. These are `N/A` and require new requirements/tests if requested.

### 2.2 Definition of done

- **Feature:** requirement ID + acceptance criterion in `registers/requirements.md`; domain logic in EditMode tests; PlayMode/integration test where applicable; no P0/P1 defect; accessibility/reduced-motion/sound-off checks; analytics/consent hooks per event table; design doc updated; code reviewed; evidence logged.
- **Site:** data passes `tools/verify_levels.py` and Unity validator; canonical replay + hint path pass; story beat/Album mapping resolves; human play check on phone + desktop; time within ±40 % of target; no soft lock; placeholder-free at release.
- **Screen:** `SCR-*` spec matches layout/states/back/debounce; keyboard/focus pass; 150 % text + 5-aspect layout pass; reduced motion/sound-off pass; real asset IDs; analytics correct; no purchase/ad surface.
- **Asset:** `AST-*` contract row + prompt; passes acceptance check in target scene; colour-blind/contrast/flash review; licence/source recorded; no `TEMP-ASSET` at release.
- **Build:** CI green; all P0/P1 tests pass; zero open P0/P1 defects; performance budgets met on device matrix; save kill/corruption/migration pass; ethics audit re-run all PASS; store metadata/privacy/rating complete; signed artifact archived.

### 2.3 Roles and responsibilities (RACI; small team, `ASM`)

| Role | Deliverables | Approval authority | RACI summary |
|---|---|---|---|
| Product owner / user | Scope, budget, schedule, store accounts, sign-off | Final go/no-go, price, launch markets | Accountable for release; consulted on scope |
| Game designer (Claude-authored plan, owner reviews) | Profile, mechanics, levels, narrative, economy, reward map, UI/UX, ethics audit, content data | Design baseline; site/level tuning | Responsible for design docs/data; consulted on art/audio |
| Unity programmer | Technical plan, architecture, systems, save, performance, builds, CI, debug strip | Technical feasibility and build readiness | Responsible for code/build/performance |
| Artist / UI designer | 110 `AST-*` outputs, 6 sheets, UI implementation assets, store art | Visual quality vs art direction | Responsible for art/UI assets; consulted on marketing |
| Audio designer (contract) | 69 SFX variants, 14 music tracks/layers, mixing, haptics hooks | Audio quality/licence | Responsible for audio; consulted on feel |
| QA / playtest lead | 86 test cases, device matrix, playtest rounds, bug triage | Test evidence and defect severity | Responsible for verification; informed on changes |
| Privacy / legal reviewer (`OQ-017`) | Privacy policy, data inventory, age rating, licences, IP check | Legal/privacy sign-off | Accountable for compliance sign-off; consulted on store/consent |
| Producer / release owner | Milestones, risk log, store submission, hotfix/rollback | Submission readiness | Responsible for schedule/submission; informed on all |

### 2.4 Milestones (all durations `ASM`; 12–16 weeks to content-complete)

| Milestone | Duration | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Design baseline sign-off | 0.5 week | This package reviewed; `ASM-001..022` and `OQ-001..012` answered | Design baseline signed; P0/P1 design gaps closed | User confirmation |
| M1 — 2-day prototype (Gate 4) | 2 days + 1 day playtest | Unity greybox P1/P2/P3 (LVL-01-01, 01-03, 01-06) | 5-player Gate 4 pass test met or documented REVISE; zero P0 | M0; Unity project |
| M2 — Vertical slice | 3 weeks | Chapter 1 (6 sites) + Explore/Board/Shift/Album/settings/save in near-final UI | All P0 tests for slice pass; performance budgets met on low-end; Round 2 playtest scheduled | M1 |
| M3 — Content production | 5–6 weeks | Chapters 2–4 (18 more sites), 24 Album pages, full art/audio assets | 24/24 sites validator/replay PASS; 110 assets approved; no `TEMP-ASSET` | M2; asset/audio pipeline |
| M4 — Beta / Round 2 playtest | 1.5 weeks | Content-complete build; Round 2 with 5–8 players incl. accessibility testers | Thresholds met or fixes retested; P0/P1 bug burn-down; 30-min soak pass | M3 |
| M5 — Localization/accessibility/polish lock | 1 week | English key audit, a11y full pass, store assets, privacy/rating docs | All 86 tests pass or documented exceptions; ethics audit re-run PASS; legal sign-off | M4 |
| M6 — Soft launch | 2–4 weeks | Release candidate on selected Android market (and/or desktop) | Gates in §4 met; crash-free ≥ 99.5 %; no P0; satisfaction ≥ 4/5 median | M5 |
| M7 — Global launch | 1 week | Store submissions live (Android, iOS, Windows, macOS as approved) | Launch checklist complete; support/rollback ready | M6 |
| M8 — Post-launch 90 days | 12 weeks | Hotfixes, tuning, optional free Update 1–2 | P0/P1 zero; review cadence met; update go/no-go rules met | M7 |

### 2.5 Work breakdown and pipelines

- **Content:** template → author site JSON → `verify_levels.py` → Unity validator → human play check → hint check → story/Album mapping → approval. Rate `ASM` 3 sites/week after template; 24 sites ≈ 8 weeks (RSK-006).
- **Art:** prompt batch → generate/commission → contract check → contact sheet → in-scene review → a11y check → approval; rate `ASM` 15 outputs/week per artist; 110 visual + 6 sheets ≈ 8 weeks (RSK-011).
- **Audio:** prompt batch → compose/record/generate → loudness/loop check → in-scene mix → approval; contract composer parallel to M2–M3.
- **Engineering:** vertical slices; domain tests first; content validator in CI; each system merged behind its interface; no feature complete without tests.
- **QA cycle:** smoke on every CI build; full suite at each milestone; device matrix at M2/M4/M5/M6; regression smoke before every submission/update.
- **Communication:** weekly 30-min design/engineering/art sync; daily async blocker note during M3–M4; decision log updated for scope changes; document change control: change → affected IDs/requirements/tests → re-validate → `PROGRESS.md`.
- **Tools:** Git repo + LFS; `ORG-PIPE-01` build/release orchestrator adopted later via `CONFIGURE`; `tools/build_assets.py`, `build_animation_audio.py`, `build_traceability.py`, `validate_package.py`, `verify_levels.py` used in CI.

### 2.6 Budget and cost assumptions (`ASM`, replace with real quotes — OQ-012)

| Item | Assumption | Cost band (USD, `ASM`) | Notes |
|---|---|---|---|
| Designer/content | 12 person-weeks (part-time blend) | Internal / owner time | Content authoring 8 wks + tuning 4 wks |
| Unity programmer | 14 person-weeks | Internal / owner time | Systems, UI, save, CI, device profiling |
| Artist/UI | 10 person-weeks (1 artist or 2 part-time) | Contract or internal | 110 visual outputs + 6 sheets + store art |
| Audio composer/SFX | 4 person-weeks contract | $3k–$8k `ASM` | 14 music tracks/layers + 69 SFX variants, original work-for-hire |
| QA / playtest | 4 person-weeks + participant thank-you gifts | $500–$1.5k `ASM` | 2 rounds, 5–8 players; devices owned/borrowed |
| Fonts | Fraunces + Nunito Sans (SIL OFL 1.1) | $0 | Free/open licence |
| Unity licences/tools | Unity 6000.3 LTS, packages | $0–personal/pro tier `ASM` | Verify current licensing |
| QA devices | low/mid/high Android + iPhone + desktop | $0 if owned; $1k–$2.5k `ASM` if purchased | Use existing/borrowed first |
| Store fees | Google Play one-time $25; Apple Developer $99/year; desktop store fee verify `ASM` | ~$125–$250 `ASM` | Verify current fees |
| Privacy/legal review | External counsel review (optional/if required) | $1k–$3k `ASM` | Age rating, privacy policy, IP check |
| Contingency | 15 % of external costs | — | For rework/retakes |

No paid user acquisition is assumed at launch; soft launch uses organic/limited channels. Revenue and retention are not promised.

### 2.7 Build-start gate

Design baseline signed off (M0), `ASM-001..022` confirmed or consciously accepted, `OQ-001..012` answered, prototype pass criteria agreed, and the 3-site prototype scope locked. Any scope change after sign-off goes to `decision-log.md` and re-runs affected requirements/tests. This package is the Gate 3/5 design baseline; the Unity project has **not** been started.

### 2.8 Supporting registers

- **Risk register:** `RSK-001..014` (core loop too trivial, Shift confusion, difficulty spikes, hint drift, board soft-lock, content validation, accessibility, save loss, low-end performance, scope overrun, art inconsistency, child privacy, policy change, title/IP) — full table in `registers/risk-register.md`, all Open with mitigations active.
- **Open questions:** `OQ-001..017` in `registers/open-questions.md`; `OQ-016` blocks Gate 4.
- **Decision log:** `DEC-001..020` in `registers/decision-log.md`.
- **Documentation handoff:** this package + validators + generated asset prompt pack; owner reviews `ASM`/`OQ` before M1.

## 3. Store and launch assets

### 3.1 Store asset checklist

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Android / Google Play | `AST-UI-001` 512×512 PNG (store-resized from 1024 master) | `AST-STORE-001` 1024×500 PNG/JPEG | `AST-SHOT-001..006` at least 4 landscape phone screenshots (1920×1080 or device-native 16:9/20:9) | Optional 15–30 s preview (`AST-VIDEO-001`) | `ui.store.short` ≤ 80 chars; `ui.store.long` ≤ 4000 chars | Puzzle / Adventure / Family; keywords: shape puzzle, story puzzle, cozy, family, geometry | ESRB E / PEGI 3 target; IARC questionnaire; no ads/IAP/online | AAB target current API (`POL-001`), Data safety (`POL-002`), Families (`POL-003`), store graphics (`POL-004`) — verify current |
| iOS / App Store | `AST-UI-001` 1024×1024 no alpha | `AST-STORE-002` (key art) derived 1024×500/cover as required | `AST-SHOT-001..006` at least 4 landscape; iPhone + iPad sizes if supported | Optional 15–30 s preview | Same `ui.store.*` keys | Games / Puzzle / Adventure; keywords | ESRB E / PEGI 3 target; age rating questionnaire; App Privacy (`POL-006`) | App Review (`POL-005`); no external links/purchases; privacy details; verify current |
| Windows / macOS desktop | `AST-UI-001` store icon | `AST-STORE-002` key art (1920×1080) | `AST-SHOT-001..006` at least 4 1920×1080 | Optional 15–30 s preview | Same `ui.store.*` keys | Puzzle / Adventure / Casual | ESRB E / PEGI 3 target; IARC/rating questionnaire | Store listing, privacy disclosure, desktop build per `POL-012`; verify current |

**Asset list with file names:** `store/icon_1024.png` (`AST-UI-001`), `store/feature_1024x500.png` (`AST-STORE-001`), `store/keyart_1920x1080.png` (`AST-STORE-002`), `store/screenshot_01..06.png` (`AST-SHOT-001..006`), `store/preview_15-30s.mp4` (`AST-VIDEO-001` storyboard below), metadata keys `ui.store.short`, `ui.store.long`, `ui.store.whats_new`, `ui.store.captions`. Locale variants: English only at launch (`ASM-013`); add localized metadata with each future language. Owner: release owner + artist.

### 3.2 Copy and metadata

- **Short description (≤ 80 chars):** "Collect, transform and place shapes to bring a broken world home." (69 chars)
- **Long description (draft, ~130 words):** "Welcome to Forma, a storybook world where everything is made of shapes — and the Great Frame that held it together has shattered. Play as Patch, a small creature with no fixed shape, and help the pieces find where they belong. Explore four gentle chapters, collect loose geometric pieces, rotate, resize, combine and split them, and shift Patch's body to fit impossible gaps. Every missing piece carries a memory, and sometimes the missing piece changes the whole design. With no timers, no fail states and free unlimited hints, Perfect Block Fit — The Shape of Home is a warm, family-friendly puzzle adventure about belonging: perfect was never one shape. It was every piece finding where it belongs."
- **Feature bullets:** (1) 24 handcrafted restoration sites across 4 storybook chapters; (2) collect, rotate, resize, combine and split geometric pieces; (3) shape-shift Patch through square, round, triangle and misfit doors; (4) every missing piece carries a 2-line memory and a Belonging Album page; (5) Design Shift — the story piece can change the whole plan; (6) no timers, no fail states, free unlimited hints, full sound-off and reduced-motion support.
- **What's New template:** "Update <version> — <short title>. <1–2 truthful sentences on fixes/content>. No save reset is needed." Never promise retention/revenue/addiction or use fake urgency.
- **Keywords/category:** Puzzle, Adventure, Casual, Family, Cozy; keywords: shape puzzle, block fit, story puzzle, cozy puzzle, family puzzle, geometry, belonging, no timer.
- **Differentiation:** most shape games end at matching; Perfect Block Fit wraps matching in a living restoration story where every piece has a belonging mark and a Design Shift can change the structure. No fail pressure, no ads/IAP, no dark patterns.
- **Trademark/similarity summary:** name/IP search **pending** (`OQ-013`, RSK-014); preliminary generic-word check only, not a clearance opinion. Rename plan: keep mechanics/characters, choose a new distinctive title before store assets are finalized.
- **Store copy ethics:** no "addictive", "you won't be able to stop", "must play daily", guaranteed retention or revenue claims; screenshots show real gameplay; reward previews match delivered content.

### 3.3 Preview video storyboard (15–30 s, hook in first 3 s)

| Time | Visual | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0:00–0:03 | Patch (cream blob) rolls through a round door, morphing to Circle, then pops out as Blob | "What if every missing piece had a story?" | `MUS-003` opening + `SFX-GP-010` | Hook (≤ 3 s) |
| 0:03–0:08 | Explore The Empty Space; collect a glowing Square; open Fit Board | "Collect. Rotate. Resize." | `SFX-GP-001`, `SFX-GP-002`, `SFX-GP-003` | Show core verbs |
| 0:08–0:13 | Two Triangles combine into a Square; snap into the hearth socket; house wakes | "Combine pieces. Bring places home." | `SFX-GP-004`, `SFX-GP-006`, `SFX-GP-011` | Payoff and restoration |
| 0:13–0:19 | LVL-01-06: Story Piece placed in Open Heart; Shift wave; new plan completes | "Sometimes the missing piece changes the whole plan." | 150 ms quiet → `SFX-GP-008/009` → `SFX-GP-012` | Unique twist |
| 0:19–0:24 | Patch Misfit form places heart in Great Frame; friends and restored map | "Perfect was never one shape." | `MUS-007`/`MUS-014` swell | Emotional identity |
| 0:24–0:30 | Logo + rating card + "No timers · No fail states · Free hints" | "Perfect Block Fit — The Shape of Home. Out now." | `MUS-001` resolve | Call to action, truthful |

### 3.4 Screenshot plan (6, real gameplay only)

| Order | File | Scene / level | Caption key | Feature proved |
|---|---|---|---|---|
| 1 | `AST-SHOT-001` | LVL-01-02 — Patch shifts to Circle and rolls through round tunnel | "Shift into the shape a place needs." | Shape-shift gate + hero |
| 2 | `AST-SHOT-002` | LVL-01-03 — Fit Board with triangles combining | "Rotate, resize, combine, place." | Core puzzle + non-colour badges |
| 3 | `AST-SHOT-003` | LVL-01-06 — Design Shift New Shape board | "Every missing piece has a story." | Design Shift twist |
| 4 | `AST-SHOT-004` | Belonging Album grid with unlocked pages | "Bring every memory home." | Collection/Album |
| 5 | `AST-SHOT-005` | Chapter 2 restored Lantern Hollow map | "Watch the world come back to life." | Restoration/world change |
| 6 | `AST-SHOT-006` | LVL-04-06 — Patch Misfit token in Heart Socket | "Perfect doesn't mean identical." | Finale/theme |

Captions are not overlaid on screenshots if store policy requires clean images; prepared as separate localized strings. No misleading mock-ups or features not in build.

## 4. Soft launch and launch/update checklist

### 4.1 Soft launch (Standard checklist, 2–4 weeks, `ASM`)

- **Markets/sample:** one English-speaking Android market (e.g., Canada/Australia/New Zealand) or a closed desktop playtest of 20–50 players; duration 2–4 weeks or until ≥ 30 completed full runs / ≥ 100 site completions (`ASM`). Premium one-off price set at store tier `ASM` (e.g., $4.99–$7.99; verify positioning).
- **Metrics:** D1/D7 return (report only), tutorial completion, site funnel, first-try success/time per site, hints per site, invalid placements per completion, session length, crash-free sessions, ANR, store rating, review sentiment, Thank You Test in playtests.
- **Decision gates (`ASM`):** **Proceed** — crash-free ≥ 99.5 %, tutorial completion ≥ 85 %, no site below 45 % completion, median enjoyment ≥ 4/5, no P0/P1; **Tune** — one or two sites/hints below target but core healthy (2-week tuning + retest); **Fix** — P0/P1 or tutorial < 75 % (stop and fix); **Stop** — core loop playtest fails or completion collapses (< 35 % at any chapter) without a feasible design fix.
- **Support readiness:** FAQ/support email, review response template, bug intake, rollback build ready.
- **Exit:** decision recorded in `decision-log.md`; no open P0/P1; gates met.

### 4.2 Launch/update checklist

- [ ] All store assets in every launch format (icon, feature, screenshots, optional video) — §3.
- [ ] Privacy policy URL, terms/EULA if required, consent flow, Data safety/App Privacy forms, age rating complete.
- [ ] Store copy accurate, no guaranteed-claims wording, no misleading screenshots; localized English metadata proofed.
- [ ] Soft-launch gates met and recorded; support/FAQ/rollback ready.
- [ ] Accessibility/states: all 86 tests pass or exceptions documented; ethics audit re-run PASS; zero P0/P1 defects.
- [ ] Update process, review response (within 3 business days `ASM`), kill switches and rollback documented.
- [ ] Build artifacts signed and archived; privacy/licence/IP sign-off complete (`OQ-013/014/017`).

### 4.3 90-day post-launch plan (with rollback / kill switches)

| Window | Focus | Actions | Rollback / kill switch | Review |
|---|---|---|---|---|
| Weeks 1–2 | Stability | Monitor crash-free/ANR/save errors; hotfix P0/P1 only; respond to reviews ≤ 3 business days | Previous build retained; hotfix branch; local content flag if a site causes issues | Daily crash/save dashboard |
| Weeks 3–4 | Tune from evidence | Adjust hint copy/tiers, site time targets, particle caps; no new monetization | Revert data/content package; previous hint config flag | Weekly KPI review |
| Weeks 5–8 | Update 1 (optional, free) | "Lost & Found": 3 extra sites, whole-only Round Story Piece + Open Shift; long no-pressure window | Update is additive; roll back to launch build if crash/completion regression; save schema forward-compatible (v1/v2 migration) | Pre-release validator + 5-player playtest |
| Weeks 9–12 | Update 2 / satisfaction review | If Update 1 healthy: "The Mender's Garden" 3 sites; satisfaction survey + review sentiment review; plan next year | Same as Update 1; feature flags for new mechanics default off until QA sign-off | Decision log + go/no-go |

No seasonal events, FOMO windows, paid-only progress, loot or daily streaks exist; any future event would need new requirements, ethics audit and long window (≥ days, no fake urgency).

## 5. Legal, privacy and compliance

### 5.1 Ethics / policy summary

Design-stage Ethics Audit (`ethics-audit.md`): all rows **PASS** for design, **0 open FIX**; build re-audit is a release gate item. Compliance sign-off owner: product owner + privacy/legal reviewer (`OQ-017`). No mechanic launches with an open FIX.

### 5.2 Age rating and content descriptors

- **Target audience:** **8+ family-friendly**, reading age 9+ (ASM-004). **Child-directed:** yes for privacy purposes.
- **Rating target:** ESRB **Everyone (E)**, PEGI **3** (verify via questionnaires `POL-007/008`); no violence, blood, scary content, bad language, gambling, alcohol/drugs, sexual content, online interactivity, UGC, ads or purchases. Themes: belonging, gentle exclusion/repair, a kind misguided caretaker; no threatening villain.
- **Questionnaire prep:** answer truthfully for all platforms; disclose no ads/IAP, no data sharing, opt-in analytics only; re-check at submission (`OQ-014`).
- **Parent/age gate:** `N/A — no purchases, external links, social features or UGC exist.` If a support link/website is added later, add a parent gate before it.

### 5.3 Privacy policy outline and data inventory

**Outline:** who we are/contact; what is collected (opt-in analytics events listed in `analytics-privacy.md` §2 only); what is never collected (name, email, contacts, location, photos, microphone/camera, advertising ID, device serial); why (improve puzzle clarity/quality); legal basis (consent, default off); retention (offline queue ≤ 200 events, dropped after send per provider retention; local logs ≤ 100 KB); rights (access/deletion/withdrawal via Settings → Privacy & Consent; no account, so deletion = clear queue/local analytics state; contact for requests); children (no behavioural advertising, minimal opt-in data, parental control); third parties (analytics provider chosen at implementation, not named here; no data sale/share for advertising); changes; effective date. Regional requirements (GDPR, CCPA/CPRA, COPPA) to be verified with counsel (`OQ-017`).

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| `session_id` (random per session, non-persistent), `app_version`, `platform` | Group events in a session, technical health | No — opt-in | Consent | App | Analytics processor only (no ad networks) | Session lifetime; aggregated metrics kept ≤ 13 months (`ASM`) | Withdraw consent clears queue; session id discarded at session end | Analytics | Opt-in only; no identifier linking sessions/children |
| Gameplay events (`ANL-005..022`: site start/complete, hints, undo, shifts, tutorial, settings) | Difficulty/onboarding/accessibility tuning | No — opt-in | Consent | App | Analytics processor only | Offline queue until sent (≤ 200 events); aggregated ≤ 13 months | Withdraw clears queue; no account data | Analytics | Minimum data; no free text; opt-in |
| Technical errors (`ANL-025` fixed codes) | Fix crashes/save failures | No — opt-in | Consent | App | Analytics processor only | Aggregated ≤ 13 months | Withdraw clears queue | Technical | No PII, no file paths, no device IDs |
| Consent choice (`analytics_consent`, `decided`) | Respect player choice | Yes — local | Legitimate interest / compliance | Player choice | None (local) | Until changed or app deleted | Settings → Privacy & Consent | Consent | Default off; parent can keep off |
| Save data (site completion, Album, forms, settings) | Game progress | Yes — local | Contract/legitimate interest | Player play | None (local OS backup if user enables) | Until app deleted | Delete app data / uninstall | Local | No account, no cloud, no PII |
| Purchase data | `N/A — no purchases` | — | — | — | — | — | — | — | — |
| Advertising data | `N/A — no ads` | — | — | — | — | — | — | — | — |
| Location/contacts/media | `N/A — never collected` | — | — | — | — | — | — | — | — |

**Consent flow:** `SCR-SYS-03` default focus on "Keep it off"; equal buttons; reject keeps game fully playable; withdrawal in Settings clears unsent queue and stops sending; choices persist offline.

### 5.4 Ad and IAP disclosures

`N/A — premium one-off; no ads (rewarded, interstitial or banner), no IAP, no subscriptions, no live-ops purchases.` Store listings state: "No ads. No in-app purchases. One-time purchase." (if pricing confirms premium model, OQ-003). If the model changes, update `module-activation.md`, `ethics-audit.md`, `analytics-privacy.md`, `release-legal.md` and tests before implementation.

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required (keep OFL notice) | Yes (reserved-name rules) | https://fonts.google.com/specimen/Fraunces + OFL text in repo | 2026-12-28 (source registered; verify at build) |
| `LIC-002` | Nunito Sans | Vernon Adams et al. / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required (keep OFL notice) | Yes (reserved-name rules) | https://fonts.google.com/specimen/Nunito+Sans + OFL text in repo | 2026-12-28 (source registered; verify at build) |
| `LIC-003` | Unity 6000.3 LTS Editor | Unity Technologies | Engine | Unity licence terms (verify tier) | Yes under licence | Per Unity terms | Per Unity terms | Unity licence portal / purchase record | To verify at project start |
| `LIC-004` | Unity URP (2D Renderer) | Unity Technologies | Package | Unity Companion License / package terms | Yes under licence | Per Unity terms | Per Unity terms | `Packages/manifest.json` + Unity licence | To verify at project start |
| `LIC-005` | Unity Input System | Unity Technologies | Package | Unity Companion License | Yes under licence | Per Unity terms | Per Unity terms | `Packages/manifest.json` | To verify at project start |
| `LIC-006` | Unity Test Framework | Unity Technologies | Package (dev) | Unity Companion License | Yes under licence | Per Unity terms | Per Unity terms | `Packages/manifest.json` | To verify at project start |
| `LIC-007` | TextMeshPro / UGUI | Unity Technologies | Package | Unity Companion License | Yes under licence | Per Unity terms | Per Unity terms | `Packages/manifest.json` | To verify at project start |
| `LIC-008` | Unity Localization (evaluation) or CSV table | Unity Technologies / project | Package (optional) | Unity Companion License or project-owned | Yes under licence | Per Unity terms | Per Unity terms | `Packages/manifest.json` | To verify at project start |
| `LIC-009` | All `AST-*` visual assets (110 + 6 sheets) | Project-owned; generated/commissioned under contract | Art | Project-owned / work-for-hire | Yes | No | Yes | `data/asset-register.csv`, contracts/assignments to be kept | 2026-12-28 (planned; contracts at production) |
| `LIC-010` | All `SFX-*` (69 variants) and `MUS-*` (14) | Project-owned; generated/commissioned under contract | Audio | Project-owned / work-for-hire | Yes | No | Yes | `asset-engine.md`; composer agreement to sign | 2026-12-28 (planned; contracts at production) |
| `LIC-011` | Python 3 standard library (dev tooling only) | Python Software Foundation | Tool | PSF License 2.0 | Yes (dev only) | Not required | Yes | https://docs.python.org/3/license.html | 2026-12-28 |
| `LIC-012` | Git LFS (dev tooling only) | Git LFS contributors | Tool | MIT-style licence | Yes (dev only) | Not required | Yes | https://github.com/git-lfs/git-lfs/blob/main/LICENSE | 2026-12-28 |

**AI-generated content:** assets created with generative tools are project-owned to the extent permitted by the tool terms; tool terms and prompts are retained; no third-party IP is requested in prompts; store disclosure follows current platform policy (`POL-*`, verify current). All audio is original/commissioned; no sample packs or existing game sounds.

### 5.6 IP clearance

- **Trademark/name search:** **pending** (`OQ-013`) for "Perfect Block Fit" and "The Shape of Home" in relevant classes/jurisdictions; preliminary note: "Perfect Block Fit" is a descriptive phrase and may be weak as a mark — final title may need a stronger distinctive element. Store assets are not finalized until clearance.
- **Similarity check:** search app stores for shape/block puzzle games titled "Perfect Block Fit", "Shape of Home" or very similar; compare characters, UI, art and audio. Generic mechanic (shape fitting) is not claimed; differentiation is the belonging-mark + Design Shift story system. Findings recorded here and in `decision-log.md`; rename plan in §3.2.
- **Originality:** all characters (Patch, Quill, Mara, Tovan, Nix, Curator), world (Forma), story, UI and audio are original to this project; no copied assets, music, UI or existing IP characters; hand/arrow and shape icons are original.
- **Ownership:** commissioned art/audio contracts include work-for-hire/IP assignment; employee/contractor IP terms in onboarding; fonts/engine packages licensed per §5.5.

### 5.7 Terms, support and incident handling

- **ToS/EULA:** not required for a single-player offline premium game at launch unless store policy requires; privacy policy is required. If added, keep plain-language and age-appropriate.
- **Support:** support email/FAQ on store listing; respond to reviews within 3 business days (`ASM`); refunds handled by platform store per its policy; no in-app purchase support needed.
- **Security:** no secrets in client; no account/token storage; no PII in logs; no unnecessary permissions (no internet permission required for core game; if analytics is enabled, network only when consent on; platform may still declare network permission — verify `POL-002/006`).
- **Incident process:** detect (crash/save/privacy/ad-policy signal) → disable affected feature via local feature flag/kill switch or roll back release → notify owner → fix + test → document in `decision-log.md` and post-incident note; for privacy incidents follow legal notification requirements; contact privacy owner.
- **Refund/restore:** restore purchases `N/A — no IAP`; store refunds as platform-managed; lost progress support path = backup recovery guide, no personal data requested.

## 6. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`POL-001..012`; live verification pending OQ-014).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per platform (§3).
- [x] Soft launch plan has 2–4 week window, metrics and go/no-go decision gates (§4.1).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and ≥ 10-row risk register exist (§2; `RSK-001..014`).
- [x] Age rating, privacy policy, data inventory, consent, children's rules and disclosures specified (§5.2–5.4).
- [x] Every third-party asset/package is in the licence register (§5.5).
- [ ] Trademark and similarity search complete — **pending** (`OQ-013`); planned in §5.6.
- [x] 90-day post-launch plan has rollback/kill switches and review cadence (§4.3).
- [ ] Legal/privacy sign-off owner and date recorded — owner not yet named (`OQ-017`), date pending release candidate.
- [x] No store copy violates `references/ethics.md` rule 15 (no guaranteed retention, revenue or addiction).

**Compliance note:** this file owns the Standard release/legal checklist, production plan, store plan, privacy/data inventory, licence register and IP/incident process. It does not claim legal sign-off, cleared trademark or live policy verification; those are open OQs. Ad/IAP/notification disclosures are `N/A` under the premium model. Build/release readiness remains `HOLD — verification pending`.
