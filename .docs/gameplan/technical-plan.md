# Technical Plan — Unity

Owner module: `modules/unity-engineering.md`. General principles: `references/unity-production-standards.md`. Rules for the Fit Board: `mechanics.md` §3; site schema: `levels.md` §3; screen/canvas plan: `screens-and-ui.md` §10; save-facing content: `economy.md`; analytics wrapper: `analytics-privacy.md`.

## 1. Technical baseline

| Item | Decision | Exact version / rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | LTS policy | **Unity 6000.3 LTS** (verify exact latest 6000.3.x patch at project start; record in `ProjectVersion.txt`) | Stability and 2D tooling | Programmer |
| Render pipeline | URP 2D Renderer | URP 2D Renderer, 2D lights for glow/restoration; no 3D renderer pipeline | 2.5D side-view layers, mobile performance | Programmer |
| Scripting backend | IL2CPP | IL2CPP for Android/iOS; IL2CPP/Mono per desktop profile (IL2CPP preferred for release) | Performance, stripping | Programmer |
| Minimum OS / browser | Mobile + desktop | Android 8.0 (API 26) minimum, target the current Google Play-required API level (`POL-001`); iOS 15+; Windows 10+; macOS 12+; no WebGL launch target | Target reach + policy | Programmer |
| Input | Unity Input System | `com.unity.inputsystem` with a custom InputAction asset mapped to intents (`CTRL-01..18`); no legacy Input Manager | Touch + mouse/keyboard parity | Programmer |
| UI text | TextMeshPro / UGUI | TextMeshPro via UGUI (Canvas), keyed strings, 100/150 % scaling | Crisp text, localization | UI programmer |
| 2D tools | Sprites + 2D URP | Sprite Renderer, 2D Sorting Groups, Sprite Atlas, 2D Lights; no Physics2D dynamics for puzzle outcomes | Match 2.5D sprites-on-planes | Programmer |
| Data format | JSON + ScriptableObjects | Site data in `fitboard-schema/1` JSON (source of truth); ScriptableObjects for runtime config; `JsonUtility`/System.Text.Json for save/load | Designer workflow + validation | Programmer/Designer |
| Testing | Unity Test Framework | EditMode (rules/transforms/shift/save/analytics) + PlayMode (UI/session/tutorial flows); Python package validators | Automated regression | QA/Programmer |
| Localization | Keyed string table | CSV/Unity Localization evaluation; English launch; all strings keys; fonts via TextMeshPro font assets | No baked text, future languages | UI programmer |
| Version control | Git + LFS | Git with LFS for PNG/WAV/OGG/master art; `.gitignore` per repo; lock scenes/prefabs | Team workflow | Programmer |

## 2. Architecture and key systems

