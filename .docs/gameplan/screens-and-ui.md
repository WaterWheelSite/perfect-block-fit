# UI, Screens and Design System

Owner module: `modules/ui-and-screens.md`. Visual depth rules are applied from `art-assets.md` §2 (2.5D look); motion IDs from `animation-audio.md`; measurable accessibility rules from `accessibility-localization.md`; screen-adjacent feedback from `reward-map.md`.

## 1. Screen map and flow

| Screen ID | Name | Type | Purpose |
|---|---|---|---|
| `SCR-BOOT-01` | Splash / Loading | Full screen | Brand splash, asset load, save check |
| `SCR-MENU-01` | Main Menu | Full screen | Continue/Play, Album, Settings, How to Play, Credits |
| `SCR-MAP-01` | Chapter Map | Full screen | Four chapter paths, 24 nodes, next-site preview |
| `SCR-MAP-02` | Site Preview | Full screen | Goal, piece count, story teaser, Enter Site |
| `SCR-PLAY-01` | Explore | Gameplay scene | Walk, collect, shape-shift gates, enter Fit Board |
| `SCR-PLAY-02` | Fit Board | Gameplay scene | Drag, rotate, resize, combine/split, place, undo, hint |
| `SCR-PLAY-03` | Memory Beat | Overlay | Two-line memory text, Skip/Continue |
| `SCR-PLAY-04` | Site Complete | Overlay | Restoration summary, result type, Album page, Next |
| `SCR-PLAY-05` | Hint Card | Overlay | Three-tier hint + Place for me |
| `SCR-PLAY-06` | Epilogue | Overlay | Finale result + epilogue text + credits/album |
| `SCR-MENU-02` | Belonging Album | Full screen | 24 memory pages grid (0/24 silhouettes) |
| `SCR-MENU-03` | Album Detail | Full screen | One page: piece badge, motif, memory, Replay |
| `SCR-SYS-01` | Pause | Overlay | Resume, Restart Site, Settings, How to Play, Quit to Map |
| `SCR-SYS-02` | Settings | Overlay | Audio, haptics, motion, text size, high contrast, consent |
| `SCR-SYS-03` | Privacy & Consent | Overlay | Analytics opt-in (default off), reject as easy as accept |
| `SCR-SYS-04` | How to Play | Overlay | Control reference + tutorial replay selector |
| `SCR-SYS-05` | Credits | Overlay | Credits, licences, version/build |
| `SCR-SYS-06` | Save / Error | Overlay | Retry save, continue with backup, safe restart |
| `SCR-SYS-07` | Confirm Dialog | Modal | Restart site / quit confirmation (only when needed) |

**Not applicable (not built, no blank screens):** Shop/Purchase/Restore — `N/A — premium one-off, no IAP`; Ad offer/Interstitial/Banner — `N/A — no ads`; Daily Reward/Daily Puzzle/Events/Notifications — `N/A — no retention or live ops`; Rate prompt — `N/A — no in-game rating prompt`; Language screen — `N/A — English-only launch`; Parent Gate — `N/A — no purchases or external links; re-open if an external support link is added`; Offline popup — `N/A — fully offline game, covered by SCR-SYS-06 for save/asset errors`.

**Flow diagram (text):**

```text
BOOT-01
  ├─ existing save ───────────────► MENU-01 (Continue highlighted)
  └─ no save ─────────────────────► MENU-01 (Play highlighted)
MENU-01
  ├─ Continue/Play ───────────────► MAP-01
  ├─ Belonging Album ─────────────► MENU-02 ─► MENU-03 ─► PLAY-03 (replay beat, read-only) ─► MENU-03
  ├─ Settings ────────────────────► SYS-02 ─► SYS-03 (consent)
  ├─ How to Play ─────────────────► SYS-04 ─► tutorial replay → PLAY-01
  └─ Credits ─────────────────────► SYS-05
MAP-01 ─► node tap ─► MAP-02 ─► Enter Site ─► PLAY-01 ─► anchor ─► PLAY-02
PLAY-02 ─► Hint ─► PLAY-05 (overlay, back closes)
PLAY-02 ─► complete ─► PLAY-04 ─► PLAY-03 (memory) ─► PLAY-04 summary ─► MAP-01 / next MAP-02
PLAY-01 / PLAY-02 / MAP-01 ─► Pause/Back ─► SYS-01 ─► Resume / SYS-02 / SYS-04 / Restart (SYS-07) / Quit to Map
PLAY-06 (only after LVL-04-06) ─► MAP-01 or CREDITS (SYS-05)
SYS-02 ─► Settings done / back ─► parent screen
```

**Back / escape / Android back / focus-loss rules:**
- Back closes the top popup first (`Hint`, `Pause`, `Confirm`, `Error`), then returns to the parent screen. In gameplay, Back opens `SCR-SYS-01` Pause and never instantly discards board state.
- Android back: same as Back; on `SCR-MENU-01` exits app after native confirmation; on `SCR-MAP-01` returns to Menu; on Boot ignored until load ends.
- Desktop `Esc` maps to Back; window close is handled by the OS; focus loss opens Pause automatically and ducks audio.
- Quit/restart confirmation (`SCR-SYS-07`) appears only when a board has unsaved in-memory work and the action would discard more than one action; Reset has no confirmation because it is undoable. Completed sites, Album pages and form unlocks are never lost.
- No purchase, consent, or parent-gate paths exist beyond `SCR-SYS-03`.

## 2. Screen specifications

Each screen lists its elements with real asset IDs; all animation/sound/analytics IDs resolve in `animation-audio.md` / `analytics-privacy.md`.

### `SCR-BOOT-01` — Splash / Loading
| Field | Content |
|---|---|
| Purpose / REQs | Brand, load core assets, check save; REQ-019, REQ-021 |
| Preconditions | App launch |
| Layout | Top/middle: centred logo `AST-UI-002` at 55 % width; bottom: thin progress bar + 12 px caption safe-area 48 px |
| Elements | `AST-UI-002`, `AST-UI-020` loading bar, `AST-UI-050` spinner; version text key `ui.boot.version` |
| States | Loading (indeterminate then 0–100 %), Ready, Error → `SCR-SYS-06` |
| Actions | Auto-advance to `SCR-MENU-01`; no input needed; taps ignored until ready |
| Animations in/out | `ANM-UI-001` fade in 300 ms; `ANM-UI-002` logo pop 220 ms; fade out 200 ms |
| Sounds | `MUS-001` starts quietly; `SFX-UI-001` only if user taps skip (no skip needed) |
| Back behaviour | Ignored while loading; Android back exits |
| Edge cases | Slow storage → progress stalls > 4 s shows "Getting the pieces ready…" text; no network |
| Accessibility | Logo has alt key; progress announced ("Loading, 60 percent"); reduced-motion static fade only |
| Analytics | `ANL-001 app_open`, `ANL-002 first_open` only when analytics consent is already on; otherwise nothing fires |

