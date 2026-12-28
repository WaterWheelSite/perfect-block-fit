# Analytics and Privacy

Owner module: `modules/analytics-and-privacy.md`. Consent rules are owned by `references/ethics.md` rule 14; data disclosure and the data inventory live in `release-legal.md` §5; the abstract analytics wrapper lives in `technical-plan.md` §2.

## 1. Principles and privacy

- **Collect only what answers a stated question.** Every event below maps to a difficulty, onboarding, accessibility or quality question. No personal data, precise location, contacts, photos, microphone/camera, advertising IDs, device serials, emails, names or free-text content is collected.
- **Consent-gated, default off.** No analytics event fires before the player opts in on `SCR-SYS-03`. Rejecting is as easy as accepting, is the default focus, and never blocks play; the game is fully functional offline with analytics off.
- **Withdrawal is real.** Turning consent off in Settings stops sending immediately and deletes any unsent queued events; `ANL-024 consent_changed` records only the new choice (the single event allowed at the moment of withdrawal per consent policy? see below — withdrawal event is local-only and sent only if consent remains on; if turned off, no further event leaves the device). To avoid contradiction: when consent is withdrawn, the local consent state changes and queue is cleared; `ANL-024` is logged locally only and is not transmitted unless consent is later re-enabled (or it is a local audit log, not analytics). Simpler: **no analytics event is sent when consent is off**; `ANL-024` is an audit log event kept locally and included only if consent is on at time of send; on withdrawal it is not transmitted. We'll state that.
- **Session ID:** a random per-session value used only to group events within that session; it is regenerated each app foreground session, not linked to a device or person, and not persisted for cross-session tracking. Offline queue capped at 200 events; drop oldest at cap; dedupe key per event.
- **Child-directed mode:** audience is 8+ family-friendly; analytics is minimal, opt-in, PII-free and never used for advertising or behavioural profiling. No ads, no IAP, no social features; a parent can keep analytics off without any loss of functionality.
- **Event names:** `snake_case`, versioned (`v1`), stable; documented in §2. Vendor-neutral wrapper (`GAME-ANALYTICS-01`); no vendor is named.

## 2. Event schema (`ANL-001`..`ANL-025`)