Layers: `Game.Domain` (pure rules/state), `Game.Application` (commands, session orchestration), `Game.Infrastructure` (save, files, adapters), `Game.Presentation` (MonoBehaviours, UI, animation, camera, VFX), `Game.Content` (site JSON loader + ScriptableObject config), `Game.Tests`. Domain never references Unity UI, animation, audio or platform code. Scene objects are thin; content is data-driven with stable IDs; optional services sit behind interfaces and fail gracefully offline.

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| Input (`GAME-INPUT-01`) | Map touch/mouse/keyboard to intents (`Move`, `Interact`, `Drag`, `Rotate`, `Resize`, `Combine`, `Split`, `Undo`, `Reset`, `Hint`, `FormCycle`, `Pause`, `Skip`, `Confirm`, `Back`, `Focus`) | `IInputRouter`; intent events; no raw device events in domain | Input ignored while paused/loading; drag cancels safely on focus loss; desktop keyboard works offline | Input-adapter test double; `TC-GP-012/016`, `TC-A11Y-008` |
| Content loader/validator (`GAME-CONTENT-01`) | Load `levels.json` by stable ID, validate schema/bounds/IDs/solution/hint steps; reject bad data before build | `ValidateSite(site)`; `LoadSite(id)`; `ValidationReport` | Missing/corrupt site data blocks entry and shows `SCR-SYS-06`; no partial site starts | EditMode validator tests `TC-DAT-001..004`; build-time Python validator |
| Fit Board rule engine (`GAME-BOARD-01`) | Active sockets, validation matrix, completion, serializable `BoardState` | `ResolvePlacement(state,piece,socket)`; `IsComplete(state)`; events `BoardChanged` | Pure function; never fails; malformed placement returns refusal enum | EditMode rule table + 100-run determinism `TC-GP-001/017` |
| Transform service (`GAME-TRANSFORM-01`) | Rotate 90°, resize I/II, combine Triangles → Square, split Square → Triangles, invariants | `Rotate`, `Resize`, `Combine`, `Split` commands; `PieceState` | Refused with reason enum; no piece created/destroyed improperly | `TC-GP-002..005`; round-trip invariants |
| Shift service (`GAME-SHIFT-01`) | Design Shift socket-set switch, displaced pieces return, New Shape result | `TriggerShift(state, socket, piece)`; `ShiftResult` | Deterministic; no dead end; Undo snapshot covers whole shift | `TC-GP-007/008/017` |
| Session/state machine (`GAME-SESSION-01`) | `SYS-001..015`: explore, board, ShiftTransition, complete, memory beat, pause; snapshot stack for Undo/Reset/Restart | `Apply(action)`, `Undo`, `Reset`, `Restart`, `Pause` | Pause/background preserves board in memory; app kill restarts unfinished site from initial; completed progress safe | PlayMode `TC-GP-008/009`, `TC-PRF-002` |
| Shape Gate/form controller (`GAME-GATE-01`) | Five forms, unlock flags, gate matching, free switch, morph trigger | `SetForm(formId)`, `CanPass(gateId,formId)`, `OnFormChanged` | Locked form hidden; wrong form gives gentle prompt; no fail | `TC-GP-010/011` |
| Solution/hint service (`GAME-SOLUTION-01`) | Replay canonical solution, produce tiered hints, ghost step, "Place for me" | `Replay(site)`, `NextHint(state,tier)`, `ApplyHintStep(state)` | If data mismatch, hint service refuses and logs QA error; Reset available | `TC-DAT-002`, `TC-GP-014/015/017` |
| Progression/Album (`GAME-PROGRESSION-01`) | Site/chapter unlocks, form unlocks, 24 Album pages, tutorial flags, finale flag; reconciliation on load | `CompleteSite`, `IsSiteUnlocked`, `UnlockForm`, `DiscoverMemory`, `GetAlbum` | Idempotent; invalid save flags reconciled; unknown IDs ignored | `TC-PRG-001..005`, `TC-SAV-001..006` |
| Save (`GAME-SAVE-01`) | Atomic write, backup, version/migration, corruption recovery, debounced writes | `Save(data)`, `Load()`, `Migrate(old)`; events `SaveFailed`, `BackupUsed` | Storage full → retry/message; corrupted main → backup; both corrupt → safe reset dialog; never crashes | `TC-SAV-001..006`, `TC-UI-008` |
| Audio manager (`GAME-AUDIO-01`) | Music base/layers, crossfade, ducking, SFX pool/priority, mixer groups, audio focus, haptics | `PlayMusic`, `PlaySfx`, `PlayHaptic`, `Duck`, `SetMuted` | Missing audio asset → silent with visual fallback; audio focus restored; sound-off fully playable | `TC-AUD-001..005`, `TC-A11Y-004` |
| Analytics wrapper (`GAME-ANALYTICS-01`) | Consent gate, 25 `ANL-*` events, offline queue cap 200, dedupe, no PII; no-op adapter in tests | `Track(eventId, params)`, `SetConsent(bool)`, `Flush()` | Consent off → no-op and queue cleared; offline → queue capped, drop oldest; never blocks gameplay | Recorder adapter `TC-ANL-001..005` |
| Consent service (`GAME-CONSENT-01`) | Store opt-in choice default off, withdraw from Settings, respect offline | `GetConsent()`, `SetConsent(bool)` | Default off; rejecting never blocks play; saved atomically | `TC-ANL-001/002` |
| Localization (`GAME-LOCALIZATION-01`) | Key → string lookup, font fallback, 150 % text scale, plural/number formatting; English launch | `Get(key)`, `SetTextScale`, `SetLanguage` | Missing key → visible key in QA only; fallback font; no text baked in images | `TC-A11Y-007`, `TC-UI-005`, `TC-DAT-003` |
| UI manager (`GAME-UI-01`) | Screen stack, popup stack, back, focus order/restoration, 300 ms debounce, safe-area root | `Push(screen)`, `Pop()`, `ShowPopup(id)`, `Back()`, `SetFocus` | Rapid taps guarded; focus loss opens Pause; popup stack never traps input | `TC-UI-001..008`, `TC-A11Y-008` |
| Tutorial/hint coach (`GAME-TUTORIAL-01`) | TUT-001..012 prompts, skip/replay flag, assist pulse, hint card | `ShowTutorialStep`, `RequestHint`, `AdvanceHint`, `SetTutorialComplete` | Skippable/replayable; tutorial replay never duplicates Album pages; free hints never fail | `TC-TUT-001..005`, `TC-GP-014/015` |
| Camera rig (`GAME-CAM-01`) | Side framing per site, parallax factors, short pushes, reduced-motion static cuts | `EnterSite`, `FocusBoard`, `FocusSocket`, `ChapterReveal`, `SetReducedMotion` | Reduced motion cuts instantly; no camera motion on pause | `TC-ANI-001`, `TC-A11Y-006` |
| VFX director (`GAME-VFX-01`) | Combo steps 1–6, pickup/snap/transform/shift/restore VFX, particle pooling, flash caps, reduced-motion replacements | `PlayCombo(step)`, `PlayVfx(id)`, `SetReducedMotion(bool)` | Caps particles; hides on pause/background; no effect ever blocks input | `TC-ANI-004/005`, `TC-A11Y-005/006` |
| Error/diagnostics (`GAME-ERROR-01`) | Friendly error surface, sanitized codes, local logs, crash-safe state | `Report(code)`, `ShowRecovery(error)` | No raw error codes/PII; Retry/backup/safe restart; logs capped 100 KB | `TC-UI-008`, `TC-ANL-005` |
| Feature flags / kill switches | Local/compiled flags: analytics enable, chapter content package, hint thresholds, tutorial variant | `IFeatureFlags`; safe defaults | Unavailable flag → stable default (analytics off, previous content); no remote dependency | Flag tests in smoke suite |
| Ad system | `N/A — no ads (ASM-003)` | — | — | — |
| IAP system | `N/A — no purchases (ASM-003, child-directed)` | — | — | — |
| Notification system | `N/A — no notifications/retention (ASM-003)` | — | — | — |

