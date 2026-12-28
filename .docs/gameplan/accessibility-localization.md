# Accessibility and Localization

Owner module: `modules/accessibility-and-localization.md`. Deep rules (contrast, colour-blind, sound-off, reduced motion, text scaling, screen reader, keyboard, touch, haptics, high contrast, photosensitivity, captions) are owned here; UI tokens are in `screens-and-ui.md` §5–8; motion/audio details in `animation-audio.md`; story text in `narrative.md`.

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance criterion | Test IDs |
|---|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text (≥ 28 px bold / 40 px regular at 1080p) and essential UI/graphics ≥ **3:1**; colour is never the only signal | Contrast check on every token pair in `screens-and-ui.md` §5: measured pairs pass (ink on parchment 12.15:1, ink-2 on surface 5.51:1, cream on primary 5.12:1, cream on secondary 5.20:1, focus ring vs parchment 5.6:1). No text pair below 4.5:1; UI borders/rings ≥ 3:1. | `TC-A11Y-001` |
| Colour-blind modes | Palette variant plus shape, icon, pattern or text backup for every colour-coded gameplay element | Simulate protanopia, deuteranopia, tritanopia on all piece/socket badges + map nodes + rewards. Square = square + 3 dots, Triangle = triangle + chevrons, Round = circle + concentric rings, Irregular = L + zigzag, Open = dashed square + plus, Patch = heart-notch + L. No state is distinguishable by colour alone. | `TC-A11Y-002`, `TC-A11Y-003` |
| High contrast | Optional high-contrast mode in Settings | Stronger ink outlines (6 px) + flat high-contrast fills; family patterns remain; focus ring visible; toggle applies immediately and persists; visual check in bright/dim scenes. | `TC-A11Y-009` |
| Sound-off play | Entire game completable with sound off; every critical audio cue has a visual, text or haptic substitute | Complete tutorial + one site per chapter with mute on; every `SFX`/`MUS` row in `animation-audio.md` has a visual/text substitute; story text always on screen; gate/hint feedback visual. | `TC-A11Y-004`, `TC-AUD-005`, `TC-TUT-005` |
| Reduced motion | Settings toggle removes screen shake (none), flash/particle bursts, zoom/camera pushes, rapid motion, parallax and ambient drift; replaces with static outlines, colour cards, text or sound | Compare animations with mode on: `ANM-CAM-001..003` → instant cut; `ANM-AMB-*` static; combo VFX → static ring/card; buttons static pressed state; full reduced-motion playthrough completes all site types. | `TC-A11Y-006`, `TC-ANI-005` |
| Text size | Settings option for larger text, at least **150 %** of body size without clipping or losing actions | Layout test at 100 % and 150 % across 5 aspect ratios; body minimum 22 px → 33 px at 150 %; buttons/captions wrap or scroll; no action becomes unreachable. | `TC-A11Y-007`, `TC-UI-005` |
| Screen reader and semantics | Every interactive element has a label and role; state changes announced; web controls keyboard reachable (desktop app parity) | Menu, gameplay HUD, Fit Board, settings, consent, Album: labels/roles/state present; piece cards announce family/size/rotation/belonging; sockets announce requirements; announcements for snap, refusal, completion, hint. Screen-reader pass on device/OS. | `TC-A11Y-008` |
| Keyboard and navigation | Complete menu, gameplay and settings by keyboard on desktop; visible focus; logical tab order; no focus trap | Tab/Shift+Tab, arrows, Enter, Esc, R/T/C/Z/H shortcuts; focus ring 3 px `#2B6CB0` + 1 px cream; focus restored after popup close; full keyboard playthrough of LVL-01-01..01-03. | `TC-A11Y-008`, `TC-UI-006` |
| Touch targets and one-hand play | Minimum **48×48 dp** targets; primary gameplay targets ≥ 64 dp; primary actions reachable one-handed on phones | Measure every interactive bound; 16 px min gap; move arrows bottom-left, action bar bottom-right, form chips bottom-centre within thumb reach; no target smaller than 48 dp in any screen at 1080p/phone scale. | `TC-A11Y-009`, `TC-UI-004` |
| Haptics toggle | Independent on/off in Settings; haptics never the only feedback | Toggle works immediately, persists; haptic events `HAP-001..007` all have non-haptic fallback (`animation-audio.md` §5.3). | `TC-AUD-005` |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; respect WCAG 2.2 / platform guidance | Frame-by-frame review of all VFX/transitions; each reward trigger ≤ 1 peak glow, soft alpha ramp ≥ 80 ms; step 6 panel wash ≤ 60 % opacity, panel-scoped; no sustained strobing. | `TC-A11Y-005` |
| Captions and text alternatives | All story/memory/UI text on screen; meaningful audio cues captioned or shown; no meaning carried by sound only | Every beat in `narrative.md` §4 is on-screen text + speaker labels; every `SFX`/`MUS` row lists a visual substitute; character timbres always paired with text/animation. | `TC-A11Y-004`, `TC-AUD-005` |
| Accessible tutorial | Tutorial follows tutorial rules; verified in standard, sound-off and reduced-motion modes; skippable and replayable | TUT-001..012 prompts visible with text + hand/arrow; 150 % text, sound-off, reduced-motion variants pass; tutorial skip/replay flags work. | `TC-TUT-001..005`, `TC-A11Y-006` |
| Pause and exit | Pause/leave safely without losing major progress; back on every screen | Pause overlay via button/Esc/Android back/focus loss; Back closes popup first; quitting mid-board asks confirmation only for uncompleted work; completed sites/pages never lost. | `TC-UI-002`, `TC-UI-007`, `TC-GP-008` |
| Reachability of meaning | No timed reading, no flashing required, no memory-only password; hints and story replay available | Untimed sites; all story beats replayable in Album; hints free unlimited; no fail state; cannot miss content permanently. | `TC-GP-013/014`, `TC-A11Y-004` |

