# Animation, Audio and Haptics

Owner module: `modules/animation-and-audio.md`. Feedback intensity, reward colour-combo timings and sound-reward psychology are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility limits by `accessibility-localization.md`. Generated from the canonical spec by `tools/build_animation_audio.py` — every `ANM-*`, `SFX-*`, `MUS-*` and `HAP-*` ID resolves in `id-registry.md` and `asset-engine.md`.

## 1. Animation principles

- Feedback begins within **100 ms** of input (tick, press, drag lift, snap, refusal). A tap with no visible, audible or haptic response is a defect.
- Animate what communicates state, character, input or payoff. Background layers and ambient loops are cheap, paused when the screen is inactive, and never obscure gameplay.
- Every animation that changes state has a deterministic end state; interrupts jump to the end state or crossfade safely. The board can never stick mid-animation (the logic state changes instantly; animations are presentation-only except `SYS-011` ShiftTransition, which locks input for 700 ms).
- Use squash-and-stretch, anticipation, follow-through, overlapping action and easing. No animation relies on colour alone; every reward hit maps to a `reward-map.md` combo step and has a reduced-motion alternative.
- **2.5D rule:** depth is sold through lit top-left highlights, shaded bottom-right edges, bevel travel on press, soft bottom-right shadow shift and layered parallax; no runtime 3D meshes.

## 2. Animation register (71 IDs)

`ANM-CHAR-001/002/003/004/005/007` are generated 6/4/8/6/4/6-frame sprite sheets (Batch 7 in `asset-engine.md`); the remaining 65 are procedural tweens/VFX on `AST-*` sprites (asset-engine §11.2).

| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ANM-UI-001` | Screen root | Screen enter/exit | Fade + 12 px upward slide | 300 ms in / 200 ms out | OutCubic | No | UI | Instant finish to end state | Opacity-only swap, no slide | - | - | P2 |
| `ANM-UI-002` | Popup panel | Popup opens | Scale 0.96→1 with fade and shadow grow to elevation | 220 ms | OutBack | No | sprite+UI | Instant finish to end state | Instant show with static outline | SFX-UI-004 | - | P1 |
| `ANM-UI-003` | Popup panel | Popup closes | Scale 1→0.97 with fade | 160 ms | InCubic | No | sprite+UI | Instant finish to end state | Instant hide | SFX-UI-005 | - | P2 |
| `ANM-UI-004` | All buttons | Press/release | Translate down by bevel height (10 px primary / 8 px secondary / 3 px icon) in 80 ms, shadow shrink 50%; release springs back | 80 ms down + 120–220 ms spring | OutBack | No | sprite+UI | Instant finish to end state | Static pressed colour swap + 0 ms travel | SFX-UI-001 | - | P0 |
| `ANM-UI-005` | Focus ring | Focus/hover or assist pulse | 3 px #2B6CB0 ring alpha 60%→100%→60% | 900 ms loop | SineInOut | Yes | UI | Instant finish to end state | Static 3 px ring + cream outer contour | - | - | P1 |
| `ANM-UI-006` | Toast | Toast show/hide | Slide up 16 px + fade in 240 ms; fade out 180 ms | 420 ms total | OutCubic | No | sprite+UI | Instant finish to end state | Instant show/hide with 2.5 s dwell + text | SFX-UI-001 | - | P2 |
| `ANM-UI-007` | Tab underline | Tab change | Underline slides 180 ms with tiny overshoot | 180 ms | OutCubic | No | sprite+UI | Instant finish to end state | Instant underline swap | SFX-UI-006 | - | P2 |
| `ANM-UI-008` | Album page | Open/replay page | Page flips 3D-like along Y 0→-180→0 with a paper curl | 420 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static page reveal + text | SFX-UI-013 | - | P1 |
| `ANM-MAP-001` | Map node | Node unlocks | Node scales 0.8→1.08→1 with a badge pop and small star ring | 500 ms | OutBack | No | sprite+UI | Instant finish to end state | Static available node + 'Unlocked' label | SFX-UI-012 | HAP-003 | P1 |
| `ANM-MAP-002` | Map path | Next path reveals | Dashed path draws between two nodes | 700 ms | InOutCubic | No | sprite+UI | Instant finish to end state | Path shown instantly as a dashed line | SFX-UI-012 | - | P2 |
| `ANM-MAP-003` | Patch marker | Select/arrive at node | Small 12 px hop with squash and landing | 450 ms | OutBack | No | sprite+UI | Instant finish to end state | Marker snaps to node, no hop | SFX-UI-001 | HAP-001 | P2 |
| `ANM-MAP-004` | Chapter card | Chapter reveal/unlock | Chapter vignette unfolds with path draw and six node pops | 1200 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static chapter card with six restored thumbnails | SFX-UI-012 | HAP-005 | P1 |
| `ANM-MAP-005` | Site node | Site complete | Restored motif rises from node with a small petal burst and check | 900 ms | OutBack | No | sprite+UI | Instant finish to end state | Static restored node + check + 'Restored' text | SFX-GP-011 | HAP-003 | P1 |
| `ANM-MAP-006` | Map backdrop | Map idle | Far/mid layers drift 8 px horizontally, foreground floats 6 px, clouds bob | 8 s loop | SineInOut | Yes | BG far/mid/near/FG | Instant finish to end state | All backdrop motion stopped | - | - | P3 |
| `ANM-CHAR-001` | Patch neutral | Idle in menu/explore/album | 6-frame idle loop: breathing squash, core pulse, blink, arm sway | 1600 ms loop (267 ms/frame) | Sheet | Yes | sprite sheet | Instant finish to end state | Static frame 1 | - | - | P1 |
| `ANM-CHAR-002` | Patch neutral | Move left/right | 4-frame waddle loop: alternating feet, bounce, core bob | 800 ms loop (200 ms/frame) | Sheet | Yes | sprite sheet | Instant finish to end state | Static frame 1 while position updates | - | - | P1 |
| `ANM-CHAR-003` | Patch forms | Shape-shift | 8-frame morph: stretch/fold to amber silhouette, land, settle into target form | 250 ms one-shot | Sheet | No | sprite+UI | Instant finish to end state | Crossfade static sprites 120 ms, no fold | SFX-CHAR-001..004 | HAP-002 | P0 |
| `ANM-CHAR-004` | Patch | Site complete/celebration | 6-frame jump-and-cheer with core glow and happy eyes | 900 ms one-shot, hold last | Sheet | No | sprite+UI | Instant finish to end state | Static frame 6 + small star icon | SFX-GP-012 | HAP-004 | P1 |
| `ANM-CHAR-005` | Patch | Comfort after refusal/emotional beat | 4-frame soft tilt, core dim, reassuring hand and smile | 800 ms one-shot, hold last | Sheet | No | sprite+UI | Instant finish to end state | Static frame 4 + text line | - | - | P2 |
| `ANM-CHAR-006` | Patch | Surprised by Shift/surprise | Quick squash 1.15 then rebound with eyes wide, 180 ms | 180 ms | OutBack | No | sprite+UI | Instant finish to end state | Static '!' badge + colour pip | - | HAP-001 | P2 |
| `ANM-CHAR-007` | Quill | Hover/idle in explore/menu | 6-frame paper-bird wing flap and bob loop | 1200 ms loop (200 ms/frame) | Sheet | Yes | sprite sheet | Instant finish to end state | Static frame 1 | - | - | P2 |
| `ANM-CHAR-008` | Mara | Idle in explore | Gentle 4° rock and belly lantern glow pulse | 2400 ms loop | SineInOut | Yes | sprite+UI | Instant finish to end state | Static sprite, steady lantern glow | SFX-CHAR-006 | - | P3 |
| `ANM-CHAR-009` | Tovan | Idle in explore | Slow breathing scale 1.00↔1.02 and moss bob | 3000 ms loop | SineInOut | Yes | sprite+UI | Instant finish to end state | Static sprite | - | - | P3 |
| `ANM-CHAR-010` | Nix | Peek/idle in explore | Peek out from behind corner, squash 1.06, return | 1200 ms loop | OutBack | Yes | sprite+UI | Instant finish to end state | Static sprite visible | SFX-CHAR-008 | - | P3 |
| `ANM-CHAR-011` | Curator | Greet/bow/finale | Frame body tilts 6° forward and back in a courteous bow, chest light warms | 1000 ms one-shot | SineInOut | No | sprite+UI | Instant finish to end state | Static bow frame + text | SFX-CHAR-009 | - | P2 |
| `ANM-OBJ-001` | Loose piece / card | Idle | Float 4 px and subtle glow pulse; card breathes 1.00↔1.015 | 2000 ms loop | SineInOut | Yes | sprite+UI | Instant finish to end state | Static piece, steady outline | - | - | P3 |
| `ANM-OBJ-002` | Loose piece | Collected | Piece hops, shrinks into a sparkle trail to satchel | 280 ms | OutCubic | No | sprite+UI | Instant finish to end state | Piece disappears, satchel card shows +1 badge | SFX-GP-001 | HAP-002 | P1 |
| `ANM-OBJ-003` | Piece | Selected/dragged | Card lifts 6 px, outline thickens 2 px, follows pointer with 30 ms smoothing | Instant + 30 ms smoothing | OutCubic | No | sprite+UI | Instant finish to end state | Static selection outline, no lift | SFX-UI-001 | - | P1 |
| `ANM-OBJ-004` | Piece | Rotate | Rotate 90° with tiny overshoot and tick ring | 160 ms | OutBack | No | sprite+UI | Instant finish to end state | Instant 90° swap + '90°' label | SFX-GP-002 | HAP-001 | P1 |
| `ANM-OBJ-005` | Piece | Resize | Scale 1.0↔2.0 with puff and overshoot 1.06 then settle | 180 ms | OutBack | No | sprite+UI | Instant finish to end state | Instant size swap + I/II label | SFX-GP-003 | HAP-002 | P1 |
| `ANM-OBJ-006` | Two triangle cards | Combine | Two cards slide together, flash, and merge into one Square card | 260 ms | OutCubic | No | sprite+UI | Instant finish to end state | Instant combined card + 'Combined' label | SFX-GP-004 | HAP-003 | P1 |
| `ANM-OBJ-007` | Square card | Split | Square flashes, splits diagonally into two Triangle cards that fan out | 260 ms | OutCubic | No | sprite+UI | Instant finish to end state | Instant two cards + '2 triangles' label | SFX-GP-005 | HAP-002 | P1 |
| `ANM-OBJ-008` | Piece and socket | Valid snap/undo reverse | Piece eases 72 px snap into socket, socket ring pulses, piece settles 1.04→1.00 | 180 ms | OutBack | No | sprite+UI | Instant finish to end state | Instant snap + 300 ms ring outline | SFX-GP-006 | HAP-002 | P0 |
| `ANM-OBJ-009` | Piece/socket | Invalid drop / locked action | Gentle 6 px horizontal wobble and return to card, soft puff | 160 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static soft colour badge + refusal text | SFX-GP-007 | HAP-007 | P1 |
| `ANM-OBJ-010` | Socket | Socket opens (Shift/newshape) | Socket unfolds from scale 0.8 with a soft glow ring | 300 ms | OutBack | No | sprite+UI | Instant finish to end state | Instant show + 'New place' label | SFX-OBJ-004 | HAP-001 | P2 |
| `ANM-OBJ-011` | Fit Board | Story Piece enters Shift Socket | Blueprint lines fold away, returned pieces arc to satchel, new sockets unfold, 700 ms Shift wave | 700 ms (+280 ms pieces return) | InOutCubic | No | sprite+UI | Instant finish to end state | Instant New Shape board + static before/after card | SFX-GP-008/009 | HAP-004 | P0 |
| `ANM-OBJ-012` | Fit Board & world | Site completes / restoration | Board pieces settle, structure lights up, layers gain warmth, petals rise; chapter-end shortened to 2500 ms | 3000 ms (chapter 2500 ms) | OutCubic | No | sprite+UI | Instant finish to end state | Static restored illustration card + 'Restored' text | SFX-GP-011 | HAP-005 | P1 |
| `ANM-VFX-001` | Combo step 1 | Tick | Gold ring outline and 4 dots at scale 1.03 | 120 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static 2 px ring 300 ms | SFX-GP-002 | HAP-001 | P1 |
| `ANM-VFX-002` | Combo step 2 | Small pop | Coral/gold spark pop, scale 1.06, 2 px board nudge | 180 ms | OutCubic | No | sprite+UI | Instant finish to end state | Badge check + static colour wash | SFX-GP-006 | HAP-002 | P1 |
| `ANM-VFX-003` | Combo step 3 | Burst | Teal/gold chevron arc, 14 sparks, scale 1.08, 3 px nudge | 280 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static chevron card 500 ms | SFX-GP-004 | HAP-003 | P1 |
| `ANM-VFX-004` | Combo step 4 | Payoff | 24 sparks, 12 confetti, seal ring, 3% camera push (Fit complete only) | 700 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static 'Perfect Fit' seal card + text | SFX-GP-012 | HAP-004 | P1 |
| `ANM-VFX-005` | Combo step 5 | Milestone | Prism petal ribbon, 40 petals, slow 4% push, restored-object scale 1.15 | 1800 ms (restoration 3000; chapter 3200) | OutCubic | No | sprite+UI | Instant finish to end state | Static before/after card + 'Restored' label | SFX-GP-011 | HAP-005 | P1 |
| `ANM-VFX-006` | Combo step 6 | Legacy epilogue | 60 prism petals, open-frame mosaic, panel colour wash, no shake | 3600 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static epilogue illustration card | SFX-OBJ-006 | HAP-006 | P2 |
| `ANM-VFX-007` | Memory wisp | Memory beat | Golden wisp with 3-dot trail circles the piece then flies to Album icon, prism ring | 1200 ms | OutCubic | No | sprite+UI | Instant finish to end state | Static prism icon + text | SFX-OBJ-005 | HAP-004 | P1 |
| `ANM-VFX-008` | Sound-off cue | Critical audio cue when muted | Small family/piece badge outline pulses once with a short icon | 220 ms | OutCubic | No | sprite+UI | Instant finish to end state | Same static badge, no pulse | - | - | P1 |
| `ANM-CAM-001` | Gameplay camera | Enter Fit Board | Camera eases from explore framing to Fit Board framing | 350 ms | InOutCubic | No | camera | Instant finish to end state | Instant cut to board framing | - | - | P1 |
| `ANM-CAM-002` | Gameplay camera | Hint/select focus | Small 3% push toward socket; capped so board stays readable | 220 ms | OutCubic | No | camera | Instant finish to end state | No camera move; focus ring only | - | - | P2 |
| `ANM-CAM-003` | World camera | Chapter reveal | Gentle 4% pull-back and 1 s pan over restored chapter | 1000 ms | InOutCubic | No | camera | Instant finish to end state | Static chapter card | - | - | P2 |
| `ANM-CAM-004` | All cameras | Reduced motion on | No motion; cut to target transform | 0 ms | OutCubic | No | camera | Instant finish to end state | This is the reduced-motion path | - | - | P0 |
| `ANM-AMB-001` | CH-01 Far layer | Ambient loop | Floating geometric clouds drift 8 px, soft gold specks twinkle slowly | 8 s loop | SineInOut | Yes | BG far | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-002` | CH-01 Mid layer | Ambient loop | Broken arches float 3 px, distant paper-like blocks bob | 8 s loop | SineInOut | Yes | BG mid | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-003` | CH-01 Near layer | Ambient loop | Coral door lanterns sway 2°, tiny smoke curls rise | 8 s loop | SineInOut | Yes | BG near | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-004` | CH-01 Foreground layer | Ambient loop | Grass tufts sway 2°, floating pieces bob 4 px, gold dust drifts | 8 s loop | SineInOut | Yes | BG foreground | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-011` | CH-02 Far layer | Ambient loop | Far hills and rising lantern lights drift slowly | 8 s loop | SineInOut | Yes | BG far | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-012` | CH-02 Mid layer | Ambient loop | Lantern strings sway 2°, workshop windows pulse warmly | 10 s loop | SineInOut | Yes | BG mid | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-013` | CH-02 Near layer | Ambient loop | Bridge lantern posts sway slightly, leaves rustle | 8 s loop | SineInOut | Yes | BG near | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-014` | CH-02 Foreground layer | Ambient loop | Leaves and lantern strings sway 2°, light motes drift | 8 s loop | SineInOut | Yes | BG foreground | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-021` | CH-03 Far layer | Ambient loop | Paper sheets drift slowly across the archive dusk | 8 s loop | SineInOut | Yes | BG far | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-022` | CH-03 Mid layer | Ambient loop | Brass lamps glow softly, paper birds shift on perches | 8 s loop | SineInOut | Yes | BG mid | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-023` | CH-03 Near layer | Ambient loop | Ledger pages flutter 2°, quills rock gently | 8 s loop | SineInOut | Yes | BG near | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-024` | CH-03 Foreground layer | Ambient loop | Loose pages drift, dust motes float | 8 s loop | SineInOut | Yes | BG foreground | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-031` | CH-04 Far layer | Ambient loop | Prism light ribbons drift 4 px, lattice segments bob slowly | 8 s loop | SineInOut | Yes | BG far | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-032` | CH-04 Mid layer | Ambient loop | Open lattice pieces rotate 1° and light ribbons sway | 8 s loop | SineInOut | Yes | BG mid | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-033` | CH-04 Near layer | Ambient loop | Heart altar glow breathes, floating shell pieces bob | 8 s loop | SineInOut | Yes | BG near | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-AMB-034` | CH-04 Foreground layer | Ambient loop | Prism petals and ribbon arcs float 4 px, gold dust drifts | 8 s loop | SineInOut | Yes | BG foreground | Pause on popup/pause; resume from current phase | Layer shown static (no drift/sway/bob) | - | - | P3 |
| `ANM-TUT-001` | Tutorial hand | Tutorial tap prompt | Hand bounces 12 px down to tap point and back, soft ring at fingertip | 900 ms loop | InOutCubic | Yes | UI | Instant finish to end state | Static hand + ring at target, no bounce | SFX-UI-009 | - | P1 |
| `ANM-TUT-002` | Tutorial arrow | Drag path prompt | Dashed arrow slides 16 px along drag direction with a light pulse | 1000 ms loop | InOutCubic | Yes | UI | Instant finish to end state | Static dashed path + arrowhead | SFX-UI-009 | - | P1 |
| `ANM-TUT-003` | Tutorial target | Wrong input nudge | Correct control gets a 1.05 scale pulse and 300 ms ring; no shake | 300 ms | OutBack | No | UI | Instant finish to end state | Static outline on correct control | SFX-UI-007 | HAP-007 | P2 |
| `ANM-END-001` | Completion overlay | Site Complete payoff | Last snap settles, seal ring draws, confetti bursts, summary panel rises | 1600 ms | OutCubic | No | UI + VFX | Instant finish to end state | Static 'Fit Complete' seal card + result text | SFX-GP-012 | HAP-004 | P1 |
| `ANM-END-002` | Chapter map | Chapter milestone | Six restored nodes pulse in sequence, path ribbon draws, chapter card unfolds | 3200 ms | InOutCubic | No | map + UI | Instant finish to end state | Static chapter-complete card with six thumbnails | SFX-UI-012 | HAP-005 | P1 |
| `ANM-END-003` | Finale / epilogue | Finale completes / epilogue | Frame lattice ribbons open, mosaic blooms, camera returns to full map | 4200 ms | OutCubic | No | world + VFX + camera | Instant finish to end state | Static open-Frame illustration card + epilogue text | SFX-OBJ-006 | HAP-006 | P0 |