All events are `v1`. `session_id` is a random per-session string; `seq` is a monotonic per-session counter; `app_version` is `major.minor.patch+build`. "Analytics" consent category means the event fires only when analytics consent is on; "Consent" events are local audit records as described in §1.

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | App returns to foreground (after boot) | `app_version` (str, req), `platform` (str, req), `session_id` (str, req) | Analytics | Yes | `session_id:app_open` | Session measurement; technical health |
| `ANL-002` | `first_open` | 1 | First launch after install (flag set once) | `app_version` (str, req), `platform` (str, req) | Analytics | Yes | `install:first_open` | Onboarding denominator |
| `ANL-003` | `session_start` | 1 | New foreground session | `session_id` (str, req), `entry_screen` (enum, req: boot/menu/map/gameplay) | Analytics | Yes | `session_id:start` | Session length and entry path |
| `ANL-004` | `session_end` | 1 | Background, quit, session timeout (10 min) or error | `session_id` (str, req), `reason` (enum, req: level_complete/session_goal/user_quit/app_backgrounded/error), `duration_s` (int, req), `levels_completed` (int, req), `screens_visited` (int, req) | Analytics | Yes | `session_id:end` | Session length distribution, stopping points |
| `ANL-005` | `menu_action` | 1 | Main Menu action pressed | `action` (enum, req: play/continue/album/settings/how_to_play/credits/sound_toggle), `seq` (int, req) | Analytics | Yes | `session_id:menu_action:seq` | Menu comprehension / path |
| `ANL-006` | `chapter_start` | 1 | First entry to a chapter in this save | `chapter_id` (enum CH-01..CH-04, req), `sites_completed_before` (int, req) | Analytics | Yes | `save:chapter:<chapter_id>:first` | Chapter pacing |
| `ANL-007` | `level_start` | 1 | Enter Site pressed (or tutorial replay starts) | `site_id` (LVL-*, req), `attempt_index` (int, req), `is_replay` (bool, req), `is_tutorial` (bool, req) | Analytics | Yes | `session_id:site:<site_id>:attempt:<attempt_index>:start` | Site funnel, retries |
| `ANL-008` | `piece_collected` | 1 | Loose piece collected | `site_id` (str, req), `piece_id` (str, req), `family` (enum SQUARE/TRIANGLE/ROUND/IRREGULAR/PATCH, req), `is_story` (bool, req) | Analytics | Yes | `session_id:site:<site_id>:piece:<piece_id>` | Collection comprehension |
| `ANL-009` | `board_enter` | 1 | Fit Board entered | `site_id` (str, req), `attempt_index` (int, req) | Analytics | Yes | `session_id:site:<site_id>:attempt:<attempt_index>:board` | Explore vs board balance |
| `ANL-010` | `hint_used` | 1 | Hint tapped or Place for me used | `site_id` (str, req), `tier` (int 1–3, req), `step_index` (int, req), `via_place_for_me` (bool, req) | Analytics | Yes | `session_id:site:<site_id>:hint:<seq>` | Fairness/hint reliance; tune hints |
| `ANL-011` | `undo_used` | 1 | Undo used | `site_id` (str, req), `action_kind` (enum place/retrieve/rotate/resize/combine/split/shift/reset/auto_place, req), `seq` (int, req) | Analytics | Yes | `session_id:site:<site_id>:undo:<seq>` | Friction and transform errors |
| `ANL-012` | `reset_used` | 1 | Reset board | `site_id` (str, req), `filled_before` (int, req), `seq` (int, req) | Analytics | Yes | `session_id:site:<site_id>:reset:<seq>` | Stuck-state frequency |
| `ANL-013` | `placement_invalid` | 1 | Invalid drop or disabled transform | `site_id` (str, req), `error_key` (enum closed/occupied/size/family/rotate/mark/whole_only/resize_limit, req), `seq` (int, req) | Analytics | Yes | `session_id:site:<site_id>:invalid:<seq>` | Rule clarity; confusion hotspots |
| `ANL-014` | `combine_used` | 1 | Combine succeeds | `site_id` (str, req), `size` (int, req), `is_story` (bool, req), `seq` (int, req) | Analytics | Yes | `session_id:site:<site_id>:combine:<seq>` | Transform usage |
| `ANL-015` | `split_used` | 1 | Split succeeds | `site_id` (str, req), `size` (int, req), `is_story` (bool, req), `seq` (int, req) | Analytics | Yes | `session_id:site:<site_id>:split:<seq>` | Transform usage |
| `ANL-016` | `design_shift` | 1 | Design Shift triggered | `site_id` (str, req), `story_piece_id` (str, req), `filled_before` (int, req) | Analytics | Yes | `session_id:site:<site_id>:shift` | Twist comprehension / pacing |
| `ANL-017` | `level_complete` | 1 | Site completion committed (every completion) | `site_id` (str, req), `result` (enum STANDARD/NEW_SHAPE, req), `attempt_index` (int, req), `hints_used` (int, req), `undo_used` (int, req), `reset_used` (int, req), `time_ms` (int, req), `is_replay` (bool, req), `is_tutorial` (bool, req) | Analytics | Yes | `session_id:site:<site_id>:attempt:<attempt_index>:complete` | Difficulty curve, time targets, fairness |
| `ANL-018` | `story_beat_seen` | 1 | Story/memory beat shown or replayed | `beat_id` (STB-*, req), `site_id` (str, opt), `skipped` (bool, req), `is_replay` (bool, req) | Analytics | Yes | `session_id:beat:<beat_id>:visit:<seq>` | Narrative engagement/skip rate |
| `ANL-019` | `finale_complete` | 1 | Finale site committed | `attempt_index` (int, req), `hints_used` (int, req), `time_ms` (int, req) | Analytics | Yes | `session_id:finale` | Completion funnel |
| `ANL-020` | `album_open` | 1 | Belonging Album opened | `pages_unlocked` (int, req), `seq` (int, req) | Analytics | Yes | `session_id:album:<seq>` | Collection engagement |
| `ANL-021` | `tutorial_step` | 1 | Tutorial prompt shown/advanced | `tut_id` (TUT-*, req), `site_id` (str, req), `step_result` (enum shown/completed/skipped/wrong_input, req) | Analytics | Yes | `session_id:tut:<tut_id>:result:<seq>` | Onboarding confusion points |
| `ANL-022` | `tutorial_complete` | 1 | Tutorial finished/skipped/replayed to end | `total_time_s` (int, req), `skipped_steps` (int, req), `is_replay` (bool, req) | Analytics | Yes | `session_id:tutorial_complete:<is_replay>` | Onboarding completion |
| `ANL-023` | `setting_changed` | 1 | Any setting changed | `setting` (enum music_volume/sfx_volume/mute_all/haptics/reduced_motion/text_size/high_contrast, req), `value` (str, req), `seq` (int, req) | Analytics | Yes | `session_id:setting:<seq>` | Accessibility adoption |
| `ANL-024` | `consent_changed` | 1 | Consent accepted/rejected/withdrawn | `analytics_consent` (bool, req), `source` (enum first_notice/settings, req) | Consent | Local audit only | `session_id:consent:<seq>` | Consent compliance audit (sent only while consent is on; withdrawal clears queue) |
| `ANL-025` | `error_logged` | 1 | Sanitized technical error | `code` (enum save_write_failed/save_corrupt_backup_used/save_corrupt_both/asset_load_failed/unknown, req), `app_version` (str, req) | Technical | Yes | `session_id:error:<code>:first` | Quality/technical health |