### `SCR-MENU-01` — Main Menu
| Field | Content |
|---|---|
| Purpose / REQs | Continue or start, reach Album/Settings/Help/Credits; REQ-011, REQ-014, REQ-020 |
| Preconditions | Boot complete |
| Layout | Lower-middle: largest Continue/Play primary button (560×112, centre); above it title logo `AST-UI-002`; bottom row: Album, Settings, How to Play, Credits icon/text buttons; top-right sound toggle `AST-UI-038`; top-left no ads/currency badges |
| Elements | `AST-UI-002`, `AST-UI-010..015` buttons, icons `AST-UI-030/033/034/038`, map preview `AST-ENV-101..104` as layered backdrop, Patch `AST-CHAR-001` idle |
| States | First run (Play), returning (Continue + progress "12/24 pages"), all normal/hover/focus/pressed; no disabled except none |
| Actions | Play/Continue → `SCR-MAP-01`; Album → `SCR-MENU-02`; Settings → `SCR-SYS-02`; How to Play → `SCR-SYS-04`; Credits → `SCR-SYS-05`; sound toggle → `CTRL-17` |
| Animations in/out | `ANM-UI-001` in 300 ms; Patch `ANM-CHAR-001` idle loop; backdrop `ANM-AMB-001..004`; out fade 200 ms |
| Sounds | `MUS-001`; `SFX-UI-001` on actions; `SFX-UI-003` toggle |
| Back behaviour | Android back opens native exit confirmation; desktop close exits |
| Edge cases | Rapid taps debounce 300 ms; no save → Play starts new session; corrupt save → `SCR-SYS-06` before menu continues |
| Accessibility | Focus starts on primary button; tab order primary → album → settings → help → credits → sound; labels/roles; contrast tokens §5; reduced-motion removes backdrop drift |
| Analytics | `ANL-005 menu_action` (action) if consented; `ANL-007 level_start` when a site opens |

### `SCR-MAP-01` — Chapter Map
| Field | Content |
|---|---|
| Purpose / REQs | Show 4 chapters/24 nodes, progress, next site; REQ-012, REQ-013 |
| Preconditions | Save loaded |
| Layout | Full-screen 4-chapter horizontal scroll; each chapter 6 nodes along a curved path; top-left Back to Menu; top-right Album + Settings; bottom centre "Next Site" card with node title + Enter; safe-area 48 px |
| Elements | Chapter layers `AST-ENV-101..134`, nodes `AST-UI-040..044`, Patch marker `AST-CHAR-001`, progress pill `ui.map.pages` (e.g. "12/24"), buttons `AST-UI-010/014/016`, icons `AST-UI-030/033/034` |
| States | Node locked (grey + lock icon + reason), available (pulse), current (Patch marker), complete (restored motif), New Shape complete (prism seal); chapter locked/current/complete; scroll at ends |
| Actions | Tap node → `SCR-MAP-02`; Back → `SCR-MENU-01`; Album → `SCR-MENU-02`; Settings → `SCR-SYS-02`; Next Site → `SCR-MAP-02` |
| Animations in/out | `ANM-MAP-006` ambient drift; `ANM-MAP-001/002/003/004/005`; `ANM-UI-001` in |
| Sounds | `MUS-002`; `SFX-UI-001`, `SFX-UI-007` locked |
| Back behaviour | Back/Android back → `SCR-MENU-01` |
| Edge cases | Locked node tap shows requirement (e.g. "Complete 6/6 sites in The Empty Space"), never a purchase prompt; rapid taps debounce; 4-chapter scroll clamps |
| Accessibility | Nodes are labelled "LVL-01-01 The First Loose Piece, complete, Standard"; keyboard arrows move nodes, Enter selects; reduced motion stops `ANM-MAP-006` |
| Analytics | `ANL-006 chapter_start`; `ANL-007 level_start` on enter |

### `SCR-MAP-02` — Site Preview
| Field | Content |
|---|---|
| Purpose / REQs | Pre-level goal preview, truthful reward; REQ-012, REQ-015 |
| Preconditions | Unlocked site selected |
| Layout | Left 45 %: site illustration from chapter layers; right 55 %: title, place, piece count, goal sentence, story teaser (no spoiler), best result; bottom: Enter Site primary + Back secondary |
| Elements | `AST-UI-021` popup panel, `AST-UI-060..065` family badges, `AST-UI-010/014`, chapter layer art, `AST-CHAR-001` |
| States | First visit ("New"), replay ("Completed — Standard" / "Completed — New Shape"), locked excluded; Enter always enabled for unlocked site |
| Actions | Enter Site → `SCR-PLAY-01`; Back → `SCR-MAP-01` |
| Animations in/out | `ANM-UI-002` in 220 ms; `ANM-UI-003` out 160 ms |
| Sounds | `MUS-002`; `SFX-UI-001`, `SFX-UI-002` |
| Back behaviour | Back → `SCR-MAP-01` |
| Edge cases | Long titles wrap 2 lines; unknown/unlocked mismatch returns to map; no timers, no ad offer, no "limited time" |
| Accessibility | Reads title, goal, piece count, first-completion reward truthfully; focus on Enter Site; 150 % text wraps |
| Analytics | `ANL-007 level_start` only when Enter Site pressed |

### `SCR-PLAY-01` — Explore
| Field | Content |
|---|---|
| Purpose / REQs | Side-view exploration, collect, shape-shift gates, enter board; REQ-002, REQ-010, REQ-011 |
| Preconditions | Enter Site from preview / resume |
| Layout | World fills 16:9; bottom-left: move arrows (two 72 dp buttons); bottom-centre: form bar chips (`AST-UI-060..065` style, 64 dp) from unlocked forms; bottom-right: context prompt (Collect / Fit); top-left Pause; top-right Hint (only when gate hint available) |
| Elements | Chapter layers `AST-ENV-101..134`, Patch `AST-CHAR-001..005`, NPC `AST-CHAR-006..010`, loose piece nest `AST-OBJ-040`, pieces `AST-OBJ-001..008`, gates `AST-OBJ-030..033`, pressure plate `AST-OBJ-041`, board anchor `AST-OBJ-020..023`, form chips `AST-UI-060..065` |
| States | Idle/walk, near piece (Collect prompt), gate closed/matching (pass), board anchor near, story beat pending, paused |
| Actions | Move `CTRL-01`, Collect `CTRL-02`, Form `CTRL-03`, Enter board `CTRL-04`, Pause `CTRL-13` |
| Animations in/out | `ANM-CHAR-002` walk, `ANM-CHAR-003` morph, `ANM-OBJ-002` pickup, `ANM-CAM-001` board enter, ambient `ANM-AMB-*` |
| Sounds | Chapter `MUS-003/005/006/007`; `SFX-CHAR-001..009`; `SFX-GP-001/010`; `SFX-UI-004` |
| Back behaviour | Back opens `SCR-SYS-01` Pause; board/session state preserved |
| Edge cases | Both arrows cancel; Collect double tap idempotent; locked form hidden; wrong form bumps gently; background cancels movement and saves completed state |
| Accessibility | Touch targets ≥ 64 dp; keyboard A/D or arrows, E/Space collect, 1–4 forms, F/Enter board, Esc pause; prompts have text + icon + sound-off visual cue |
| Analytics | `ANL-008 piece_collected` (per piece), `ANL-010 hint_used` if gate hint; no location/PII |