**Scene loading:** `Boot` (persistent `AppRoot` services) → additive `MainMenu`, `WorldMap`, `Gameplay`; unload previous primary scene on transition. Async loads with 300 ms fade; `Gameplay` load ≤ 1.0 s. Object pooling for piece cards, sockets, particles, toasts; event subscriptions unsubscribed on scene unload; no per-frame allocations in gameplay hot paths (GC ≤ 1 KB/frame). Seed: no RNG in rules; cosmetic RNG seeded from build/session for QA only (seed logged in dev builds).

## 3. Save system

- **Saved data (save schema `v1`):** `schema_version=1`, `app_version`, `sites` map `{siteId: {completed: bool, result: STANDARD|NEW_SHAPE, attempts: int, best_time_ms: int, hints_used: int}}`, `album` map `{storyId: bool}`, `forms` map `{formId: bool}`, `tutorial_complete`, `tutorial_steps_seen`, `story_seen[STB]`, `finale_complete`, `settings` `{music, sfx, mute_all, haptics, reduced_motion, text_size, high_contrast}`, `consent` `{analytics: bool, decided: bool}`, `tutorial_variant`, `flags_consumed`, `last_screen` (safe map/menu only). No currency, no timers, no clock-dependent fields.
- **When saved:** after every site completion, memory beat unlock, form unlock, setting change, consent change, tutorial step flag or app pause; debounced 250 ms for rapid settings; site completion writes immediately. Unfinished board state is kept in memory only and is not saved; killing the app restarts the unfinished site from its initial board — no completed site/Album page is lost.
- **Atomic write:** serialize to `save.tmp` (UTF-8 JSON), fsync/close, replace `save.json`; before replace copy current valid `save.json` to `save.bak`; keep a `.tmp` cleanup on startup. Max save size 128 KB; writes rejected if serialized size exceeds 256 KB (corruption guard).
- **Corruption recovery:** on load, parse/validate `save.json` against schema + invariants; if invalid, load `save.bak` and show a friendly `SCR-SYS-06` notice ("We restored your last safe save."); if both invalid, show safe reset dialog (Start fresh / Exit) with no crash; keep corrupt files as `save.corrupt.<timestamp>` for QA (no PII).
- **Versioning and migration example:** `SaveMigrations.Migrate(json, fromVersion)` chain. Example `v1 → v2` (future): add `album_motif_seen` map default `{}` and rename `tutorial_complete` → `tutorial` `{complete: bool, skipped: bool}`; migration is pure, tested with a fixture `save_v1_fixture.json`; if `fromVersion > current`, refuse write and load read-only safe defaults with error dialog.
- **Invariant reconciliation on load (`TC-SAV-001`):** a completed site implies its Album page and story-seen flag; a chapter with any completed site requires prior sites completed (if not, keep highest valid prefix and mark later sites incomplete, log sanitized code); unlocked form requires its source site; `finale_complete` requires `LVL-04-06`; counts bounded (24 sites, 24 pages, 5 forms, 33 beats). This prevents save-tamper soft locks.
- **Clock manipulation:** no timers, streaks, daily rewards, energy or offline earnings exist; the save never reads the device clock for progression. `TC-SAV-006` changes the clock forward/back and confirms no change.
- **Offline/no-cloud:** 100% offline. No cloud save, account or login exists. Reinstall loses local progress unless the platform provides OS app backup (Android auto-backup / iCloud device backup may restore the local file; not guaranteed or required). Restore-purchases and cross-device sync are `N/A — premium offline, no accounts/IAP`.
- **Save tests:** `TC-SAV-001` normal round-trip; `TC-SAV-002` kill mid-write (temp + replace) → valid main or backup; `TC-SAV-003` corrupt main → backup; both corrupt → safe dialog; `TC-SAV-004` v1→v2 migration fixture; `TC-SAV-005` storage full / rapid saves / pause-resume; `TC-SAV-006` clock change/no effect; `TC-UI-008` error UI.