### 2.1 Required coverage map

| Category | Covered by | Notes |
|---|---|---|
| App/screen transitions | `ANM-UI-001/002/003/006`, `ANM-CAM-003/004` | Boot, menu, popups, toasts, chapter reveal |
| Menu and UI controls | `ANM-UI-004/005/007/008`, all button components | Full press-down (80 ms), spring-back (120–220 ms), focus pulse, disabled static, locked wiggle via `ANM-OBJ-009`-style nudge |
| Map | `ANM-MAP-001..006` | Node unlock, path draw, marker hop, chapter reveal, completion flourish, ambient drift |
| Gameplay objects | `ANM-OBJ-001..012` | Idle, pickup, drag, rotate, resize, combine, split, snap, invalid, socket open, Shift wave, restoration |
| Characters | `ANM-CHAR-001..011` | Patch idle/walk/morph/celebrate/comfort/surprised; Quill hover; Mara/Tovan/Nix idle; Curator bow |
| Feedback juice / combo | `ANM-VFX-001..008`, `ANM-UI-004`, `ANM-OBJ-008` | Steps 1–6, memory wisp, sound-off cue, squash/stretch |
| Win/fail sequences | `ANM-END-001/002/003`, `ANM-OBJ-012`, `ANM-CHAR-004` | No fail sequence exists (no-fail game); refusal comfort `ANM-OBJ-009` + `ANM-CHAR-005` |
| Tutorial | `ANM-TUT-001/002/003`, `ANM-UI-005` | Hand tap, drag path, wrong-input nudge, hint pulse |
| Reward milestones | `ANM-VFX-004/005/006`, `ANM-OBJ-012`, `ANM-END-001..003` | Fit, restoration, chapter, finale, epilogue |
| Ambient layers | `ANM-AMB-001..004` (CH-01), `011..014` (CH-02), `021..024` (CH-03), `031..034` (CH-04) | Far, mid, near, foreground for every chapter; 8 s/10 s loops |
| Combo steps | `ANM-VFX-001..006` | Step 1 tick → step 6 legacy; hex/timing in `reward-map.md` §1 |

