# Perfect Block Fit — The Shape of Home

A 2.5D story-driven puzzle adventure set in **Forma**, a world built from geometric shapes, where a small shape-shifting creature named **Patch** collects missing pieces, rotates and resizes them, changes his own form, and restores living places — discovering that every missing piece carries a story and that belonging is not the same as being identical.

> The world doesn't need every piece to be identical. It needs every piece to find where it belongs.

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package, not a Unity project or playable build.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document, register snapshots, traceability summary and self-check.
- **Progress & next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — **199 generated-output prompts** (110 visual assets, 6 animation sheets, 69 SFX variants, 14 music tracks/layers) plus 74 source-only items; coverage PASS, zero missing prompts.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, rules, objects, tutorial, hints, design shift | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| 24 restoration sites, difficulty curve, 8 full samples, data format | [`levels.md`](.docs/gameplan/levels.md) |
| Cast, 33 story beats, chapter mystery boxes, memory delivery | [`narrative.md`](.docs/gameplan/narrative.md) |
| Unlock schedule, forms, Belonging Album, whole-game progression | [`economy.md`](.docs/gameplan/economy.md) |
| 6-step reward colour ladder and 20 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 19 screens, UI tokens, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, 2.5D look, asset register and budgets | [`art-assets.md`](.docs/gameplan/art-assets.md) |
| Animation, audio, music, haptics and sound-off design | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, systems, save, performance, CI | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Accessibility and English localization workflow | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Consent-gated analytics, privacy and healthy-engagement KPIs | [`analytics-privacy.md`](.docs/gameplan/analytics-privacy.md) |
| Ethics audit (`EQ-01`..`EQ-21`, 34 rows) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| 86 test cases, playtest protocol, gate outcomes | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store, legal, privacy, licences, production plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Reuse audit | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers and traceability | [`registers/`](.docs/gameplan/registers/) |
| Machine-readable site data | [`data/levels.json`](.docs/gameplan/data/levels.json) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; 3D-rendered stylised sprites on layered 2D stage planes.
- **Core verbs:** collect, rotate, resize, combine/split, place, shape-shift, restore.
- **Scope:** 4 chapters × 6 restoration sites = 24 sites; 33 story beats; 24 story pieces/Belonging Album pages; 5 Patch forms; 86 test cases.
- **Assets:** 110 visual assets, 6 animation sheets, 46 SFX bases (69 outputs), 14 music tracks/layers, 7 haptics; 199 prompt outputs + 74 source-only items.
- **Core rule:** a piece fits a socket only when family, size, orientation (where required) and belonging mark match; two Triangles can become a Square and back; placing a Story Piece in a Shift Socket changes the board plan.
- **Platform / model (assumption):** mobile landscape first (Android 8+, iOS 15+) plus desktop (Windows/macOS), touch + mouse/keyboard, English at launch, premium one-time purchase; no ads, IAP, subscriptions, live ops or notifications.
- **Accessibility:** no-fail, untimed, free unlimited hints, 150% text, colour-blind palettes with shape/pattern badges, reduced-motion mode, full sound-off play.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3 and 5).
- **Prototype result:** `HOLD — awaiting prototype test results` (no prototype build or playtest has been run).
- **Release readiness:** `HOLD — verification pending` (no build, automated test run, performance run, legal/trademark or age-rating sign-off yet).
- **Next steps:** confirm assumptions in `registers/assumptions.md`, resolve open questions by milestone, bootstrap Unity, run the 3-site greybox prototype and 5-player Gate 4 playtest, then proceed to the vertical slice.
- **Package validation:** `tools/verify_levels.py` PASS 24/24 sites (9 shift/finale); `tools/validate_package.py` PASS 3,089 checks.

## Validate the package

Requires Python 3.10+ (standard library only).

```powershell
python tools/build_assets.py
python tools/build_animation_audio.py
python tools/build_traceability.py
python tools/verify_levels.py
python tools/validate_package.py
```

`verify_levels.py` validates `data/levels.json` and replays every canonical site solution. `validate_package.py` checks required deliverables, register counts, ID families, 24 sites, 86 test cases, 199 asset prompt rows, 74 source-only items, traceability references and the no-placeholder rules.