Accessibility is part of the Ethics Audit (`EQ-19`, ETH rows in `ethics-audit.md`) and the P0 release gate.

## 2. Localization

| Item | Decision / rule |
|---|---|
| Launch languages | **English (`en`)** only at launch (ASM-013, DEC-015). Chosen because the brief, team and launch scope are English and a small team should ship one well-tested language. All strings externalised so more languages can be added without rework. |
| String keys | Every player-facing string has a unique key: `ui.<screen>.<element>`, `hint.<tier>.<n>`, `hint.err.<name>`, `story.stb_<NNN>.line_01/02`, `story.stb_<NNN>.speaker_01/02`, `album.sp_<CC>_<NN>.title`, `tutorial.tut_<NNN>`, `credits.<name>`. No text baked into UI/gameplay images (logo `AST-UI-002` and store art are the only stylised wordmarks with text alternatives). |
| Fonts | Display: **Fraunces** (SIL OFL 1.1, `LIC-001`); body: **Nunito Sans** (SIL OFL 1.1, `LIC-002`); fallbacks Georgia / Segoe UI. Both cover Latin + punctuation for English; `TC-A11Y-007` checks missing glyphs. Font licences recorded in `release-legal.md` §5.5. |
| Text expansion | Body/button containers allow **30–40 %** expansion for future translations; pseudo-localization test with +40 % strings shows no clipping, overlap or lost actions; 150 % text option additionally scrolls/expands panels. |
| Right-to-left | `N/A — Arabic/Hebrew are not launch languages.` If added later, mirror layouts, icons with direction, numbers and punctuation; string keys are RTL-ready. |
| Formatting | Number formatting uses locale separators via `GAME-LOCALIZATION-01` (e.g., counts, time in analytics only not player-facing); plural rules via keyed plural forms; dates/currency `N/A — none shown in game`; no hard-coded English concatenation. |
| Story/localization text | `narrative.md` §4 exact English copy is the source; each line ≤ 110 characters at 1080p base; speaker labels separate keys; caption panel wraps up to 3 lines at 150 % without hiding Skip/Continue. |
| Workflow | Extract keys from code/content → run pseudo-localization test (+40 %) → translate (future languages) → in-context QA at 100 %/150 % → store metadata localization (`release-legal.md` §3). For launch, English-only key audit + pseudo-localization pass is still required. |
| Content check | Every language review must confirm age-appropriate, non-shaming, non-scary copy for the 8+ audience; no idioms that break the story; the Curator and exclusion themes handled gently. |

## 3. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a test case (§1; `TC-A11Y-001..009`, `TC-UI-004..007`, `TC-TUT-005`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-004`, `TC-A11Y-006`).
- [x] Colour-blind variants, high-contrast option and photosensitivity review are specified (§1; `TC-A11Y-002/003/005/009`).
- [x] Keyboard-only desktop flow and screen-reader labels are specified (§1; `TC-A11Y-008`).
- [x] Launch languages, fonts, RTL plan, expansion rule and string-key workflow are specified (§2).
- [x] No text is baked into images (logo/store exceptions documented; §2).
- [x] Settings contain independent sound, music, haptics and reduced-motion toggles (`SCR-SYS-02`).
- [x] Touch targets and focus order are measured/specified; one-hand play is designed (§1).
- [ ] Manual contrast, colour-blind, screen-reader, keyboard, 150 %, sound-off, reduced-motion, flash and device tests — **HOLD until a build exists**.

**Compliance note:** this file owns the measurable accessibility and localization rules. UI colours/typography live in `screens-and-ui.md`; motion/audio fallbacks in `animation-audio.md`; story text in `narrative.md`; testing evidence in `test-notes.md`. All criteria are `Specified`; no build verification is claimed.