**Additional rules:** no ad, IAP, purchase, notification, location or device-identifier events exist; no free-text fields; no event fires in tutorials before consent (analytics is off by default, so the default tutorial emits nothing). Events are validated against this table in `tools/validate_package.py` and by the analytics recorder adapter in tests (`TC-ANL-001..005`).

## 3. Funnels and healthy-engagement KPIs

All targets are `ASM` starting values to be calibrated with soft-launch and playtest evidence (`OQ-020`). These are health checks, not promises of retention or revenue.

| Area | KPI (formula) | Segment / window | Target range (`ASM`) | Decision use |
|---|---|---|---|---|
| Onboarding | Tutorial completion = `tutorial_complete` unique sessions / `first_open` sessions | New players, first session | ≥ 85 % | If < 75 %, review tutorial prompts and timing; never add pressure |
| Onboarding | First-site completion = sessions with LVL-01-01 `level_complete` / sessions with `level_start` LVL-01-01 | New players, first session | ≥ 90 % | If < 80 %, check comprehension/clarity |
| Level funnel | Site completion rate = `level_complete` unique players / `level_start` unique players | Per site, launch cohort | 85–95 % early; 50–75 % mid; 45–65 % expert (`ASM`) | Tune site difficulty, hints, tutorial copy |
| Level funnel | Retry rate = `level_start` attempts beyond first / unique players with a start | Per site | 1.1–1.6 early; 1.5–2.5 expert | High rate → review clarity/assist, not add paywalls |
| Level funnel | Hint rate = sites with `hint_used` / sites completed | Per site | 15–35 % early; 30–55 % expert | > 60 % → add teaching cue or simplify one rule step |
| Level funnel | Design Shift comprehension proxy = `design_shift` / `level_start` on shift sites | Shift sites | ≥ 85 % | < 75 % → strengthen Shift cue/copy |
| Engagement | Session length median (P25–P75) | All sessions | 10–20 min (6–28 min) | Very long with falling enjoyment → add closure cues |
| Engagement | Sites per session median | All sessions | 2–4 | > 6 with low enjoyment → pacing review |
| Engagement | Sessions per week (median) | Active players | 2–4 | Do not add streaks; keep natural stopping points |
| Fairness / frustration | Fail-streak abandon = sessions ending within 120 s after 3 consecutive invalid placements on same site | Per site | ≤ 5 % | > 8 % → review site readability and hints |
| Fairness / frustration | Assist pulse → hint tap rate | Sites with assist pulse | 30–60 % | Low rate → pulse too subtle; high → friction |
| Accessibility | Settings adoption = sessions with ≥ 1 `setting_changed` / sessions | All sessions | Report only | Ensure options discoverable; no target pressure |
| Retention (optional health) | D1/D7/D30 return rate | Install cohort | Report only (`ASM`; no retention promises) | If D1 < 25 %, check fun/comprehension; never add FOMO |
| Quality | Crash-free sessions, site load time, FPS bucket, save failures | All sessions | Crash-free ≥ 99.5 %; load ≤ 1.0 s; FPS floor ≥ 30 | Fix before any content work |
| Satisfaction | One-question optional enjoyment prompt (post-completion, non-blocking) + store rating | 10 % random sample after completion, later | ≥ 4/5 median; store ≥ 4.2 | Below → design fix, never pressure |
| Thank You Test | Playtest “glad tomorrow” yes/no | Playtest rounds | ≥ 4 of 5 yes | Below → revise scope/mechanics |