## 4. Determinism and repeatability

- **No physics-dependent outcomes.** Walking, gates and camera are kinematic presentation; the Fit Board is a pure state machine on integers/enums (`mechanics.md` §5). Unity physics does not decide placement, crossing, damage or completion; therefore the physics determinism plan is `N/A — deterministic rules only; no Rigidbody/Physics2D outcome path`.
- **Determinism approach:** pure `Game.Domain` reducer; action list + `SiteDefinition` → identical `BoardState` on all devices. No floats/enums tolerance. Undo snapshots are deep copies; shift returns pieces in ascending socket-ID order. Cosmetic RNG never touches domain state.
- **Test proof:** `TC-GP-017` runs 20 representative action sequences (including all 9 shift/finale sites plus combine/split/resize/undo) 100 times on two device classes and compares serialized state; Python `tools/verify_levels.py` replays all 24 canonical solutions on every build/CI.
- **Settled/stuck:** no physics settle detector. Defensive soft-lock detector: if board incomplete and no satchel/board piece can validly fill any active socket, log QA-only `board_stuck`, offer Reset/Hint; authored sites cannot reach this on the canonical path (validator).
- **Low FPS / resume:** logic frame-rate independent; animations presentation-only; on resume, cancel active drag, finish tween to end pose, restore audio/timers (none) cleanly.