### `SCR-PLAY-02` — Fit Board
| Field | Content |
|---|---|
| Purpose / REQs | Core puzzle board; REQ-001..REQ-009, REQ-015 |
| Preconditions | Entered from Explore anchor |
| Layout | Top 10 %: title + pause; centre 62 %: 6×4 board (`AST-OBJ-020..023`) with sockets on grid; bottom 28 %: satchel tray (`AST-OBJ-042`) horizontally scrollable; right-side action bar: Rotate, Size, Combine/Split, Undo, Reset, Hint (64 dp); left: filled count "2/5" |
| Elements | Sockets `AST-OBJ-010..016`, pieces `AST-OBJ-001..008`, tray `AST-OBJ-042`, action icons `AST-UI-030..037`, buttons `AST-UI-010..017`, hint card `SCR-PLAY-05`, blueprint overlay `AST-OBJ-022`, form bar compact if needed |
| States | Idle, piece selected, dragging, invalid highlight, transform animating, ShiftTransition (input locked), Complete (input locked), locked-whole-only disabled state |
| Actions | Select/drag `CTRL-05/06`, Rotate `CTRL-07`, Size `CTRL-08`, Combine/Split `CTRL-09`, Undo `CTRL-10`, Reset `CTRL-11`, Hint `CTRL-12`, Pause `CTRL-13` |
| Animations in/out | `ANM-OBJ-001..012`, `ANM-VFX-001..006`, `ANM-CAM-001/002`, `ANM-UI-002` for hint; no stuck half states (interrupt rules in `animation-audio.md`) |
| Sounds | Chapter music; `SFX-GP-002..009/011/012`; `SFX-UI-009..011`; `MUS-004` layer when combo ≥ 3 |
| Back behaviour | Back opens `SCR-SYS-01` Pause; board state preserved in memory |
| Edge cases | Rapid taps debounced 120 ms for transforms/300 ms for navigation; drop outside returns; multi-touch first pointer only; invalid never loses piece; Shift locks 700 ms; Undo after Shift restores blueprint |
| Accessibility | Every socket announces family/size/rotation/belonging rule; keyboard Tab to cards/sockets, Enter place, R/T/C/Z/H shortcuts; colour + shape badge + pattern; 150 % text; reduced motion removes tweens/particles; sound-off visual cue for every state |
| Analytics | `ANL-009 board_enter`, `ANL-010 hint_used`, `ANL-011 undo_used`, `ANL-012 reset_used`, `ANL-013 placement_invalid`, `ANL-014 combine_used`, `ANL-015 split_used`, `ANL-016 design_shift`, `ANL-017 level_complete` |

### `SCR-PLAY-03` — Memory Beat
| Field | Content |
|---|---|
| Purpose / REQs | Deliver the 2-line Story Piece memory; REQ-013, REQ-014 |
| Preconditions | Site completion with Story Piece placed (first time) or Album replay |
| Layout | Centred caption panel `AST-UI-021` (max 760 px wide) over dimmed restored scene 32 %; top: memory title + piece family badge; body 2 lines; bottom-right Continue + Skip (both 48 dp min) |
| Elements | `AST-UI-021`, `AST-UI-060..065`, `AST-UI-050..054` motif, `AST-UI-010/014`, `AST-VFX-010` wisp |
| States | Entering, typing/fade optional (text always fully shown within 400 ms), replay read-only |
| Actions | Continue `CTRL-14`; Skip `CTRL-14`; Back does not dismiss without saving page (page already saved) |
| Animations in/out | `ANM-UI-002` 220 ms; `ANM-VFX-007` 1200 ms; `ANM-UI-003` 160 ms |
| Sounds | 150 ms quiet dip then `SFX-OBJ-005`; `MUS-010` 2 bars; `SFX-UI-014` skip |
| Back behaviour | Closes overlay to `SCR-PLAY-04` summary; page remains unlocked |
| Edge cases | Long 150 % text scrolls inside panel; replay from Album returns to `SCR-MENU-03`; no auto-advance timer |
| Accessibility | Text always captioned; screen reader reads title + two lines + speakers; focus on Continue; Skip has equal visibility; reduced motion static card |
| Analytics | `ANL-018 story_beat_seen` on display (once per beat visit) |

### `SCR-PLAY-04` — Site Complete
| Field | Content |
|---|---|
| Purpose / REQs | Clear closure: restoration result, memory page, next step; REQ-007, REQ-013 |
| Preconditions | Restoration sequence finished / memory beat dismissed |
| Layout | Top: site title + result pill ("Restored — Standard" or "Restored — New Shape"); middle: restored illustration + Album page preview; bottom: Next Site primary (if any), Map secondary, Replay secondary |
| Elements | `AST-UI-021`, `AST-UI-043/044`, `AST-UI-050..054`, `AST-UI-010/014`; restored chapter layer backdrop |
| States | First complete vs replay (replay shows "Completed again" but awards no duplicate page) |
| Actions | Next Site → `SCR-MAP-02` next unlocked; Map → `SCR-MAP-01`; Replay → `SCR-PLAY-02` initial board; no shop/ad |
| Animations in/out | `ANM-END-001` before overlay, `ANM-UI-002` 220 ms; `ANM-UI-003` |
| Sounds | `MUS-004`/chapter music returns; `SFX-GP-011`; `SFX-UI-001/002` |
| Back behaviour | Back → `SCR-MAP-01` (never replays automatically) |
| Edge cases | Finale routes Next to `SCR-PLAY-06`; chapter end plays `DM-012` before returning to map; no countdown or bonus timer |
| Accessibility | Result pill read aloud; focus on Next Site; reduced motion static restored card; all info text + icons |
| Analytics | `ANL-017 level_complete` once (result, hints_used, time_ms, site_id) |

### `SCR-PLAY-05` — Hint Card
| Field | Content |
|---|---|
| Purpose / REQs | Truthful 3-tier hint; REQ-015 |
| Preconditions | Hint button tapped, assist pulse tapped, or gate locked |
| Layout | Docked card above action bar (max 720×220) or modal on small screens; text 1–3 short lines; tier dots 1–3; buttons: Close, Next Hint (cycles), Place for me (tier 3 only, if a step is available) |
| Elements | `AST-UI-021`, `AST-UI-030`, `AST-UI-070/071`, `AST-OBJ-017` ghost, `AST-UI-010/014/016` |
| States | Tier 1/2/3; loading never (local); no-ad fallback N/A; Place for me disabled when no canonical step |
| Actions | Next Hint, Place for me (`CTRL-12`), Close/Back |
| Animations in/out | `ANM-UI-002` 180 ms, `ANM-UI-003` 160 ms, `ANM-TUT-001/002` hand/arrow |
| Sounds | `SFX-UI-009` v1–v2; `SFX-UI-004/005` |
| Back behaviour | Back closes the card and returns to `SCR-PLAY-02` |
| Edge cases | Tier wraps 3→1; hint resets on site change or valid placement; rapid taps debounce 300 ms; no purchase, no ad, no "watch video" |
| Accessibility | Text + icon + position; keyboard H cycles, Enter activates focused button; reduced motion static highlight; screen reader reads tier + text |
| Analytics | `ANL-010 hint_used` (tier, site_id, step_index, via_place_for_me) |

