# ID Registry

Every entity ID used in the package and its owning file. IDs are stable keys; no undecided placeholder IDs exist. Status meanings: `Specified` (documented, not built/tested), `Tested` (data-level validator passed; build tests still `HOLD`), `Planned` (not yet authored).

| ID family | Range / count | Owner file | Status | Notes |
|---|---|---|---|---|
| Requirements | `REQ-001`..`REQ-030` (30) | `registers/requirements.md` | Specified | Atomic, testable, linked to test IDs |
| Assumptions | `ASM-001`..`ASM-022` (22) | `registers/assumptions.md` | Specified | All active, unconfirmed; validate via OQs |
| Decisions | `DEC-001`..`DEC-022` (22) | `registers/decision-log.md` | Recorded | Includes count reconciliation DEC-021/022 |
| Open questions | `OQ-001`..`OQ-017` (17) | `registers/open-questions.md` | Open | `OQ-016` blocks Gate 4; `OQ-013/014/017` block release |
| Risks | `RSK-001`..`RSK-014` (14) | `registers/risk-register.md` | Open | Mitigations active |
| Platform policies | `POL-001`..`POL-012` (12) | `registers/policy-register.md` | Registered | Live verification pending OQ-014 |
| Ethics audit rows | `ETH-001`..`ETH-034` (34) | `ethics-audit.md` | PASS (design) | 0 open FIX; build re-audit HOLD |
| Test cases | `TC-UI-001..008` (8), `TC-GP-001..017` (17), `TC-TUT-001..005` (5), `TC-DAT-001..004` (4), `TC-PRG-001..005` (5), `TC-SAV-001..006` (6), `TC-ANI-001..005` (5), `TC-AUD-001..005` (5), `TC-A11Y-001..009` (9), `TC-ANL-001..005` (5), `TC-PRF-001..005` (5), `TC-PLT-001..004` (4), `TC-ART-001..002` (2), `TC-REL-001..002` (2), `TC-ETH-001..004` (4) — **86** | `test-notes.md` | Specified (executed 0) | Data validators cover TC-DAT-001..003 indirectly at package level |
| Reward rows | `DM-001`..`DM-020` (20) | `reward-map.md` | Specified | Colour-combo steps 1–6 |
| Analytics events | `ANL-001`..`ANL-025` (25) | `analytics-privacy.md` | Specified | Consent-gated, no PII |
| Characters | `CH-01`..`CH-06` (6) | `narrative.md` | Specified | Patch, Quill, Mara, Tovan, Nix, Curator |
| Story beats | `STB-001`..`STB-033` (33) | `narrative.md` | Specified | 24 memory beats + openings/closings/prologue/epilogue |
| Story pieces | `SP-01-01`..`SP-01-06`, `SP-02-01`..`SP-02-06`, `SP-03-01`..`SP-03-06`, `SP-04-01`..`SP-04-06` (24) | `data/levels.json`, `narrative.md` | Tested (data) | One per site; memory + Album mapping |
| Sites | `LVL-01-01`..`LVL-01-06`, `LVL-02-01`..`LVL-02-06`, `LVL-03-01`..`LVL-03-06`, `LVL-04-01`..`LVL-04-06` (24) | `levels.md`, `data/levels.json` | Tested (data) | `tools/verify_levels.py` 24/24 PASS; 9 shift/finale |
| Chapters | `CH-01`..`CH-04` (4) | `levels.md`, `narrative.md` | Tested (data) | The Empty Space, Pieces of Everyone, The Imperfect World, The Final Piece |
| Forms | `FORM-01`..`FORM-05` (5) | `mechanics.md`, `economy.md` | Specified | Blob, Square, Circle, Triangle, Misfit |
| Mechanics | `MECH-001`..`MECH-014` (14) | `mechanics.md` | Specified | Each has Psych Rationale and mastery arc |
| Objects | `OBJ-001`..`OBJ-022` (22) | `mechanics.md` | Specified | Pieces, sockets, gates, boards, UI/world objects |
| Controls | `CTRL-01`..`CTRL-18` (18) | `mechanics.md` §2 | Specified | Touch + mouse/keyboard mapping |
| Tutorials | `TUT-001`..`TUT-012` (12) | `mechanics.md` §6 | Specified | First 10 sites + Irregular/Misfit prompts |
| Unlock rows | `UNL-001`..`UNL-014` (14) | `economy.md` §3 | Specified | Free unlocks only; no currency |
| Screens | `SCR-BOOT-01`, `SCR-MENU-01..03`, `SCR-MAP-01..02`, `SCR-PLAY-01..06`, `SCR-SYS-01..07` (19) | `screens-and-ui.md` | Specified | 19 screens/overlays; N/A list documented |
| State IDs | `SYS-001`..`SYS-015` (15) | `mechanics.md` §3.9 | Specified | Boot → Error/Save Recovery |
| Asset IDs (generated visuals) | `AST-UI-001..002` (2), `AST-UI-010..023` (14), `AST-UI-030..044` (15), `AST-UI-050..054` (5), `AST-UI-060..065` (6), `AST-UI-070..071` (2) = 44 UI; `AST-ENV-101..104/111..114/121..124/131..134` (16); `AST-CHAR-001..010` (10); `AST-OBJ-001..008/010..016/020..023/030..033/040..042` (26); `AST-VFX-001..012` (12); `AST-STORE-001..002` (2) — **110** | `art-assets.md`, `data/asset-register.csv`, `asset-engine.md` | Specified (prompts); assets not generated | 110 register rows; prompts 110 |
| Source-only asset IDs | `AST-FONT-001/002` (2 fonts), `AST-SHOT-001..006` (6 captured screenshots), `AST-VIDEO-001` (1 storyboard) | `asset-engine.md` §11 | Specified | No generated prompt; listed in source-only tables |
| Animation IDs | `ANM-UI-001..008` (8), `ANM-MAP-001..006` (6), `ANM-CHAR-001..011` (11), `ANM-OBJ-001..012` (12), `ANM-VFX-001..008` (8), `ANM-CAM-001..004` (4), `ANM-AMB-001..004/011..014/021..024/031..034` (16), `ANM-TUT-001..003` (3), `ANM-END-001..003` (3) — **71** | `animation-audio.md`, `asset-engine.md` | Specified | 6 generated sheets (`-sheet` outputs), 65 procedural rows |
| SFX IDs | `SFX-UI-001..015` (15), `SFX-GP-001..012` (12), `SFX-OBJ-001..006` (6), `SFX-CHAR-001..009` (9), `SFX-AMB-001..004` (4) — **46 base IDs / 69 variant outputs** | `animation-audio.md`, `asset-engine.md` Batch 8 | Specified | Variants `-v1..-vN`; 69 outputs |
| Music IDs | `MUS-001`..`MUS-014` (14) | `animation-audio.md` §4, `asset-engine.md` Batch 9 | Specified | Base tracks, 4 adaptive layers, stingers, memory, finale, epilogue |
| Haptic IDs | `HAP-001`..`HAP-007` (7) | `animation-audio.md` §5.3 | Specified | Optional, independent toggle, non-haptic fallback |
| Components (reuse register) | `ORG-PIPE-01`, `ORG-SKILLS-01`, `ORG-STANDARDS-01`, `GAME-BOARD-01`, `GAME-TRANSFORM-01`, `GAME-SHIFT-01`, `GAME-SOLUTION-01`, `GAME-SESSION-01`, `GAME-GATE-01`, `GAME-INPUT-01`, `GAME-SAVE-01`, `GAME-PROGRESSION-01`, `GAME-UI-01`, `GAME-CAM-01`, `GAME-AUDIO-01`, `GAME-VFX-01`, `GAME-ANALYTICS-01`, `GAME-CONSENT-01`, `GAME-TUTORIAL-01`, `GAME-LOCALIZATION-01`, `GAME-CONTENT-01`, `GAME-ERROR-01`, `ASSETS-01`, `GAME-TESTS-01` — **24** | `reuse-register.csv` | 3 REUSE/CONFIGURE, 21 NEW | No runtime component exists yet |
| Licence rows | `LIC-001`..`LIC-012` (12) | `release-legal.md` §5.5 | Registered/planned | Fonts, Unity packages, project assets, dev tools |
| Prompt outputs | 110 visual + 6 sheets + 69 SFX + 14 music = **199 generated outputs**; 74 source-only items | `asset-engine.md` §1, §11 | Generated (prompt text), assets not produced | Coverage PASS — zero missing prompts |

**Cross-file duplicate check:** `id-registry.md`, `requirements.md`, `assumptions.md`, `decision-log.md`, `open-questions.md`, `risk-register.md`, `policy-register.md`, `traceability.csv`, `GAME-DESIGN.md` and `PROGRESS.md` use identical IDs for the same entities. Any ID change requires updating every occurrence and re-running `tools/validate_package.py`.