### 2.2 2.5D animation rules

- **Button depth travel:** primary 10 px, secondary 8 px, icon 3 px (cards 6 px lift on select); press within 80 ms, shadow shrinks 50 %, release spring 120–220 ms (`ANM-UI-004`).
- **Layer parallax:** far 0.15, mid 0.40, near 0.80, foreground 1.20 (`ASM`); horizontal only, capped at 8–12 px of drift; no vertical camera bob that could cause motion discomfort.
- **Shadow direction:** always bottom-right; a piece lifted for drag gains +2 px shadow offset; a pressed button loses its lip and shadow.
- **Squash and stretch:** characters/pieces keep volume; max 1.12 / 0.92 scale unless a reward step explicitly says 1.15; no rubber-stretch beyond the specified values.
- **Piece transforms:** rotate 160 ms, resize 180 ms, combine/split 260 ms, snap 180 ms; Shift locks 700 ms; restoration 3000 ms (chapter 2500 ms).
- **Interrupt rule:** rule state is applied at input time; if an animation is interrupted by pause, backgrounding, Undo or Reset, it completes instantly to its deterministic end pose and never leaves a half-open popup or half-rotated piece.

### 2.3 Performance rules

- Sprite sheets: 6 character sheets at 256 px cells (Patch idle/walk/morph/celebrate/comfort, Quill hover); all other character/UI motion is procedural tweening on static sprites. No skeletal rigs at launch.
- Particle caps: ≤ 60 live particles per reward step (step 6), ≤ 40 per restoration, ≤ 24 per snap, pooled per layer; stop spawning and clear when a popup opens, on pause, or when the screen is hidden.
- Ambient loops: 1 animator per layer, no per-frame allocations, paused offscreen; foreground layers fade to 35 % during Fit Board view.
- Update budget (`ASM`): ≤ 2 ms CPU for all animation/VFX on low-end Android; ≤ 80 draw calls worst case LVL-04-06; atlas limits per `art-assets.md` §5.
- Camera motion: `ANM-CAM-001` 350 ms, `ANM-CAM-002` 220 ms capped at 3 % push, `ANM-CAM-003` 1000 ms 4 % pull; no continuous camera shake anywhere.