## 5. Performance budgets (`ASM`; validate in Gate 6)

| Metric | Low-end Android (2 GB RAM) | Mid Android / iOS | High Android / iOS | Windows / macOS desktop | Notes |
|---|---|---|---|---|---|
| Target FPS | 60 target, never below 30 | 60 | 60 | 60 | Profile worst-case LVL-04-06 |
| Draw calls (worst case) | ≤ 80 | ≤ 100 | ≤ 120 | ≤ 140 | Sprite atlases + pooled VFX |
| Working memory | ≤ 300 MB | ≤ 400 MB | ≤ 500 MB | ≤ 600 MB | Unity profiler, no leak |
| Initial download / build size | ≤ 120 MB | ≤ 140 MB | ≤ 140 MB | ≤ 250 MB | Verify store/portal limits (`POL-*`) |
| Cold start time | ≤ 3.5 s | ≤ 3.0 s | ≤ 2.5 s | ≤ 2.5 s | To interactive Main Menu |
| Site load time | ≤ 1.0 s | ≤ 0.8 s | ≤ 0.6 s | ≤ 0.5 s | Gameplay scene + chapter group |
| Restart time | ≤ 1.0 s | ≤ 1.0 s | ≤ 0.8 s | ≤ 0.8 s | From tap Restart/Reset to playable |
| GC allocation per frame in gameplay | ≤ 1 KB | ≤ 1 KB | ≤ 1 KB | ≤ 1 KB | Zero in snap/drag hot path target |
| Texture memory | ≤ 160 MB | ≤ 200 MB | ≤ 240 MB | ≤ 320 MB | Atlases + chapter group |
| Audio memory | ≤ 40 MB | ≤ 40 MB | ≤ 40 MB | ≤ 60 MB | Stream music, compressed SFX |
| 30-minute soak | No leaks, stable FPS ≥ 30, memory within budget | Same, ≥ 45 FPS | Same, 60 FPS | Same, 60 FPS | Required before release; `TC-PRF-003` |

Additional: battery/heat check on low-end Android after 20 min; memory-warning callback frees inactive chapter atlas/audio and reloads on demand; WebGL context loss `N/A — no WebGL target`; Android low-memory kill follows save-on-pause/lifecycle rules (`TC-PLT-001`).

## 6. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Android (API 26+, target current required API `POL-001`) | AAB (release) / APK (dev); ≤ 120 MB download target; arm64-v8a + armeabi-v7a if size allows, else arm64 only (`POL-001` verify current policy) | 10–20 min, 2–4 sites | None gameplay; low-end uses lower particle cap/resolution scale | Touch; hardware keyboard supported | `N/A — no ads` | Atomic save on pause; back opens Pause first; low-memory kill restores completed progress (`TC-PLT-001`) |
| iOS (15+) | Xcode archive → App Store IPA; ≤ 140 MB target; verify current policy (`POL-005`) | 10–20 min | None gameplay | Touch; external keyboard focus supported | `N/A — no ads` | Safe-area/notch handled by `SafeAreaRoot`; audio interruption resumes; background save (`TC-PLT-002`) |
| Windows 10+ | x64 standalone build; ≤ 250 MB target | 20–40 min possible | None | Mouse + keyboard; no gamepad launch | `N/A — no ads` | Windowed/fullscreen, focus loss auto-pause, keyboard-only pass (`TC-PLT-003`) |
| macOS 12+ | Universal (Apple silicon + Intel) or arm64+x64; ≤ 250 MB target; notarization verify at build | 20–40 min possible | None | Mouse + keyboard | `N/A — no ads` | Same as Windows; Cmd-Q prompts safe save; no gamepad launch |

