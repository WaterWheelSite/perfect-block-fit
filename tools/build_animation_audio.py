#!/usr/bin/env python3
"""Generate animation-audio.md from the canonical ANM/SFX/MUSIC/ANJ specs in build_assets.py."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_assets as ba  # noqa: E402  (also regenerates asset-engine.md and asset-register.csv)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "animation-audio.md"

HAP = [
    ("HAP-001", "Tick / rotate / hint / UI focus", "Single light pulse", "20 % (8 ms)", "Android, iOS; none on desktop", "Settings → Haptics toggle; visual ring/badge"),
    ("HAP-002", "Pickup / resize / snap / split / tutorial success", "Single pulse + tiny tap", "30 % (12 ms)", "Android, iOS; none on desktop", "Settings toggle; visual badge check + sound"),
    ("HAP-003", "Combine / Album page / node unlock", "Double light tap", "40 % (18 ms)", "Android, iOS; none on desktop", "Settings toggle; visual chevron ring + sound"),
    ("HAP-004", "Design Shift / memory / Fit complete", "Short ramp pulse", "55 % (25 ms)", "Android, iOS; none on desktop", "Settings toggle; visual seal/shift card + sound"),
    ("HAP-005", "Restoration / chapter milestone / finale bloom", "Soft double pulse", "65 % (35 ms)", "Android, iOS; none on desktop", "Settings toggle; visual restoration card + sound"),
    ("HAP-006", "Epilogue legacy", "Gentle triple swell", "75 % (45 ms)", "Android, iOS; none on desktop", "Settings toggle; static epilogue card + music"),
    ("HAP-007", "Invalid drop / locked action", "Single soft micro-pulse", "15 % (6 ms)", "Android, iOS; none on desktop", "Settings toggle; soft refusal badge + text"),
]

PRIO = {"UI": "P2", "SFX": "P1", "Characters": "P2", "Ambience": "P3"}


def sound_off(x: dict) -> str:
    s = x["id"]
    if s.startswith("SFX-UI"):
        return "Visual button/toggle/popup state change + on-screen label; no meaning carried only by sound"
    if s.startswith("SFX-GP"):
        return "Visual feedback ANM + badge/text (e.g., snap ring, shift card, restoration card, refusal line)"
    if s.startswith("SFX-OBJ"):
        return "Visual socket/piece glow, blueprint unfold, memory card or finale card"
    if s.startswith("SFX-CHAR"):
        return "Character animation + on-screen dialogue text or caption"
    if s.startswith("SFX-AMB"):
        return "Ambient visual loop only; no gameplay information"
    return "Visual/text equivalent"


def music_fade(m: dict) -> str:
    mid = m[0]
    if mid == "MUS-008":
        return "In 0 ms / out 300 ms"
    if mid in {"MUS-010"}:
        return "In 400 ms / out 400 ms"
    if mid in {"MUS-009", "MUS-014"}:
        return "In 500 ms / out 900 ms"
    if "layer" in m[1].lower():
        return "In 900 ms / out 700 ms"
    if mid in {"MUS-001", "MUS-002"}:
        return "In 600 ms / out 500 ms"
    return "In 800 ms / out 600 ms"


D: list[str] = []
D.append("# Animation, Audio and Haptics")
D.append("")
D.append("Owner module: `modules/animation-and-audio.md`. Feedback intensity, reward colour-combo timings and sound-reward psychology are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility limits by `accessibility-localization.md`. Generated from the canonical spec by `tools/build_animation_audio.py` — every `ANM-*`, `SFX-*`, `MUS-*` and `HAP-*` ID resolves in `id-registry.md` and `asset-engine.md`.")
D.append("")
D.append("## 1. Animation principles")
D.append("")
D.append("- Feedback begins within **100 ms** of input (tick, press, drag lift, snap, refusal). A tap with no visible, audible or haptic response is a defect.")
D.append("- Animate what communicates state, character, input or payoff. Background layers and ambient loops are cheap, paused when the screen is inactive, and never obscure gameplay.")
D.append("- Every animation that changes state has a deterministic end state; interrupts jump to the end state or crossfade safely. The board can never stick mid-animation (the logic state changes instantly; animations are presentation-only except `SYS-011` ShiftTransition, which locks input for 700 ms).")
D.append("- Use squash-and-stretch, anticipation, follow-through, overlapping action and easing. No animation relies on colour alone; every reward hit maps to a `reward-map.md` combo step and has a reduced-motion alternative.")
D.append("- **2.5D rule:** depth is sold through lit top-left highlights, shaded bottom-right edges, bevel travel on press, soft bottom-right shadow shift and layered parallax; no runtime 3D meshes.")
D.append("")
D.append("## 2. Animation register (71 IDs)")
D.append("")
D.append("`ANM-CHAR-001/002/003/004/005/007` are generated 6/4/8/6/4/6-frame sprite sheets (Batch 7 in `asset-engine.md`); the remaining 65 are procedural tweens/VFX on `AST-*` sprites (asset-engine §11.2).")
D.append("")
D.append("| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |")
D.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for a in ba.ANM:
    D.append(f"| `{a['id']}` | {a['target']} | {a['trigger']} | {a['desc']} | {a['dur']} | {a['easing']} | {'Yes' if a['loop'] else 'No'} | {a['layers']} | {a['interrupt']} | {a['rm']} | {a['sfx']} | {a['hap']} | {a['prio']} |")
D.append("")
D.append("### 2.1 Required coverage map")
D.append("")
D.append("| Category | Covered by | Notes |")
D.append("|---|---|---|")
D.append("| App/screen transitions | `ANM-UI-001/002/003/006`, `ANM-CAM-003/004` | Boot, menu, popups, toasts, chapter reveal |")
D.append("| Menu and UI controls | `ANM-UI-004/005/007/008`, all button components | Full press-down (80 ms), spring-back (120–220 ms), focus pulse, disabled static, locked wiggle via `ANM-OBJ-009`-style nudge |")
D.append("| Map | `ANM-MAP-001..006` | Node unlock, path draw, marker hop, chapter reveal, completion flourish, ambient drift |")
D.append("| Gameplay objects | `ANM-OBJ-001..012` | Idle, pickup, drag, rotate, resize, combine, split, snap, invalid, socket open, Shift wave, restoration |")
D.append("| Characters | `ANM-CHAR-001..011` | Patch idle/walk/morph/celebrate/comfort/surprised; Quill hover; Mara/Tovan/Nix idle; Curator bow |")
D.append("| Feedback juice / combo | `ANM-VFX-001..008`, `ANM-UI-004`, `ANM-OBJ-008` | Steps 1–6, memory wisp, sound-off cue, squash/stretch |")
D.append("| Win/fail sequences | `ANM-END-001/002/003`, `ANM-OBJ-012`, `ANM-CHAR-004` | No fail sequence exists (no-fail game); refusal comfort `ANM-OBJ-009` + `ANM-CHAR-005` |")
D.append("| Tutorial | `ANM-TUT-001/002/003`, `ANM-UI-005` | Hand tap, drag path, wrong-input nudge, hint pulse |")
D.append("| Reward milestones | `ANM-VFX-004/005/006`, `ANM-OBJ-012`, `ANM-END-001..003` | Fit, restoration, chapter, finale, epilogue |")
D.append("| Ambient layers | `ANM-AMB-001..004` (CH-01), `011..014` (CH-02), `021..024` (CH-03), `031..034` (CH-04) | Far, mid, near, foreground for every chapter; 8 s/10 s loops |")
D.append("| Combo steps | `ANM-VFX-001..006` | Step 1 tick → step 6 legacy; hex/timing in `reward-map.md` §1 |")
D.append("")
D.append("### 2.2 2.5D animation rules")
D.append("")
D.append("- **Button depth travel:** primary 10 px, secondary 8 px, icon 3 px (cards 6 px lift on select); press within 80 ms, shadow shrinks 50 %, release spring 120–220 ms (`ANM-UI-004`).")
D.append("- **Layer parallax:** far 0.15, mid 0.40, near 0.80, foreground 1.20 (`ASM`); horizontal only, capped at 8–12 px of drift; no vertical camera bob that could cause motion discomfort.")
D.append("- **Shadow direction:** always bottom-right; a piece lifted for drag gains +2 px shadow offset; a pressed button loses its lip and shadow.")
D.append("- **Squash and stretch:** characters/pieces keep volume; max 1.12 / 0.92 scale unless a reward step explicitly says 1.15; no rubber-stretch beyond the specified values.")
D.append("- **Piece transforms:** rotate 160 ms, resize 180 ms, combine/split 260 ms, snap 180 ms; Shift locks 700 ms; restoration 3000 ms (chapter 2500 ms).")
D.append("- **Interrupt rule:** rule state is applied at input time; if an animation is interrupted by pause, backgrounding, Undo or Reset, it completes instantly to its deterministic end pose and never leaves a half-open popup or half-rotated piece.")
D.append("")
D.append("### 2.3 Performance rules")
D.append("")
D.append("- Sprite sheets: 6 character sheets at 256 px cells (Patch idle/walk/morph/celebrate/comfort, Quill hover); all other character/UI motion is procedural tweening on static sprites. No skeletal rigs at launch.")
D.append("- Particle caps: ≤ 60 live particles per reward step (step 6), ≤ 40 per restoration, ≤ 24 per snap, pooled per layer; stop spawning and clear when a popup opens, on pause, or when the screen is hidden.")
D.append("- Ambient loops: 1 animator per layer, no per-frame allocations, paused offscreen; foreground layers fade to 35 % during Fit Board view.")
D.append("- Update budget (`ASM`): ≤ 2 ms CPU for all animation/VFX on low-end Android; ≤ 80 draw calls worst case LVL-04-06; atlas limits per `art-assets.md` §5.")
D.append("- Camera motion: `ANM-CAM-001` 350 ms, `ANM-CAM-002` 220 ms capped at 3 % push, `ANM-CAM-003` 1000 ms 4 % pull; no continuous camera shake anywhere.")
D.append("")
D.append("### 2.4 Reduced-motion mode (exact list)")
D.append("")
D.append("**Removed/simplified:** all screen shake (none exists), camera pushes/pans (`ANM-CAM-001/002/003` → `ANM-CAM-004` 0 ms cut), parallax and ambient drift (`ANM-AMB-*` static), combo/payoff particle bursts and flashes (`ANM-VFX-001..006` → static outline/card/icon), confetti, button bounce/spring (static pressed state), hand/arrow bouncing (`ANM-TUT-001/002` → static hand/path), character idle/walk/morph sheet sweeps (static frame / crossfade), map drift and path draw (instant), Shift wave (instant board + static before/after card), restoration motion (static restored card).")
D.append("")
D.append("**Replaced by:** static outlines, colour cards, badges/checks, text labels, the same sound cues (music/SFX unchanged unless separately muted) and haptics if enabled. The full game remains completable; see `TC-A11Y-006`.")
D.append("")
D.append("### 2.5 Photosensitivity")
D.append("")
D.append("- Maximum **3 flashes per second**; each reward trigger produces at most one peak glow (no repeating strobe); no full-screen white flash; the brightest wash in step 6 is panel-scoped and ≤ 60 % opacity.")
D.append("- Flash review covers `ANM-VFX-004/005/006`, `ANM-OBJ-011/012`, `ANM-END-001/002/003`, `ANM-AMB-*`; all use soft alpha ramps ≥ 80 ms and no hard on/off inversion.")
D.append("- `TC-A11Y-005` frame-by-frame review is a P0 test; `TC-A11Y-006` reduced-motion full playthrough is P0.")
D.append("")
D.append("### 2.6 Naming and acceptance")
D.append("")
D.append("- ANM IDs: `ANM-<AREA>-<NNN>` with AREA ∈ {UI, MAP, CHAR, OBJ, VFX, CAM, AMB, TUT, END}; sheets use `ANM-CHAR-<NNN>-sheet` in the prompt pack. Every row has trigger, duration, easing, loop flag, interrupt rule, reduced-motion alternative, SFX, haptic and priority.")
D.append("")
D.append("## 3. Audio direction and sound specification")
D.append("")
D.append("- **Mood/instruments:** warm toy-instrument storybook — marimba, music box, felt piano, nylon guitar, glockenspiel/celesta, soft strings, gentle wooden/paper percussion, lantern bells, airy pads. No harsh alarms, buzzers, sirens, heavy drums or menacing drones.")
D.append("- **Character sound personality:** Patch = soft chime/hum + clay squishes (`SFX-CHAR-001..004`); Quill = paper-flutter chirp (`005`); Mara = ticking purr/brass hum (`006`); Tovan = low kind stone rumble (`007`); Nix = bright pop-giggle (`008`); Curator = soft glass bell tone (`009`). No voice-over or words at launch.")
D.append("- **Music/feedback relationship:** chapter base tracks are gentle and leave room for SFX; the adaptive layer fades in at combo ≥ 3, during Shift or restoration; payoff uses a 150–300 ms music/audio quiet dip before the biggest sound; sound-off is fully supported.")
D.append("")
D.append("### 3.1 Sound effects (`SFX-*`, 46 base IDs → 69 variant outputs)")
D.append("")
D.append("| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |")
D.append("|---|---|---|---|---|---|---|---|---|---|")
for x in ba.SFX:
    target = x["char"] if x["char"] != "-" else ("Environment" if x["group"] == "Ambience" else "UI" if x["group"] == "UI" else "Gameplay")
    D.append(f"| `{x['id']}` | {target} | {x['moment']} | {x['desc']} | {x['variants']} | {x['length']} | {x['pitch']} | {PRIO.get(x['group'], 'P2')} | {x['group']} | {sound_off(x)} |")
D.append("")
D.append("**Variant outputs:** for each base ID with `N > 1`, outputs are `SFX-...-v1` … `SFX-...-vN` (69 files total: UI 19, GP 24, OBJ 8, Characters 14, Ambience 4). Repeated actions use 2–4 % random pitch variation and rotate variants; no same-variant repeat twice in a row for pickup/rotate/snap (`SFX-GP-001/002/006`).")
D.append("")
D.append("## 4. Music system (`MUS-*`, 14 tracks/layers)")
D.append("")
D.append("| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |")
D.append("|---|---|---|---|---|---|---|---|---|")
for m in ba.MUSIC:
    mid, name, use, mood, inst, bpm, key, length, loop, neg = m
    D.append(f"| `{mid}` | {name} | {use} | {mood} | {bpm} | {key} | {length} | {loop} | {music_fade(m)} |")
D.append("")
D.append("- **Adaptive layers:** CH-01 layer `MUS-004`, CH-02 layer `MUS-011`, CH-03 layer `MUS-012`, CH-04 layer `MUS-013`; +4 dB over base, fade in 900 ms when combo ≥ 3, ShiftTransition starts or restoration begins; fade out 700 ms after 3 s without a trigger. Base tracks are `MUS-003/005/006/007`.")
D.append("- **Transitions:** Menu `MUS-001` ↔ Map `MUS-002` crossfade 600 ms; Map ↔ chapter base crossfade 800 ms; Fit Board uses the chapter track continuously (no restart on board enter); completion plays `MUS-008` stinger 6 s over a ducked chapter base; Memory Beat plays `MUS-010` under a −6 dB chapter duck; finale `MUS-014` (46 s) → epilogue `MUS-009` after 1500 ms quiet afterglow (fade 500 ms).")
D.append("- **Silence/quiet dip:** 150–300 ms music duck (−12 dB) + SFX dip before `DM-008` Shift, `DM-010` Fit complete, `DM-011` restoration, `DM-018` finale bloom and `DM-019` epilogue; no more than one peak phrase at a time (order in `reward-map.md` §3).")
D.append("- **Pause/focus:** Pause/background ducks music and ambience to −12 dB within 80 ms, pauses ambient loops; Resume fades back 250 ms; web focus loss (not a target platform) would mute; mobile audio interruptions follow platform focus rules.")
D.append("- **Stingers:** `MUS-008` restoration 6 s, `MUS-014` finale bloom 46 s, `MUS-010` memory 24 s loop (fades at end of beat); no fail stinger exists.")
D.append("")
D.append("## 5. Mixing, technical, sound-off and haptics")
D.append("")
D.append("### 5.1 Mixer groups and loudness")
D.append("")
D.append("| Group | Default level (dB, `ASM`) | Contents | Ducking rule |")
D.append("|---|---|---|---|")
D.append("| Master | 0 | All groups | Global mute/slider |")
D.append("| Music | −4 | `MUS-*` base, layers, stingers | −12 dB under payoff quiet dip; −6 dB under memory beat |")
D.append("| SFX | −2 | `SFX-GP-*`, `SFX-OBJ-*` | No music-style duck; ambience group ducks −8 dB under popups |")
D.append("| UI | −3 | `SFX-UI-*` | No duck; priority above gameplay |")
D.append("| Characters | −4 | `SFX-CHAR-*` | −6 dB under memory card music |")
D.append("| Ambience | −10 | `SFX-AMB-*` | Paused on pause/background; −8 dB during Fit Board focus |")
D.append("")
D.append("- **Loudness target (`ASM`):** music −16 LUFS integrated, peaks below −1 dBTP (MUS-010 −18 LUFS under text, MUS-014 −15 LUFS); SFX mastered peak ≤ −3 dBFS, no clipping; verify per platform with a loudness meter before release (`TC-AUD-003`).")
D.append("- **Voice limit:** 16 simultaneous SFX voices (UI 4, SFX 6, Characters 3, Ambience 3); priority UI/GP snap > Characters > Ambience; steal the oldest lowest-priority quietest voice; never steal a playing payoff/stinger.")
D.append("- **Pitch variation:** 2–4 % on repeated one-shots (`SFX-GP-001/002/006`, `SFX-UI-001/010`); no random pitch on narrative chimes or music.")
D.append("- **Formats/import:** 48 kHz source WAV; music/ambience OGG Vorbis q5–6 mobile, PCM/ADPCM desktop cache; SFX mono 16-bit 48 kHz (stereo only for ambience/music); loop metadata set; normalize to targets; load chapter audio via Addressables group, unload when leaving chapter; audio memory ≤ 40 MB mobile / ≤ 60 MB desktop (`ASM`).")
D.append("- **Audio focus:** phone calls/notifications/app switches pause music/ambience, preserve position, restore after interruption; low-battery/airplane mode has no special effect (offline game); first user gesture initializes audio (mobile guidance).")
D.append("")
D.append("### 5.2 Sound-off mode")
D.append("")
D.append("Every critical cue has a visual/text substitute (last column of §3.1): piece pickup shows the card + counter; rotate/resize show piece + badge; combine/split show new card(s) + labels; snap shows ring + socket fill; invalid shows badge + exact refusal line; Shift shows the new-shape board + label; restoration shows the restored structure + card; memory text is always on screen; hints are text + highlight; gate prompts are text + chip; tutorial prompts are text + hand/arrow. **A player can complete the entire game mute** (`TC-A11Y-004`).")
D.append("")
D.append("### 5.3 Haptics map")
D.append("")
D.append("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |")
D.append("|---|---|---|---|---|---|")
for h in HAP:
    D.append(f"| `{h[0]}` | {h[1]} | {h[2]} | {h[3]} | {h[4]} | {h[5]} |")
D.append("")
D.append("Haptics are optional, never the only feedback, and default on where the platform supports them, with a prominent independent toggle in Settings (`SCR-SYS-02`); the toggle state persists and non-haptic fallbacks exist for every event (`ASM`; validate comfort in playtest).")
D.append("")
D.append("### 5.4 Audio asset list summary")
D.append("")
D.append("All audio is original/project-owned or commissioned with licence recorded in `release-legal.md`; generated prompt rows and exact specs in `asset-engine.md` Batches 8–9. No third-party music, sample packs or existing game sounds are used. Every variant/track has an output row and an acceptance check (duration ±10 %, loudness, loop seam, no clipping).")
D.append("")
D.append("## 6. Acceptance criteria")
D.append("")
D.append("- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute (§2, §3, §5.2).")
D.append("- [x] Every category that exists (screens, buttons, objects, characters, win/fail, tutorial, ambient layers) has real `ANM` IDs with required columns (§2.1).")
D.append("- [x] Buttons have the full state animation set with exact ms timings and depth travel (§2.2, `ANM-UI-004`).")
D.append("- [x] Every background/foreground layer has an ambient loop ID (16 `ANM-AMB-*` rows, §2).")
D.append("- [x] Every colour-combo step has an animation and pitch pairing (`ANM-VFX-001..006`, `MUS` layers, `reward-map.md` §1).")
D.append("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set (§4–5).")
D.append("- [x] Loudness target and per-platform verification are stated (§5.1; measured verification `HOLD`).")
D.append("- [x] Reduced-motion alternatives, photosensitivity limits and sound-off path are complete (§2.4–5.2).")
D.append("- [x] Haptics have a map, toggle and non-haptic fallback (§5.3).")
D.append("- [x] Licences are recorded for every sound, track and font (all audio original/project-owned; fonts `LIC-001/002`).")
D.append("")
D.append("**Compliance note:** this file owns the animation register, audio direction/SFX/MUS/HAP specs, mixing, sound-off and reduced-motion animation rules. Timing intensity and combo values follow `references/game-feel-and-reward.md`/`reward-map.md`; measurable limits follow `accessibility-localization.md`. All rows are `Specified`; device/audio/visual verification of every `ANM`/`SFX`/`MUS`/`HAP` ID is `HOLD` until a build exists.")
D.append("")

OUT.write_text("\n".join(D) + "\n", encoding="utf-8")
print(f"Wrote {OUT.relative_to(ROOT)}: {len(ba.ANM)} ANM, {len(ba.SFX)} SFX base ({sum(x['variants'] for x in ba.SFX)} outputs), {len(ba.MUSIC)} MUS, {len(HAP)} HAP")