**Decision rules (warning signs always trigger a design fix, never more pressure, ads or grind):**

| KPI | Warning threshold (`ASM`) | Likely cause | Design action | Owner | Review cadence |
|---|---|---|---|---|---|
| Tutorial completion | < 75 % | Confusing first prompts or movement | Rewrite prompts, slower hand cue, verify touch targets | Designer | Weekly during soft launch |
| Level completion rate | < 45 % on any site | Rule opacity / difficulty spike | Add one teaching hint, adjust site, review target time | Designer/QA | Per site, weekly |
| Invalid placements per completion | > 8 | Unclear socket rule/orientation | Improve badge/ghost cue, re-check hint tier 1/2 | Designer | Weekly |
| Hint rate | > 60 % on a site | Puzzle not readable | Simplify or teach, not sell hints | Designer | Weekly |
| Session length | > 45 min median with enjoyment < 4/5 | Overlong sessions / fatigue | Strengthen site closure, review content pacing | Product owner | Weekly |
| Save errors | > 0.5 % sessions | Storage/permission bug | Hotfix P0/P1, raise test coverage | Programmer | Daily in launch week |
| FPS floor | < 30 FPS on low-end class | Layer/VFX budget | Reduce particles/layers, profile | Programmer | Per build |
| Ad health | `N/A — no ads exist` | — | — | — | — |
| Purchase funnel | `N/A — no purchases exist` | — | — | — | — |

## 4. Technical health

Track crash-free sessions, ANR/hangs, cold start, site load time, FPS bucket (≥ 60 / 30–59 / < 30), memory warnings, save failures, asset load failures and offline queue drops. Logs are sanitized: no personal data, no tokens, no full file paths, no screen captures; `error_logged` uses fixed enum codes only (`ANL-025`). Local diagnostic logs are capped at 100 KB and never uploaded unless analytics consent is on.

## 5. Experimentation and safeguards

- **Feature flags / kill switches:** analytics wrapper enable, chapter content package enable, tutorial prompt variants, hint-assist thresholds. Safe default when a flag is unavailable: game plays normally, no analytics, previous stable content. No remote config service is required for launch; flags are local/compiled or delivered with a content update (premium offline).
- **A/B tests:** only presentation, tutorial copy/flow, hint cue timing and reward pacing, behind pre-registered flags. Never test manipulative pressure, pay-to-win, hidden costs, fear of missing out or guilt copy. State primary metric, guardrail metrics and rollback before any test; results recorded in `decision-log.md`.
- **Guardrails:** any test that lowers enjoyment/fairness or raises drop-off is rolled back; no user-identifying data; child-directed default remains opt-in.
- **Review cadence:** weekly health review during soft launch; monthly after launch; adjust KPIs with evidence and record decisions.

## 6. Acceptance criteria

- [x] Event schema covers required tracking with version, parameters, consent category, offline rule, dedupe key and purpose (§2, 25 events).
- [x] No event fires before required consent; reject equals accept; withdrawal works (§1, `SCR-SYS-03`).
- [x] Events are `snake_case`, versioned and routed through an abstract wrapper (§1–2, `GAME-ANALYTICS-01`).
- [x] Funnels and KPIs have formulas, targets marked `ASM` and decision rules (§3).
- [x] Technical health events and log sanitization are specified (§4, `ANL-025`).
- [x] Experiments have guardrails and rollback; no manipulative tests (§5).
- [x] Warning-sign rule is explicit: fix the design, not pressure or ads (§3).
- [ ] Event/schema and consent-gating tests pass in a build — **HOLD until Gate 4/6** (`TC-ANL-001..005`).

**Compliance note:** this file owns the 25 analytics events, consent gating, KPI definitions, decision rules and experimentation safeguards. Legal disclosure and data inventory are in `release-legal.md` §5; the abstract wrapper is in `technical-plan.md` §2. Analytics is entirely opt-in and non-essential; the game is complete with it off.