**Policy notes:** every platform limit references `registers/policy-register.md`; verify current platform policy at submission (OQ-014). No network features exist; airplane mode = normal play.

## 7. Build, CI, release and rollback

- **Versioning:** semantic `major.minor.patch+build` (e.g., `1.0.0+42`); build number monotonic; save `schema_version` independent of app version; artifact naming `perfect-block-fit_<platform>_<version>_<build>.<ext>`.
- **Build profiles:** Android (AAB release, dev APK), iOS (release archive, dev), Windows (x64 release, dev), macOS (universal release, dev). Keystores/signing certs stored in CI secret vault, never in repo.
- **CI pipeline (`ORG-PIPE-01` adopted via `CONFIGURE` later):** (1) compile + static checks; (2) EditMode tests (rules, transforms, shift, save fixtures, analytics recorder, site validator); (3) PlayMode smoke (boot→menu→map→preview→explore→board→complete→memory→map, pause, settings, consent, save resume); (4) content validation (`tools/validate_package.py` + `tools/verify_levels.py` + Unity site validator); (5) asset validation (dimensions, atlases, no `TEMP-ASSET`, missing refs); (6) build per target; (7) size check vs budgets; (8) upload artifact; (9) record evidence/logs. CI fails on any P0/P1 test failure or content invalid.
- **Release checklist/rollback:** build signed and smoke-tested on device matrix; store metadata/privacy/age rating complete (`release-legal.md`); versioned artifacts retained; rollback = republish previous store build + disable new local content flag; no remote content dependency. **Kill switches:** local feature flags for analytics, chapter package, hint thresholds, tutorial variant; safe default = previous stable behavior. **No forced update mechanism.**
- **Debug/cheat menu (QA only):** `DebugOverlay` enabled only when `DEVELOPMENT_BUILD || UNITY_EDITOR || QA_CHEATS` define is set; lists: unlock all sites, unlock all forms, mark Album complete, teleport to next site, instant complete board, show board state JSON, add invalid placement, trigger save error, simulate low memory, toggle 150 % text, log solution steps. **Release strip proof:** build script defines `QA_CHEATS` off; CI `TC-BLD` grep checks compiled assembly for `DebugOverlay` symbols and release smoke confirms menu unreachable; release checklist item before upload. (Tests: `TC-ETH-001`, `TC-REL-001`.)
- **Coding standards:** C# nullable enabled where practical; one public type per file; namespaces `PerfectBlockFit.*`; no magic numbers in rules (constants in domain config); no unused assets; no PII logs; error handling via result enums at domain boundary and `GAME-ERROR-01` at UI; code review before merge; architecture decisions in `decision-log.md`. Third-party packages + licences recorded in `release-legal.md` §5.5.

## 8. Technical acceptance criteria

- [x] Unity version, render pipeline, packages and reproducible build steps are recorded (§1, §7).
- [x] Every system has responsibility, interface, failure/offline behaviour and test hook (§2).
- [x] Ads, purchases, analytics, consent and notifications are behind interfaces / marked N/A; core gameplay never depends on optional services (§2).
- [x] Save is atomic with backup, version number and migration; clock manipulation handled (§3).
- [x] Physics determinism approach is honest and testable (`N/A — deterministic rules only`, §4).
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size and 30-minute soak (§5).
- [x] Platform adaptation table covers every target platform; policy entries exist (§6, `policy-register.md`).
- [x] Debug/cheat menu is listed and release-strip proof specified (§7).
- [x] Multiplayer is not requested; no networking is designed (`module-activation.md`).
- [ ] Build verification (compile, tests, profiling, save kill tests, CI) — **HOLD until Unity project and build exist**.

**Compliance note:** this file owns the Unity baseline, architecture/system contracts, save format, determinism, performance budgets, platform adaptation and build/CI plan. Rules come from `mechanics.md`; content from `levels.md`; screen/canvas plan from `screens-and-ui.md`; privacy from `analytics-privacy.md`/`release-legal.md`. All technical requirements are `Specified`; measured verification remains `HOLD`.