### `SCR-PLAY-06` — Epilogue
| Field | Content |
|---|---|
| Purpose / REQs | Finale result and hopeful closure; REQ-014, REQ-029 |
| Preconditions | `LVL-04-06` completed and `STB-032` shown |
| Layout | Full-screen illustration card (`AST-STORE-002`-style frame with open Frame mosaic), `STB-033` two lines, completion stats (24/24 sites, 24/24 Album), buttons: Return to Map, Belonging Album, Credits |
| Elements | Chapter 4 restored layers, `AST-UI-021`, `AST-UI-010/014`, `AST-VFX-012`, `AST-UI-060..065` frame mosaic placeholders? (mosaic uses art) |
| States | First finale vs revisits (revisit from Credits/Album shows same card via map complete state) |
| Actions | Return to Map, Album, Credits; no New Game+ or purchase prompt |
| Animations in/out | `ANM-END-003` 4200 ms (skippable after 1.2 s); `ANM-UI-002/003` |
| Sounds | `MUS-009` epilogue theme; `SFX-OBJ-006` |
| Back behaviour | Back → `SCR-MAP-01` (finale state remains complete) |
| Edge cases | App killed during epilogue: finale completion already saved; epilogue shown again from map's Heart node |
| Accessibility | Static illustration + full text alternative; reduced motion static; focus on Return to Map; 150 % text scroll |
| Analytics | `ANL-019 finale_complete` once (attempt_index, hints_used, time_ms) |

### `SCR-MENU-02` — Belonging Album
| Field | Content |
|---|---|
| Purpose / REQs | 24 memory pages collection with partial progress visible; REQ-013 |
| Preconditions | Any time after Boot |
| Layout | Top bar: Back, title, "0/24 pages" counter; 4×6 grid of page cards (portrait cards 280×360 at 1080p) scrollable vertically; locked cards show silhouette + "Memory waits here"; unlocked cards show motif + piece badge + title |
| Elements | `AST-UI-023` card frame, `AST-UI-050` page frame, `AST-UI-051..054` motifs, `AST-UI-060..065` badges, `AST-UI-010/014/016` |
| States | Locked, unlocked, selected/hover/focus, replaying; empty state impossible (0/24 shows silhouettes from start) |
| Actions | Tap card → `SCR-MENU-03`; Back → parent (Menu or Map); scroll drag/wheel/keys |
| Animations in/out | `ANM-UI-001` in; `ANM-UI-008` page preview; no tab control on this screen |
| Sounds | `MUS-002`; `SFX-UI-001`, `SFX-UI-013` on open |
| Back behaviour | Back → parent screen (`SCR-MENU-01` or `SCR-MAP-01`) |
| Edge cases | Locked card tap shakes softly (`ANM-OBJ-009`-style, no scold) and points to site on map; rapid taps debounce; long titles wrap 2 lines |
| Accessibility | Cards labelled "Page 7 of 24, locked/unlocked"; keyboard grid navigation arrows + Enter; 48 dp targets; no colour-only state (lock icon + text) |
| Analytics | `ANL-020 album_open` (pages_unlocked, consented) |

### `SCR-MENU-03` — Album Detail
| Field | Content |
|---|---|
| Purpose / REQs | Read/replay one memory; REQ-013 |
| Preconditions | Unlocked page selected in Album |
| Layout | Left: large piece badge + chapter motif illustration (45 %); right: memory title, place/site name, exact two-line text, Replay Memory button, Back |
| Elements | `AST-UI-050`, `AST-UI-051..054`, `AST-UI-060..065`, `AST-UI-010/014`, `AST-UI-021` |
| States | Unlocked; no locked variant (excluded) |
| Actions | Replay → `SCR-PLAY-03` read-only; Back → `SCR-MENU-02` |
| Animations in/out | `ANM-UI-008` flip 420 ms; `ANM-UI-001` |
| Sounds | `MUS-002` or `MUS-010` on replay; `SFX-UI-013` |
| Back behaviour | Back → `SCR-MENU-02` |
| Edge cases | Replay does not set new save flags; long text wraps; no external links |
| Accessibility | Screen reader reads full page; Replay labelled "Replay memory STB-015"; 150 % text fits via scroll; no motion required |
| Analytics | `ANL-018 story_beat_seen` on replay (optional, consented) |

### `SCR-SYS-01` — Pause
| Field | Content |
|---|---|
| Purpose / REQs | Safe pause/exit; REQ-009, REQ-020 |
| Preconditions | Pause/Back from gameplay or map |
| Layout | Modal panel `AST-UI-021` 720×760: title "Paused", Resume primary, Restart Site secondary, Settings, How to Play, Quit to Map secondary |
| Elements | `AST-UI-021`, `AST-UI-010/014/016`, icons `AST-UI-034/035/036` |
| States | In-board (Restart Site visible), in-map (Restart Site hidden), after completion (Resume hidden, Quit to Map primary) |
| Actions | Resume → parent; Restart Site → `SCR-SYS-07` if board has >1 action, else immediate; Settings → `SCR-SYS-02`; How to Play → `SCR-SYS-04`; Quit to Map → `SCR-SYS-07` if unfinished board; all analytics none except setting |
| Animations in/out | `ANM-UI-002` 220 ms, `ANM-UI-003` 160 ms; gameplay ambient paused |
| Sounds | `SFX-UI-004` open, `SFX-UI-005` close; music ducks −8 dB |
| Back behaviour | Back resumes (closes top popup) |
| Edge cases | Double tap confirm guarded 300 ms; pause during Shift locks animation but accepts Resume; app background auto-opens Pause |
| Accessibility | Focus on Resume; labels/roles; keyboard Esc resumes; reduced motion instant panel |
| Analytics | No analytics event for pause/resume (avoid noise) |

### `SCR-SYS-02` — Settings
| Field | Content |
|---|---|
| Purpose / REQs | Audio, haptics, motion, text, contrast, consent; REQ-018, REQ-020, REQ-022 |
| Preconditions | From Menu, Pause, or Map |
| Layout | Modal panel 820×900 scrollable: sections Audio (Music slider, SFX slider, Mute all), Feel (Haptics toggle, Reduced Motion toggle), Reading (Text size 100/150 %, High contrast toggle), Privacy (Privacy & Consent button), Help (How to Play), Done |
| Elements | `AST-UI-021`, `AST-UI-018/019` toggles, `AST-UI-010/014`, `AST-UI-038` sound icon, `AST-UI-034` settings icon |
| States | Default, changed (saved immediately), focus/hover/pressed, disabled N/A; haptics toggle hidden/disabled if platform unsupported (with label) |
| Actions | Toggle/slider `CTRL-17`; Privacy → `SCR-SYS-03`; How to Play → `SCR-SYS-04`; Done/Back → parent |
| Animations in/out | `ANM-UI-002/003`; `ANM-UI-005` focus |
| Sounds | `SFX-UI-003` toggle; `SFX-UI-001/002`; music sample updates live |
| Back behaviour | Back saves and closes to parent |
| Edge cases | Slider drag doesn't trigger navigation; rapid toggles debounce 100 ms; settings persist immediately even if app killed |
| Accessibility | All controls keyboard reachable; sliders adjustable with arrows; focus order top-to-bottom; 48 dp; state announced ("Reduced motion, on") |
| Analytics | `ANL-023 setting_changed` (setting, value; no PII) |