### 2.4 Reduced-motion mode (exact list)

**Removed/simplified:** all screen shake (none exists), camera pushes/pans (`ANM-CAM-001/002/003` → `ANM-CAM-004` 0 ms cut), parallax and ambient drift (`ANM-AMB-*` static), combo/payoff particle bursts and flashes (`ANM-VFX-001..006` → static outline/card/icon), confetti, button bounce/spring (static pressed state), hand/arrow bouncing (`ANM-TUT-001/002` → static hand/path), character idle/walk/morph sheet sweeps (static frame / crossfade), map drift and path draw (instant), Shift wave (instant board + static before/after card), restoration motion (static restored card).

**Replaced by:** static outlines, colour cards, badges/checks, text labels, the same sound cues (music/SFX unchanged unless separately muted) and haptics if enabled. The full game remains completable; see `TC-A11Y-006`.

### 2.5 Photosensitivity

- Maximum **3 flashes per second**; each reward trigger produces at most one peak glow (no repeating strobe); no full-screen white flash; the brightest wash in step 6 is panel-scoped and ≤ 60 % opacity.
- Flash review covers `ANM-VFX-004/005/006`, `ANM-OBJ-011/012`, `ANM-END-001/002/003`, `ANM-AMB-*`; all use soft alpha ramps ≥ 80 ms and no hard on/off inversion.
- `TC-A11Y-005` frame-by-frame review is a P0 test; `TC-A11Y-006` reduced-motion full playthrough is P0.

### 2.6 Naming and acceptance

- ANM IDs: `ANM-<AREA>-<NNN>` with AREA ∈ {UI, MAP, CHAR, OBJ, VFX, CAM, AMB, TUT, END}; sheets use `ANM-CHAR-<NNN>-sheet` in the prompt pack. Every row has trigger, duration, easing, loop flag, interrupt rule, reduced-motion alternative, SFX, haptic and priority.

## 3. Audio direction and sound specification

- **Mood/instruments:** warm toy-instrument storybook — marimba, music box, felt piano, nylon guitar, glockenspiel/celesta, soft strings, gentle wooden/paper percussion, lantern bells, airy pads. No harsh alarms, buzzers, sirens, heavy drums or menacing drones.
- **Character sound personality:** Patch = soft chime/hum + clay squishes (`SFX-CHAR-001..004`); Quill = paper-flutter chirp (`005`); Mara = ticking purr/brass hum (`006`); Tovan = low kind stone rumble (`007`); Nix = bright pop-giggle (`008`); Curator = soft glass bell tone (`009`). No voice-over or words at launch.
- **Music/feedback relationship:** chapter base tracks are gentle and leave room for SFX; the adaptive layer fades in at combo ≥ 3, during Shift or restoration; payoff uses a 150–300 ms music/audio quiet dip before the biggest sound; sound-off is fully supported.

### 3.1 Sound effects (`SFX-*`, 46 base IDs → 69 variant outputs)

| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |
|---|---|---|---|---|---|---|---|---|---|
| `SFX-UI-001` | UI | Any button/card tap | soft rounded wooden tick with a tiny cream pop | 2 | 120 | C5–E5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-002` | UI | Back/cancel | soft descending two-note wooden pluck, gentle and light | 1 | 140 | E5→C5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-003` | UI | Toggle/slider change | small marble click with a warm glass ping | 2 | 100 | G5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-004` | UI | Open panel/pause/hint | paper-and-cream drawer whoosh with a soft chime | 1 | 180 | A4–C5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-005` | UI | Close panel/pause/hint | soft reverse paper whoosh, lighter and shorter | 1 | 150 | G4–E5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-006` | UI | Tab or section change | quick paper tab flip with a muted click | 1 | 110 | D5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-007` | UI | Locked node or unavailable | muted rounded thud with a tiny descending mallet note, never harsh | 1 | 180 | A3 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-008` | UI | Save/error dialog | gentle marimba two-note question, no buzzer | 1 | 220 | A4→F4 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-009` | UI | Hint card opens | soft glass sparkle with a rising two-note marimba question | 2 | 260 | C5→E5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-010` | UI | Undo action | quick reverse wooden slide ending in a soft tick | 2 | 160 | E5→C5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-011` | UI | Reset board | three quick descending wooden notes and a soft settle click | 1 | 300 | G5→E5→C5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-012` | UI | New site/chapter unlocks | warm three-note rising bell arpeggio with a golden shimmer | 1 | 700 | C5–E5–G5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-013` | UI | Album page opens | paper page turn with a single warm music-box note | 1 | 320 | A5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-014` | UI | Skip story beat | soft page-close flap with a muted tick | 1 | 120 | D5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-UI-015` | UI | Confirm dialog | firm warm wooden tap with a tiny bell tail | 1 | 160 | F5 | P2 | UI | Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound |
| `SFX-GP-001` | Gameplay | Loose piece collected | bright ascending three-note sparkle with a soft pop, one note per variant | 3 | 180 | C5–E5–G5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-002` | Gameplay | Rotate 90 degrees | short wooden ratchet tick with a tiny pitched tap, one pentatonic step per variant | 3 | 160 | C5–D5–E5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-003` | Gameplay | Resize Size I/II | soft balloon-like stretch pop with a rounded thump | 2 | 180 | E5–G5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-004` | Gameplay | Two triangles combine | two soft wooden pieces clicking together, followed by a warm rising chime | 2 | 260 | G5–A5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-005` | Gameplay | Square splits into triangles | single soft wooden pop splitting into two lighter clicks | 2 | 260 | E5→C5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-006` | Gameplay | Valid placement | satisfying rounded snap with a cream pop and short warm tail, pitch steps per variant | 3 | 200 | E5–G5–A5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-007` | Gameplay | Refused placement/transform | soft muted wobble with a gentle low marimba note, never a buzzer or buzz | 2 | 180 | D4–E4 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-008` | Gameplay | Story piece placed in Shift Socket | reversing blueprint flutter rising into a soft golden whoosh | 1 | 350 | A4→E5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-009` | Gameplay | New Shape sockets open | unfolding paper-ribbon whoosh resolving in a warm open chord | 2 | 600 | A5–C6 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-010` | Gameplay | Patch shifts form and passes gate | soft elastic morph boop with a tiny crystalline gate chime | 2 | 260 | G4–C5 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-011` | Gameplay | Structure restores | warm shimmering chord swell with gentle wooden bloom and distant bells | 1 | 1200 | C5–E5–G5–C6 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-GP-012` | Gameplay | Fit Board completes | triumphant rounded marimba-and-bell cadence with a soft low pad | 1 | 1600 | C5–E5–G5–A5–C6 | P1 | SFX | Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line) |
| `SFX-OBJ-001` | Gameplay | Idle socket near | soft glassy hum, very quiet, seamless loop | 1 | 1200 | A4 | P1 | SFX | Visual socket/piece glow, blueprint unfold, memory card or finale card |
| `SFX-OBJ-002` | Gameplay | Explore Fit Board anchor near | gentle warm wooden resonance loop, inviting | 1 | 1000 | C4 | P1 | SFX | Visual socket/piece glow, blueprint unfold, memory card or finale card |
| `SFX-OBJ-003` | Gameplay | Piece card lands in tray | soft felt tap with a tiny cream pop | 2 | 180 | D5 | P1 | SFX | Visual socket/piece glow, blueprint unfold, memory card or finale card |
| `SFX-OBJ-004` | Gameplay | New Shape sockets unfold | crisp paper sheet unfolding with a light wooden flutter | 1 | 420 | F5 | P1 | SFX | Visual socket/piece glow, blueprint unfold, memory card or finale card |
| `SFX-OBJ-005` | Gameplay | Memory beat shown | warm music-box two-note chime with a soft glass halo | 2 | 900 | G5→A5 | P1 | SFX | Visual socket/piece glow, blueprint unfold, memory card or finale card |
| `SFX-OBJ-006` | Gameplay | Finale completes | wide golden chord bloom with soft bells, ribbons and a gentle low swell | 1 | 3000 | C5–E5–G5–C6–E6 | P1 | SFX | Visual socket/piece glow, blueprint unfold, memory card or finale card |
| `SFX-CHAR-001` | CH-01 | Patch becomes Square | soft clay squish landing with a rounded wooden plunk | 1 | 250 | F4→C5 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-002` | CH-01 | Patch becomes Circle | bouncy balloon squish with a light glass ping | 1 | 250 | G4→D5 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-003` | CH-01 | Patch becomes Triangle | crisp paper-fold swish with a small triangle chime | 1 | 250 | A4→E5 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-004` | CH-01 | Patch becomes Misfit | playful wobbling clay squish with a bright surprising sparkle | 1 | 300 | E4→B4 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-005` | CH-02 | Quill speaks/flutters | paper-flutter chirp with a bright tiny trill, warm not shrill | 2 | 220 | E5–A5 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-006` | CH-03 | Mara speaks/idles | soft ticking purr with a warm brass hum | 2 | 500 | C4–G4 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-007` | CH-04 | Tovan speaks/idles | low gentle stone rumble like a kind chuckle | 2 | 600 | A2–E3 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-008` | CH-05 | Nix speaks/peeks | bright playful pop-giggle with a wooden bounce | 2 | 350 | G5–C6 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-CHAR-009` | CH-06 | Curator speaks/bows | soft glass bell tone with a low choir-like hum, dignified and kind | 2 | 700 | E4–B4 | P2 | Characters | Character animation + on-screen dialogue text or caption |
| `SFX-AMB-001` | Environment | CH-01 explore/map | soft morning breeze, distant glass wind chimes, gentle floating air; seamless loop | 1 | 8000 | N/A | P3 | Ambience | Ambient visual loop only; no gameplay information |
| `SFX-AMB-002` | Environment | CH-02 explore/map | warm village breeze, soft lantern creaks, distant wooden wind-toys; seamless loop | 1 | 8000 | N/A | P3 | Ambience | Ambient visual loop only; no gameplay information |
| `SFX-AMB-003` | Environment | CH-03 explore/map | quiet archive air, soft rustling pages, distant paper-bird wing flutter; seamless loop | 1 | 8000 | N/A | P3 | Ambience | Ambient visual loop only; no gameplay information |
| `SFX-AMB-004` | Environment | CH-04 explore/map | airy high-altitude wind, gentle frame resonance, soft prism shimmer; seamless loop | 1 | 8000 | N/A | P3 | Ambience | Ambient visual loop only; no gameplay information |

**Variant outputs:** for each base ID with `N > 1`, outputs are `SFX-...-v1` … `SFX-...-vN` (69 files total: UI 19, GP 24, OBJ 8, Characters 14, Ambience 4). Repeated actions use 2–4 % random pitch variation and rotate variants; no same-variant repeat twice in a row for pickup/rotate/snap (`SFX-GP-001/002/006`).

## 4. Music system (`MUS-*`, 14 tracks/layers)

| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |
|---|---|---|---|---|---|---|---|---|
| `MUS-001` | Menu theme | Main Menu | warm, inviting, curious | 84 | G major | 72 s loop | loop 0–72 s, -16 LUFS integrated, -1 dBTP max | In 600 ms / out 500 ms |
| `MUS-002` | Map theme | Chapter Map | gentle journey, open sky | 80 | D major | 80 s loop | loop 0–80 s, -16 LUFS, -1 dBTP max | In 600 ms / out 500 ms |
| `MUS-003` | Chapter 1 base — The Empty Space | CH-01 explore/map/Fit Board | curious morning, fragile hope | 86 | C major | 96 s loop | loop 0–96 s, -16 LUFS, -1 dBTP max | In 800 ms / out 600 ms |
| `MUS-004` | Chapter 1 sparkle layer | CH-01 adaptive layer | delight, restoration | 86 | C major | 96 s loop | loop 0–96 s, mixed +4 dB over base when triggered; -16 LUFS full mix | In 900 ms / out 700 ms |
| `MUS-005` | Chapter 2 base — Lantern Hollow & Stonebrow | CH-02 explore/map/Fit Board | warm community, golden hour | 88 | F major | 104 s loop | loop 0–104 s, -16 LUFS, -1 dBTP max | In 800 ms / out 600 ms |
| `MUS-006` | Chapter 3 base — The Quiet Archive | CH-03 explore/map/Fit Board | mysterious but gentle, reflective | 76 | D minor | 112 s loop | loop 0–112 s, -16 LUFS, -1 dBTP max | In 800 ms / out 600 ms |
| `MUS-007` | Chapter 4 base — The Great Frame | CH-04 explore/map/Fit Board | awe, resolve, rising hope | 92 | E major (lydian colour) | 112 s loop | loop 0–112 s, -16 LUFS, -1 dBTP max | In 800 ms / out 600 ms |
| `MUS-008` | Restoration stinger | Site completion / chapter milestone | warm release, pride | 90 | C major | 6 s one-shot | play from 0 s; no loop; -16 LUFS, -1 dBTP max | In 0 ms / out 300 ms |
| `MUS-009` | Epilogue theme | SCR-PLAY-06 epilogue and Credits | closure, home, gentle joy | 84 | F major | 78 s (24 s featured phrase then loop 0–78 s) | intro 0–24 s, loop 24–78 s; -16 LUFS, -1 dBTP max | In 500 ms / out 900 ms |
| `MUS-010` | Memory theme | Story beats and Album replay | tender recollection | 72 | A major | 24 s loop | loop 0–24 s, -18 LUFS under dialogue card, -1 dBTP max | In 400 ms / out 400 ms |
| `MUS-011` | Chapter 2 lantern layer | CH-02 adaptive layer | delight, community glow | 88 | F major | 104 s loop | loop 0–104 s, +4 dB layer when combo≥3 or restoration; -16 LUFS full mix | In 900 ms / out 700 ms |
| `MUS-012` | Chapter 3 paper layer | CH-03 adaptive layer | curiosity, unfolding discovery | 76 | D minor | 112 s loop | loop 0–112 s, +4 dB layer when combo≥3 or restoration; -16 LUFS full mix | In 900 ms / out 700 ms |
| `MUS-013` | Chapter 4 frame layer | CH-04 adaptive layer | awe, prism light, belonging | 92 | E major | 112 s loop | loop 0–112 s, +4 dB layer when combo≥3 or restoration; -16 LUFS full mix | In 900 ms / out 700 ms |
| `MUS-014` | Finale bloom theme | LVL-04-06 finale / DM-018 | peak belonging, release | 90 | E major | 46 s one-shot (orchestrated phrase) | play from 0 s; no loop; -15 LUFS integrated, -1 dBTP max | In 500 ms / out 900 ms |

- **Adaptive layers:** CH-01 layer `MUS-004`, CH-02 layer `MUS-011`, CH-03 layer `MUS-012`, CH-04 layer `MUS-013`; +4 dB over base, fade in 900 ms when combo ≥ 3, ShiftTransition starts or restoration begins; fade out 700 ms after 3 s without a trigger. Base tracks are `MUS-003/005/006/007`.
- **Transitions:** Menu `MUS-001` ↔ Map `MUS-002` crossfade 600 ms; Map ↔ chapter base crossfade 800 ms; Fit Board uses the chapter track continuously (no restart on board enter); completion plays `MUS-008` stinger 6 s over a ducked chapter base; Memory Beat plays `MUS-010` under a −6 dB chapter duck; finale `MUS-014` (46 s) → epilogue `MUS-009` after 1500 ms quiet afterglow (fade 500 ms).
- **Silence/quiet dip:** 150–300 ms music duck (−12 dB) + SFX dip before `DM-008` Shift, `DM-010` Fit complete, `DM-011` restoration, `DM-018` finale bloom and `DM-019` epilogue; no more than one peak phrase at a time (order in `reward-map.md` §3).
- **Pause/focus:** Pause/background ducks music and ambience to −12 dB within 80 ms, pauses ambient loops; Resume fades back 250 ms; web focus loss (not a target platform) would mute; mobile audio interruptions follow platform focus rules.
- **Stingers:** `MUS-008` restoration 6 s, `MUS-014` finale bloom 46 s, `MUS-010` memory 24 s loop (fades at end of beat); no fail stinger exists.

## 5. Mixing, technical, sound-off and haptics

### 5.1 Mixer groups and loudness

| Group | Default level (dB, `ASM`) | Contents | Ducking rule |
|---|---|---|---|
| Master | 0 | All groups | Global mute/slider |
| Music | −4 | `MUS-*` base, layers, stingers | −12 dB under payoff quiet dip; −6 dB under memory beat |
| SFX | −2 | `SFX-GP-*`, `SFX-OBJ-*` | No music-style duck; ambience group ducks −8 dB under popups |
| UI | −3 | `SFX-UI-*` | No duck; priority above gameplay |
| Characters | −4 | `SFX-CHAR-*` | −6 dB under memory card music |
| Ambience | −10 | `SFX-AMB-*` | Paused on pause/background; −8 dB during Fit Board focus |

- **Loudness target (`ASM`):** music −16 LUFS integrated, peaks below −1 dBTP (MUS-010 −18 LUFS under text, MUS-014 −15 LUFS); SFX mastered peak ≤ −3 dBFS, no clipping; verify per platform with a loudness meter before release (`TC-AUD-003`).
- **Voice limit:** 16 simultaneous SFX voices (UI 4, SFX 6, Characters 3, Ambience 3); priority UI/GP snap > Characters > Ambience; steal the oldest lowest-priority quietest voice; never steal a playing payoff/stinger.
- **Pitch variation:** 2–4 % on repeated one-shots (`SFX-GP-001/002/006`, `SFX-UI-001/010`); no random pitch on narrative chimes or music.
- **Formats/import:** 48 kHz source WAV; music/ambience OGG Vorbis q5–6 mobile, PCM/ADPCM desktop cache; SFX mono 16-bit 48 kHz (stereo only for ambience/music); loop metadata set; normalize to targets; load chapter audio via Addressables group, unload when leaving chapter; audio memory ≤ 40 MB mobile / ≤ 60 MB desktop (`ASM`).
- **Audio focus:** phone calls/notifications/app switches pause music/ambience, preserve position, restore after interruption; low-battery/airplane mode has no special effect (offline game); first user gesture initializes audio (mobile guidance).

### 5.2 Sound-off mode

Every critical cue has a visual/text substitute (last column of §3.1): piece pickup shows the card + counter; rotate/resize show piece + badge; combine/split show new card(s) + labels; snap shows ring + socket fill; invalid shows badge + exact refusal line; Shift shows the new-shape board + label; restoration shows the restored structure + card; memory text is always on screen; hints are text + highlight; gate prompts are text + chip; tutorial prompts are text + hand/arrow. **A player can complete the entire game mute** (`TC-A11Y-004`).

### 5.3 Haptics map

| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |
|---|---|---|---|---|---|
| `HAP-001` | Tick / rotate / hint / UI focus | Single light pulse | 20 % (8 ms) | Android, iOS; none on desktop | Settings → Haptics toggle; visual ring/badge |
| `HAP-002` | Pickup / resize / snap / split / tutorial success | Single pulse + tiny tap | 30 % (12 ms) | Android, iOS; none on desktop | Settings toggle; visual badge check + sound |
| `HAP-003` | Combine / Album page / node unlock | Double light tap | 40 % (18 ms) | Android, iOS; none on desktop | Settings toggle; visual chevron ring + sound |
| `HAP-004` | Design Shift / memory / Fit complete | Short ramp pulse | 55 % (25 ms) | Android, iOS; none on desktop | Settings toggle; visual seal/shift card + sound |
| `HAP-005` | Restoration / chapter milestone / finale bloom | Soft double pulse | 65 % (35 ms) | Android, iOS; none on desktop | Settings toggle; visual restoration card + sound |
| `HAP-006` | Epilogue legacy | Gentle triple swell | 75 % (45 ms) | Android, iOS; none on desktop | Settings toggle; static epilogue card + music |
| `HAP-007` | Invalid drop / locked action | Single soft micro-pulse | 15 % (6 ms) | Android, iOS; none on desktop | Settings toggle; soft refusal badge + text |

Haptics are optional, never the only feedback, and default on where the platform supports them, with a prominent independent toggle in Settings (`SCR-SYS-02`); the toggle state persists and non-haptic fallbacks exist for every event (`ASM`; validate comfort in playtest).

### 5.4 Audio asset list summary

All audio is original/project-owned or commissioned with licence recorded in `release-legal.md`; generated prompt rows and exact specs in `asset-engine.md` Batches 8–9. No third-party music, sample packs or existing game sounds are used. Every variant/track has an output row and an acceptance check (duration ±10 %, loudness, loop seam, no clipping).

## 6. Acceptance criteria

- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute (§2, §3, §5.2).
- [x] Every category that exists (screens, buttons, objects, characters, win/fail, tutorial, ambient layers) has real `ANM` IDs with required columns (§2.1).
- [x] Buttons have the full state animation set with exact ms timings and depth travel (§2.2, `ANM-UI-004`).
- [x] Every background/foreground layer has an ambient loop ID (16 `ANM-AMB-*` rows, §2).
- [x] Every colour-combo step has an animation and pitch pairing (`ANM-VFX-001..006`, `MUS` layers, `reward-map.md` §1).
- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set (§4–5).
- [x] Loudness target and per-platform verification are stated (§5.1; measured verification `HOLD`).
- [x] Reduced-motion alternatives, photosensitivity limits and sound-off path are complete (§2.4–5.2).
- [x] Haptics have a map, toggle and non-haptic fallback (§5.3).
- [x] Licences are recorded for every sound, track and font (all audio original/project-owned; fonts `LIC-001/002`).

**Compliance note:** this file owns the animation register, audio direction/SFX/MUS/HAP specs, mixing, sound-off and reduced-motion animation rules. Timing intensity and combo values follow `references/game-feel-and-reward.md`/`reward-map.md`; measurable limits follow `accessibility-localization.md`. All rows are `Specified`; device/audio/visual verification of every `ANM`/`SFX`/`MUS`/`HAP` ID is `HOLD` until a build exists.