### `SCR-SYS-03` — Privacy & Consent
| Field | Content |
|---|---|
| Purpose / REQs | Analytics opt-in consent, default off; REQ-022, ETH-030 |
| Preconditions | From Settings or first launch only if local policy requires a notice; game fully playable without opening |
| Layout | Modal panel 800×760: plain-language heading "Help improve Perfect Block Fit?"; bullets: what is counted (site starts/completions, hints, settings, app errors), what is never collected (name, email, contacts, location, advertising ID); two equal buttons: "Share anonymous play data" (accept) and "Keep it off" (reject); link-free text; Done |
| Elements | `AST-UI-021`, `AST-UI-018/019` consent toggle, `AST-UI-010/014`, `AST-UI-036` |
| States | Off (default), On, changed/accepted/rejected; no loading; no network required to choose |
| Actions | Accept → saves consent `true` + enables wrapper; Reject → saves `false`, clears queue; Back = Reject behaviour if no prior choice (never blocks play) |
| Animations in/out | `ANM-UI-002/003` |
| Sounds | `SFX-UI-003`, `SFX-UI-001/002` |
| Back behaviour | Without prior choice, Back keeps analytics off and returns; never blocks play |
| Edge cases | Rapid taps debounce 300 ms; offline choice persists; withdrawal clears queued events; child-directed mode shows same minimal set and no tracking |
| Accessibility | Full text keyboard/screen-reader; equal prominence and size for accept/reject; focus starts on "Keep it off" (safe default); no dark pattern |
| Analytics | `ANL-024 consent_changed` — local audit log; transmitted only while consent is on and never used to track before a choice |

### `SCR-SYS-04` — How to Play
| Field | Content |
|---|---|
| Purpose / REQs | Control reference, tutorial replay, accessibility variants; REQ-016, REQ-020 |
| Preconditions | From Menu, Pause, Settings |
| Layout | Two-column scroll: left: controls diagram (touch + keyboard) with `AST-UI-070/071`; right: rules summary (fit matrix, rotate, resize, combine/split, form gates, Shift) + tutorial replay chips (`TUT-001`..`TUT-012`, grouped by first 10 sites) |
| Elements | `AST-UI-021`, `AST-UI-070/071`, `AST-UI-060..065`, `AST-UI-010/014` |
| States | Default, tutorial replay selected; no locked state |
| Actions | Replay Tutorial → starts the chosen tutorial site in replay mode; Back/Done → parent |
| Animations in/out | `ANM-UI-002/003`; hand/arrow loops `ANM-TUT-001/002` |
| Sounds | `SFX-UI-001/002`; no voice |
| Back behaviour | Back closes to parent |
| Edge cases | Scroll clamps; tutorial replay never overwrites completed progress or awards duplicate Album pages |
| Accessibility | Text + icons for every control; keyboard shortcuts listed; reduced-motion stops hand bounce; 150 % text scroll |
| Analytics | `ANL-022 tutorial_complete` on replay finish; no separate tutorial_replay event |

### `SCR-SYS-05` — Credits
| Field | Content |
|---|---|
| Purpose / REQs | Attribution, licences, version; REQ-027, REQ-028 |
| Preconditions | From Menu or Epilogue |
| Layout | Scrollable centred panel: game title, design/art/audio credits, font licences (Fraunces, Nunito Sans — SIL OFL 1.1), engine/package credit, version/build, "Thank you for helping Forma belong." |
| Elements | `AST-UI-002`, `AST-UI-021`, `AST-UI-010/014` |
| States | Default; no links requiring a browser (text only) |
| Actions | Back/Done → parent |
| Animations in/out | `ANM-UI-001`; subtle scroll only |
| Sounds | `MUS-009` excerpt; `SFX-UI-002` |
| Back behaviour | Back → parent |
| Edge cases | No external URLs without parent gate; long text wraps; no live service credits |
| Accessibility | Screen-reader headings; keyboard scroll; no essential content in images |
| Analytics | none |

### `SCR-SYS-06` — Save / Error
| Field | Content |
|---|---|
| Purpose / REQs | Friendly recovery from save/asset errors; REQ-021 |
| Preconditions | Save write/load error, asset load failure, backup used |
| Layout | Modal `AST-UI-021`: plain message key (no raw error codes), three actions max: Retry (primary), Continue with backup (if available), Safe Restart (secondary) |
| Elements | `AST-UI-021`, `AST-UI-010/014/016` |
| States | Save failed, main corrupt/backup loaded, both corrupt, asset retry |
| Actions | Retry `CTRL-16`; Continue with backup; Safe Restart; Back closes only if game state is safe |
| Animations in/out | `ANM-UI-002/003`; no shake |
| Sounds | `SFX-UI-008` soft error; no harsh buzzer |
| Back behaviour | Back closes error only if state is safe, else disabled with label |
| Edge cases | Storage full → retry keeps session alive; repeated failure after 3 retries offers Continue with backup; no data sent anywhere |
| Accessibility | Error text plain, no jargon; focus on Retry; screen-reader reads message + available actions |
| Analytics | `ANL-025 error_logged` (sanitized code, no PII) |

### `SCR-SYS-07` — Confirm Dialog
| Field | Content |
|---|---|
| Purpose / REQs | Confirm discard of in-memory board/site work; REQ-009, REQ-021 |
| Preconditions | Restart Site / Quit to Map when board has more than one uncompleted action |
| Layout | Small modal `AST-UI-021` 560×360: specific question (e.g. "Restart this site? Your completed sites and Album pages are safe."), Cancel (primary/secondary focus on Cancel), Confirm |
| Elements | `AST-UI-021`, `AST-UI-010/014` |
| States | Default; no purchase/consent variant |
| Actions | Cancel/Back → close; Confirm → perform action; 300 ms debounce |
| Animations in/out | `ANM-UI-002/003` |
| Sounds | `SFX-UI-004/005`; `SFX-UI-015` confirm |
| Back behaviour | Back = Cancel |
| Edge cases | Confirmation never claims unsaved completed progress is lost when it is saved; no fake urgency |
| Accessibility | Focus on Cancel; readable question; 48 dp; keyboard Enter/Esc |
| Analytics | none |

## 3. System UI rules

- **Main menu:** 5 actions (Play/Continue, Album, Settings, How to Play, Credits) — Continue/Play is the largest button; next progress is visible ("12/24 pages"); no daily entry, ad, purchase or timer.
- **Back/navigation:** closes the top popup first, then parent; gameplay Back opens Pause; no instant progress loss.
- **Rapid taps:** 300 ms debounce on navigation/confirm/reward claims; 120 ms debounce on rotate/resize/combine/split; collect and completion idempotent.
- **Lifecycle:** focus loss / background / calls auto-open Pause, duck/mute audio, save, and resume cleanly; no timers continue while paused (no timers exist).
- **Popups:** single modal stack; new popup closes/replaces top only via explicit action; toast never blocks input; auto-dismiss respects reduced motion.
- **No purchases, ads, rate prompts, notifications, external links, parent gate or language picker** exist at launch (N/A list §1). If scope changes, re-run ethics and routing.

## 4. Visual identity and 2.5D look

- **Five reference adjectives:** tactile · warm · geometric · playful · storybook.
- **Six reference images in words:** (1) a toy-block village at golden hour with coral roofs, teal doors and soft rounded edges; (2) layered paper-cut hills under a pastel sky with chunky 3D-looking geometric trees; (3) floating geometric islands linked by curved bridges with tiny lantern lights; (4) a round brass caretaker in a cozy workshop of glowing windows and wooden gears; (5) a quiet archive of giant cream blueprint frames and folded paper birds; (6) a great open lattice of many shapes holding a sunrise, with no shape identical to another.
- **Shape language:** rounded-corner squares (radius 18–24 px at 256 px), generous triangles, soft circles, chunky L-shaped Irregular pieces with a glowing notch; badges always pair colour with a shape+pattern.
- **Material language:** matte clay/toy blocks with soft specular highlights, paper textures on Quill/Archive, brushed brass on Mara, warm stone on Tovan, glass/glow cores on Patch and the Frame. No weapons, no sharp menacing silhouettes, no realistic gore.
- **2.5D look rules (mandatory for all final art and UI):** fixed light from **top-left at 45°**; every object has lit top-left edge highlight and shaded bottom-right edge; **bevels 8–12 px** at 1080p reference (buttons 10 px, E1 panel 6 px, E2 popup 8 px, E3 toast 10 px); **3 sprite layers** (back shadow, body, highlight/rim); **4 px `#243047` rounded ink outline** + 2 px darker inner contour; **soft drop shadow falling bottom-right** (E1 0/6/12 px 30 % `#2A1F2E`; E2 0/10/20 px 38 %; E3 0/14/28 px 45 %); 2–3-stop gradients; subtle 3 % grain on backgrounds only; **3/4 tilt 4°** with top face 8 % taller for cards/buttons; pressed buttons translate down by their bevel height (10 px) with shadow shrink; **at least 3 depth layers + 1 foreground per chapter** with parallax factors far 0.15 / mid 0.40 / near 0.80 / foreground 1.20 (`ASM`). Flat unshaded final rectangles are not allowed. Every asset prompt repeats these rules (`asset-engine.md` §0).
- **World progression (each chapter looks new):** CH-01 Empty Space = cool morning sky `#BFE3E0`, pale stone, open gaps, coral doorframes; CH-02 Lantern Hollow/Stonebrow = golden hour `#FFE0B5`, warm wood, brass lanterns, mossy stone; CH-03 Quiet Archive = plum/indigo dusk `#D9CCEB`, paper cream, brass frames, glowing ledger lines; CH-04 Great Frame = sunrise prism `#FFE7D0`, open lattice, floating pieces, many-colour mosaics. Restoration adds saturated accents to near/mid layers and wakes the foreground ambient loop; Shift sites visibly swap old blueprint lines for a new plan.
- **Content to avoid:** photorealism, dark horror, weapons, blood, scary faces, brand logos, existing IP characters, facial makeup/gender stereotypes, text baked into images, flat unshaded rectangles, harsh full-screen flashes, gambling/slot visuals.

## 5. Colour tokens

Contrast ratios measured with WCAG 2.2 relative-luminance formula (see `accessibility-localization.md` for thresholds). Text normal ≥ 4.5:1, large text/UI ≥ 3:1.

| Token | Hex | Use | Verified pair (foreground on background) |
|---|---|---|---|
| `bg-1` | `#FFF4E3` | World / screen base | `ink` on `bg-1` = **12.15:1**; `ink-2` on `bg-1` = **5.15:1** |
| `bg-2` | `#F7E4C8` | Secondary background / sections | `ink` on `bg-2` = **10.63:1**; `ink-2` on `bg-2` = **4.51:1** |
| `surface` | `#FFFDF7` | Cards, trays, panels | `ink` on `surface` = **12.99:1**; `ink-2` on `surface` = **5.51:1** |
| `surface-raised` | `#FFFFFF` | Focused/selected card | `ink` on white = 14.3:1 |
| `ink` | `#243047` | Primary text, outlines | on `surface` 12.99:1; on `bg-1` 12.15:1 |
| `ink-2` | `#5C6880` | Secondary text, captions | on `surface` 5.51:1; on `bg-1` 5.15:1 |
| `primary` | `#B9473F` | Primary buttons, active highlight | white `#FFFDF7` on `primary` = **5.12:1** |
| `primary-deep` | `#9E3A33` | Primary pressed / lip | white on `primary-deep` = 6.65:1 |
| `secondary` | `#1E786E` | Secondary buttons, selected | white on `secondary` = **5.20:1** |
| `secondary-deep` | `#175C55` | Secondary pressed | white ≈ 7.0:1 |
| `accent` | `#F4C95D` | Badges, star/sun accents | `ink` on `accent` = **8.41:1** |
| `success` | `#2F7D4A` | Success pill | white on `success` = **4.97:1** |
| `warning` | `#8A5A00` | Warning pill | white on `warning` = **5.83:1** |
| `error` | `#B9473F` | Error pill (same as primary) | white on `error` = 5.12:1 |
| `disabled` | `#B8B3AA` | Disabled surfaces | `ink` on `disabled` = **6.34:1**; disabled state also uses icon + "Unavailable" label, not opacity alone |
| `focus` | `#2B6CB0` | Focus ring 3 px + 1 px cream outer | white on `focus` = **5.33:1**; ring vs `bg-1` 5.6:1 |
| `selected` | `#1E786E` | Selected outline/tab | white text on selected 5.20:1; outline 3 px + check icon |
| `pressed` | `#9E3A33` | Pressed state | white 6.65:1 |
| Square family | `#F26B5B` visual / `#FFE1DC` tint | Square pieces, sockets, badge | `ink` on tint = **10.73:1**; pattern: 3 dots; badge: square glyph |
| Triangle family | `#2A9D8F` visual / `#D7F2EE` tint | Triangle pieces, sockets, badge | `ink` on tint = **11.22:1**; pattern: chevrons; badge: triangle glyph |
| Round family | `#E7A93B` visual / `#FFF0CC` tint | Round pieces, sockets, badge | `ink` on tint = **11.70:1**; pattern: concentric rings; badge: circle glyph |
| Irregular family | `#6A4C93` visual / `#E9DFF7` tint | Irregular pieces, sockets, badge | white on visual = **6.73:1**; `ink` on tint = **10.30:1**; pattern: zigzag; badge: L-squiggle |
| Open family | `#FFFDF7` visual, dashed `#5C6880` border / `#FFF4E3` tint | Open sockets, badges | `ink` on tint = 12.15:1; pattern: dashed border + plus sign |
| Patch family | `#FFE29A` body, `#1E786E` outline / `#FFE29A` tint | Patch token, PATCH socket badge | `ink` on tint = **10.45:1**; pattern: heart-notch + L glyph |
| Colour-blind-safe variant | Square `#D55E00` · Triangle `#0072B2` · Round `#E69F00` · Irregular `#CC79A7` | High-distinction mode | Every badge still shows shape + pattern + text label; simulation test `TC-A11Y-002` |

## 6. Typography

| Role | Family | Licence | Sizes at 1920×1080 (line height) | Fallback |
|---|---|---|---|---|
| Display / titles / logo subtitle | **Fraunces** (700/600) | SIL OFL 1.1 (`LIC-001`) | Title 88 px (104), Heading 56 px (68), H2 40 px (50) | Georgia, serif |
| Body / UI / buttons / captions | **Nunito Sans** (700/600/400) | SIL OFL 1.1 (`LIC-002`) | Body 28 px (40), Button 30 px (36), Caption 22 px (30), Number 40 px (48) | Segoe UI / system sans |

- Minimum body 22 px at 1080p (≈ 11 pt at 540 dp height); text scale option 100 % / 150 %; scaling uses CanvasScaler + layout groups, no clipping; body/button allow 30–40 % expansion for future languages; number formatting uses locale separators via `GAME-LOCALIZATION-01`.
- Text outline: 0 px on body; optional 2 px `#243047` 35 % on text over world art; never rely on outline for contrast.
- No text baked into images; logo art `AST-UI-002` is the only stylised wordmark, with a localisation-safe text alternative for screen readers and store metadata. English glyph coverage from Fraunces/Nunito Sans (Latin + punctuation); RTL not targeted at launch.

## 7. Layout and resolution

- **Reference:** 1920×1080 landscape. CanvasScaler = Scale With Screen Size, reference 1920×1080, match 0.5; safe-area root inset by `Screen.safeArea` + 48 px minimum edge padding.
- **Supported aspect ratios:** 16:9 to 20:9 mobile landscape; 16:9 to 21:9 desktop; 4:3 tablet gets anchored layout with decorative side pillars (world letterboxed, no interactive element in pillars). Minimum logical viewport 1280×720.
- **Grid/spacing scale:** 8 px base; tokens 8 / 16 / 24 / 32 / 48 / 64 px. Touch targets ≥ 48 dp, primary gameplay buttons ≥ 64 dp, 16 px min gap between adjacent targets.
- **Layout test matrix:** 1280×720 (16:9 min) · 1920×1080 (16:9 ref) · 2340×1080 (19.5:9 notched) · 2400×1080 (20:9) · 1440×1080 (4:3 tablet) — checked at 100 % and 150 % text, with pseudo-localized +40 % strings (`TC-UI-004`, `TC-A11Y-007`).

## 8. Components

| Component | Dimensions / depth | States (default · hover · focused · pressed · disabled · selected · loading · error) | Animation IDs | Sound IDs |
|---|---|---|---|---|
| Primary button | 560×112, radius 20, E1 bevel 10 px, `AST-UI-010..013` | Default `010`; hover/focus `013` + ring; pressed `011` + 10 px translate; disabled `012` + label; no loading; error via toast not button | `ANM-UI-004` press 80 ms/spring 160 ms, `ANM-UI-005` focus 900 ms | `SFX-UI-001` v1–v2 |
| Secondary button | 420×96, radius 18, bevel 8 px, `AST-UI-014/015` | Default/pressed/focused overlay/disabled (use disabled tint) | `ANM-UI-004` | `SFX-UI-001/002` |
| Icon button | 72×72 (min 64), `AST-UI-016/017` | Default/pressed/focused/disabled/locked | `ANM-UI-004`, `ANM-UI-005` | `SFX-UI-001`, `SFX-UI-007` locked |
| Toggle | 128×64, `AST-UI-018/019` | Off/On/disabled/focused | `ANM-UI-004` 180 ms | `SFX-UI-003` v1–v2 |
| Slider | Track 320×16, thumb 48×48 | Default/dragging/focused/disabled | `ANM-UI-005` | `SFX-UI-003` on release |
| Tab | 220×72 | Default/selected/focused/disabled | `ANM-UI-007` 180 ms | `SFX-UI-001/006` |
| Card (piece/site/Album) | 220×220 piece card; 280×360 Album card; E1 | Default/selected/dragging/focused/locked | `ANM-OBJ-003`, `ANM-UI-005` | `SFX-UI-001` |
| Popup | E2 9-slice `AST-UI-021`, radius 28 | Open/closed/loading (Boot only) | `ANM-UI-002/003` | `SFX-UI-004/005` |
| Toast | E3 9-slice `AST-UI-022`, max 640×96 | Default/error/info; auto-dismiss 2.5 s | `ANM-UI-006` | `SFX-UI-001` |
| Progress bar | 480×24, fill `#1E786E` on `#F7E4C8` | 0–100 %/indeterminate | `ANM-UI-001` (fill tween 200 ms) | none |
| Family badge | 160×160, `AST-UI-060..065` | Default/selected/disabled | Badge pulse on reward | `SFX-GP-001..006` |
| Tooltip | 360×auto max | Default; appears 400 ms on focus/long-press | `ANM-UI-006` | none |
| List item (Album/site) | 100 %×96 | Default/focused/selected/locked | `ANM-UI-005` | `SFX-UI-001` |
| Map node | 160×160, `AST-UI-040..044` | Locked/available/current/complete/New Shape | `ANM-MAP-001/003/005` | `SFX-UI-007/012` |
| Loading spinner | 96×96, `AST-UI-050` | Indeterminate | `ANM-UI-006` loop slow | none |
| Scroll view | full area, 8 px scrollbar | Default/dragging/at-end | `ANM-UI-006` | none |
| Confirmation dialog | E2 `AST-UI-021` 560×360 | Default/confirm | `ANM-UI-002/003` | `SFX-UI-015` |
| Consent toggle | `AST-UI-018/019` + text | Off/On/focused | `ANM-UI-004` | `SFX-UI-003` |

Every button state has a real animation: press translates by bevel height within 80 ms, shadow shrinks, release springs back 120–220 ms; focus ring 3 px pulses 900 ms; disabled is static with label; no button is colour-only.

## 9. UI and art asset inventory (summary)

Full per-file contracts live in `art-assets.md` and [`data/asset-register.csv`](data/asset-register.csv); every row below resolves to an `AST-*` ID and a prompt row in `asset-engine.md`.

| Area | Asset IDs | Count | Format / notes |
|---|---|---|---|
| Branding | `AST-UI-001` (app icon 1024²), `AST-UI-002` (logo lockup) | 2 | PNG opaque / PNG alpha |
| Buttons and controls | `AST-UI-010..019` (primary ×4, secondary ×2, icon ×2, toggle ×2) | 10 | 9-slice/PNG alpha; bevel 8–10 px |
| Panels and cards | `AST-UI-020..023` (E1 panel, E2 popup, E3 toast, Album card frame) | 4 | 9-slice PNG alpha |
| Icons | `AST-UI-030..039` (hint, undo, reset, map, settings, pause, close, skip, sound, motion) | 10 | 256×256 PNG alpha, readable at 32 px |
| Map nodes | `AST-UI-040..044` (locked, available, complete, New Shape, current) | 5 | 256×256 PNG alpha |
| Album / family / tutorial | `AST-UI-050..054` (page frame + 4 chapter motifs), `AST-UI-060..065` (Square, Triangle, Round, Irregular, Open, Patch badges), `AST-UI-070` (hand), `AST-UI-071` (drag arrow) | 13 | PNG alpha; badges pair shape + pattern |
| Chapter backgrounds | `AST-ENV-101..104` (CH-01 far/mid/near/foreground), `AST-ENV-111..114` (CH-02), `AST-ENV-121..124` (CH-03), `AST-ENV-131..134` (CH-04) | 16 | 1920×1080 PNG; 3 layers + foreground per chapter |
| Characters | `AST-CHAR-001..005` Patch (Blob, Square, Circle, Triangle, Misfit), `AST-CHAR-006` Quill, `AST-CHAR-007` Mara, `AST-CHAR-008` Tovan, `AST-CHAR-009` Nix, `AST-CHAR-010` Curator | 10 | 512×512 PNG alpha, pivot bottom-centre |
| Pieces / sockets / boards / gates / props | `AST-OBJ-001..008` pieces + memory ring, `AST-OBJ-010..016` sockets, `AST-OBJ-020..023` chapter boards, `AST-OBJ-030..033` gates, `AST-OBJ-040..042` nest/plate/satchel | 26 | 256–1024 px PNG; sockets rotate in engine |
| VFX | `AST-VFX-001..012` pickup, snap, refusal, rotate, resize, combine, split, shift, restoration, memory, gate, chapter bloom | 12 | 256–512 PNG particle/flipbook (procedural engine VFX allowed) |
| Store art | `AST-STORE-001` feature graphic 1024×500, `AST-STORE-002` key art 1920×1080 | 2 | PNG opaque |
| Fonts | `AST-FONT-001` Fraunces, `AST-FONT-002` Nunito Sans | 2 | source-only, SIL OFL 1.1 |

**Naming:** `ui_btn_primary_default`, `ast_ui_010`, etc. **Atlas plan:** UI controls in `UI_Controls.spriteatlas` (max 2048², padding 4, mipmaps off, sRGB); family badges + icons in `UI_Icons.spriteatlas` (1024²); chapter layers per chapter atlas if memory allows (2048², mipmaps off); pieces/sockets per chapter or shared `GP_Shapes.spriteatlas` (2048², padding 4, mipmaps off); characters 512 px uncompressed/BC7 per platform. **Compression:** Android ASTC 6×6, iOS ASTC 6×6, desktop DXT5/BC7; source PNG kept. **Placeholders:** prototype uses `TEMP-ASSET-*` IDs `TEMP-ASSET-001`..`TEMP-ASSET-012` (see `test-notes.md` §5); all must be replaced before release (TC-ART-001).

## 10. Unity scene and prefab plan

- **Scenes:** `Boot` (boot, load, save check) → `MainMenu` (menu + Album + Settings + How to Play + Credits overlays) → `WorldMap` (map + preview) → `Gameplay` (Explore + Fit Board + overlays) — loaded additively with a persistent `AppRoot` (services: Save, Audio, Analytics, Consent, Localization, UI stack); `Gameplay` unloads on quit to map. Load strategy: async load with a 300 ms fade; `Gameplay` load ≤ 1.0 s (budget).
- **Prefabs:** `UI_RootCanvas`, `UI_PrimaryButton`, `UI_SecondaryButton`, `UI_IconButton`, `UI_Toggle`, `UI_Slider`, `UI_PopupPanel`, `UI_Toast`, `UI_FamilyBadge`, `UI_MapNode`, `UI_AlbumCard`, `UI_HintCard`, `UI_PausePanel`, `UI_SettingsPanel`, `UI_ConsentPanel`, `UI_ErrorPanel`, `GP_ExploreStage`, `GP_FitBoard`, `GP_Satchel`, `GP_PieceCard`, `GP_Socket`, `GP_FormBar`, `GP_Gate`, `GP_PatchToken`, `GP_HintGhost`, `VFX_ComboDirector`, `Character_Patch`, `Character_NPC`.
- **Canvas structure:** `Canvas` Screen Space – Camera (world camera), Plane Distance 10, Sort Order 100; child `SafeAreaRoot` (RectTransform, `SafeAreaFitter`); layers `WorldUI` (order 0; world-anchored prompts), `HUD` (order 10), `Popup` (order 20), `Toast` (order 30). CanvasScaler as §7. World-space canvas only for NPC speech prompts (optional, kept simple; no world-space text in final).
- **UI navigation stack:** `GAME-UI-01` stack; modal popups block input to lower layers; toasts never block; focus restored to invoking control; analytics events are fired by screen controllers once per action.
- **World layer hierarchy (sortingOrder / parallax):** `BG_Far` (-300 / 0.15), `BG_Mid` (-200 / 0.40), `BG_Near` (-100 / 0.80), `Explore_Props` (0 / 1.0), `FitBoard` (10 / 1.0), `Characters` (20 / 1.0), `Pieces` (30 / 1.0), `VFX_World` (40 / 1.0), `FG` (50 / 1.20), `UI_Canvas` (100+). Same sort order everywhere; particle systems pooled per layer and paused when screen not active.
- **Button/panel prefabs:** Image uses 9-slice sprite, `Shadow` child offset bottom-right, `Highlight` child top-left, `Button` component + `PressDepth` (translate 10 px, shadow shrink), `FocusRing` child (`ANM-UI-005`). Panels use `AST-UI-020/021/022` + shadow (E1/E2/E3).
- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content}`, `Assets/Prefabs/{UI,Gameplay,Characters,VFX}`, `Assets/Scenes`, `Assets/Art/{UI,Env,Char,Obj,VFX,Store}`, `Assets/Audio/{Music,SFX}`, `Assets/Data/{Sites,Strings}`, `Assets/Resources` (boot config only), `Assets/Addressables` (chapter layers, audio, optional), `Assets/Tests/{EditMode,PlayMode}`, `Assets/ThirdParty` (licences recorded). Addressables groups: `Boot`, `CH1`, `CH2`, `CH3`, `CH4`, `SharedUI`, `Audio`; unload chapter group after leaving map/gameplay chapter; `Boot` stays.

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states, actions and edge cases (§1–2).
- [x] Every interactive element has an asset ID or a defined typography token (§2, §5–6).
- [x] Every component has every required state and a focus state for keyboard/desktop (§8).
- [x] 2.5D look is applied consistently; no flat unshaded final rectangles (§4).
- [x] Every background/foreground/character/button state has real `ANM` IDs (`animation-audio.md`).
- [x] Reward colour combo is wired to combo/reward UI (`reward-map.md`, §4–5).
- [x] Layout matrix spans 5 resolutions/aspect ratios (§7); measured layout tests are `HOLD` until build.
- [x] Text remains readable at 150 % without losing actions (§6–7; tested by `TC-A11Y-007`).
- [x] No colour-only information and no unsafe flashing (§5, §8).
- [x] All sounds, animations and analytics events use real IDs from the owning files.
- [x] First-launch overlays comply with ethics: no ads, no purchases, consent default off, no dark pattern (§1–2).
- [x] Back, debounce, focus-loss and pause rules specified (§1, §3).

**Compliance note:** this file owns screen map, per-screen layout/states/actions, tokens, typography, components, asset inventory summary and Unity UI scene plan. Depth rules come from `art-assets.md`; motion/audio IDs from `animation-audio.md`; measurable accessibility from `accessibility-localization.md`. Screen definitions are `Specified`; layout, focus, contrast and device tests are `HOLD` until a build exists.
