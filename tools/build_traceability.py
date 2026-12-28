#!/usr/bin/env python3
"""Generate registers/traceability.csv (Standard preset: core requirements + entity families)."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "registers" / "traceability.csv"
FIELDS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
          "asset_or_data_id", "test_id", "status", "evidence"]
ROWS: list[dict] = []


def add(etype, eid, reqs, design, systems, comps, assets, tests, status="Specified", evidence=""):
    ROWS.append({"entity_type": etype, "entity_id": eid, "requirement_id": reqs, "design_id": design,
                 "system_id": systems, "component_id": comps, "asset_or_data_id": assets,
                 "test_id": tests, "status": status, "evidence": evidence or "design package"})


# ---- requirement rows
REQS = [
    ("REQ-001", "mechanics.md §3.1–3.2, §5", "GAME-BOARD-01", "GAME-BOARD-01", "data/levels.json;fitboard-schema/1", "TC-GP-001;TC-GP-017"),
    ("REQ-002", "mechanics.md §2, §3.1", "GAME-INPUT-01;GAME-SESSION-01", "GAME-INPUT-01;GAME-SESSION-01", "AST-OBJ-001..007;AST-OBJ-041", "TC-GP-012;TC-GP-016;TC-UI-001"),
    ("REQ-003", "mechanics.md §3.2", "GAME-BOARD-01", "GAME-INPUT-01;GAME-BOARD-01", "AST-OBJ-010..016", "TC-GP-001;TC-GP-009;TC-GP-016"),
    ("REQ-004", "mechanics.md §3.3", "GAME-TRANSFORM-01", "GAME-TRANSFORM-01", "AST-OBJ-003;AST-OBJ-004;AST-OBJ-007", "TC-GP-002;TC-GP-017"),
    ("REQ-005", "mechanics.md §3.4", "GAME-TRANSFORM-01", "GAME-TRANSFORM-01", "AST-OBJ-001..006", "TC-GP-003"),
    ("REQ-006", "mechanics.md §3.5", "GAME-TRANSFORM-01", "GAME-TRANSFORM-01", "AST-OBJ-001..007", "TC-GP-004;TC-GP-005;TC-GP-017"),
    ("REQ-007", "mechanics.md §3.8", "GAME-BOARD-01;GAME-SESSION-01", "GAME-BOARD-01", "data/levels.json", "TC-GP-006;TC-GP-017;TC-DAT-002"),
    ("REQ-008", "mechanics.md §3.7", "GAME-SHIFT-01", "GAME-SHIFT-01", "AST-OBJ-015;data/levels.json", "TC-GP-007;TC-GP-008;TC-GP-017;TC-DAT-002"),
    ("REQ-009", "mechanics.md §3.8, §7–8", "GAME-SESSION-01", "GAME-SESSION-01", "SCR-PLAY-02;SCR-PLAY-05", "TC-GP-008;TC-GP-009;TC-PRF-002"),
    ("REQ-010", "mechanics.md §3.6", "GAME-GATE-01", "GAME-GATE-01", "AST-OBJ-030..033;AST-CHAR-002..005", "TC-GP-010;TC-GP-011;TC-TUT-001"),
    ("REQ-011", "mechanics.md §2; screens-and-ui.md §2", "GAME-INPUT-01;GAME-UI-01", "GAME-INPUT-01;GAME-UI-01", "SCR-PLAY-01;SCR-PLAY-02", "TC-GP-012;TC-GP-016;TC-UI-006;TC-PLT-004"),
    ("REQ-012", "levels.md §1; economy.md §3", "GAME-PROGRESSION-01", "GAME-PROGRESSION-01", "data/levels.json;LVL-01-01..LVL-04-06", "TC-PRG-001;TC-GP-011;TC-DAT-001"),
    ("REQ-013", "narrative.md §4; mechanics.md §3.8", "GAME-PROGRESSION-01", "GAME-PROGRESSION-01", "STB-001..STB-033;SP-01-01..SP-04-06", "TC-GP-013;TC-PRG-003;TC-DAT-003"),
    ("REQ-014", "narrative.md §3–4", "GAME-PROGRESSION-01", "GAME-PROGRESSION-01", "STB-001..STB-033;SCR-PLAY-06", "TC-GP-013;TC-PRG-004;TC-DAT-003;TC-ETH-003"),
    ("REQ-015", "mechanics.md §7", "GAME-SOLUTION-01;GAME-TUTORIAL-01", "GAME-SOLUTION-01;GAME-TUTORIAL-01", "SCR-PLAY-05;OBJ-017", "TC-GP-014;TC-GP-015;TC-DAT-002"),
    ("REQ-016", "mechanics.md §6", "GAME-TUTORIAL-01", "GAME-TUTORIAL-01", "TUT-001..TUT-012;SCR-SYS-04", "TC-TUT-001;TC-TUT-002;TC-TUT-003;TC-TUT-004;TC-TUT-005"),
    ("REQ-017", "accessibility-localization.md §1; screens-and-ui.md §5", "GAME-UI-01;GAME-VFX-01", "GAME-UI-01;GAME-VFX-01", "AST-UI-060..065;AST-UI-040..044", "TC-A11Y-001;TC-A11Y-002;TC-A11Y-003"),
    ("REQ-018", "accessibility-localization.md §1; animation-audio.md §2.4–2.5", "GAME-VFX-01;GAME-CAM-01", "GAME-VFX-01;GAME-CAM-01", "ANM-VFX-001..006;ANM-AMB-001..034", "TC-A11Y-005;TC-A11Y-006;TC-ANI-004;TC-ANI-005"),
    ("REQ-019", "accessibility-localization.md §1; animation-audio.md §5.2", "GAME-AUDIO-01;GAME-LOCALIZATION-01", "GAME-AUDIO-01", "SFX-UI-001..015;SFX-GP-001..012;MUS-001..014", "TC-A11Y-004;TC-AUD-005;TC-TUT-005"),
    ("REQ-020", "accessibility-localization.md §1; screens-and-ui.md §7–8", "GAME-UI-01;GAME-INPUT-01", "GAME-UI-01;GAME-INPUT-01", "SCR-SYS-02;SCR-*;AST-UI-010..019", "TC-A11Y-007;TC-A11Y-008;TC-A11Y-009;TC-UI-005;TC-UI-006"),
    ("REQ-021", "technical-plan.md §3", "GAME-SAVE-01", "GAME-SAVE-01", "save.json;save.bak;SCR-SYS-06", "TC-SAV-001;TC-SAV-002;TC-SAV-003;TC-SAV-004;TC-SAV-005;TC-SAV-006;TC-UI-008"),
    ("REQ-022", "analytics-privacy.md §1–2", "GAME-ANALYTICS-01;GAME-CONSENT-01", "GAME-ANALYTICS-01;GAME-CONSENT-01", "ANL-001..ANL-025;SCR-SYS-03", "TC-ANL-001;TC-ANL-002;TC-ANL-003;TC-ANL-004;TC-ANL-005"),
    ("REQ-023", "technical-plan.md §5", "GAME-BOARD-01;GAME-VFX-01;GAME-AUDIO-01", "GAME-VFX-01;GAME-AUDIO-01", "LVL-04-06;AST-ENV-131..134", "TC-PRF-001;TC-PRF-002;TC-PRF-003;TC-PRF-004;TC-PRF-005"),
    ("REQ-024", "profile.md ASM-003; module-activation.md; economy.md", "GAME-PROGRESSION-01", "GAME-PROGRESSION-01", "all screens; no ad/IAP assets", "TC-ETH-001;TC-ETH-002;TC-ETH-004;TC-PRG-005"),
    ("REQ-025", "levels.md §3; mechanics.md §7", "GAME-CONTENT-01;GAME-SOLUTION-01", "GAME-CONTENT-01;GAME-SOLUTION-01", "data/levels.json;tools/verify_levels.py", "TC-DAT-001;TC-DAT-002;TC-DAT-003;TC-DAT-004;TC-GP-017"),
    ("REQ-026", "art-assets.md §1–5", "GAME-UI-01;GAME-VFX-01", "ASSETS-01", "AST-UI-001..071;AST-ENV-101..134;AST-CHAR-001..010;AST-OBJ-001..042;AST-VFX-001..012;AST-STORE-001..002", "TC-ART-001;TC-ART-002;TC-ANI-001;TC-UI-004"),
    ("REQ-027", "animation-audio.md §2–5", "GAME-AUDIO-01;GAME-VFX-01", "GAME-AUDIO-01;GAME-VFX-01", "ANM-UI-001..ANM-END-003;SFX-UI-001..SFX-AMB-004;MUS-001..014;HAP-001..007", "TC-ANI-001;TC-ANI-002;TC-ANI-003;TC-ANI-004;TC-ANI-005;TC-AUD-001;TC-AUD-002;TC-AUD-003;TC-AUD-004;TC-AUD-005"),
    ("REQ-028", "release-legal.md §1–5", "GAME-SAVE-01;GAME-CONSENT-01", "GAME-SAVE-01;GAME-CONSENT-01", "POL-001..POL-012;LIC-001..LIC-012;AST-STORE-001..002", "TC-REL-001;TC-REL-002;TC-ETH-004"),
    ("REQ-029", "levels.md §5.8; narrative.md STB-032/033", "GAME-BOARD-01;GAME-PROGRESSION-01", "GAME-BOARD-01;GAME-PROGRESSION-01", "LVL-04-06;STB-032;STB-033;AST-OBJ-016", "TC-GP-006;TC-GP-017;TC-DAT-002;TC-GP-013;TC-PRG-004"),
    ("REQ-030", "accessibility-localization.md §2", "GAME-LOCALIZATION-01", "GAME-LOCALIZATION-01", "strings/ui.*;strings/story.*", "TC-A11Y-007;TC-UI-005;TC-DAT-003;TC-ART-002"),
]
for rid, design, sys, comp, asset, tests in REQS:
    add("requirement", rid, rid, design, sys, comp, asset, tests, "Specified", "registers/requirements.md")

# ---- screens (19)
SCREENS = [
    ("SCR-BOOT-01", "REQ-011;REQ-021", "ASCII-OPS", "AST-UI-001;AST-UI-002;AST-UI-021", "TC-UI-001"),
    ("SCR-MENU-01", "REQ-011;REQ-014;REQ-020", "ASCII-UI", "AST-UI-002;AST-UI-010..015;AST-UI-033;AST-UI-034;AST-UI-038", "TC-UI-001;TC-UI-002;TC-UI-006"),
    ("SCR-MAP-01", "REQ-012;REQ-013", "ASCII-UI", "AST-UI-040..044;AST-ENV-101..134", "TC-UI-002;TC-PRG-001"),
    ("SCR-MAP-02", "REQ-012;REQ-015", "ASCII-UI", "AST-UI-021;AST-UI-060..065", "TC-UI-002;TC-UI-003"),
    ("SCR-PLAY-01", "REQ-002;REQ-010;REQ-011", "ASCII-UI", "AST-CHAR-001..010;AST-OBJ-030..033;AST-OBJ-040;AST-OBJ-041", "TC-GP-010;TC-GP-012;TC-TUT-001"),
    ("SCR-PLAY-02", "REQ-001;REQ-003..009;REQ-015", "ASCII-UI", "AST-OBJ-001..023;AST-OBJ-042;AST-UI-030..037", "TC-GP-001;TC-GP-006;TC-GP-007;TC-GP-008;TC-GP-014"),
    ("SCR-PLAY-03", "REQ-013;REQ-014", "ASCII-UI", "AST-UI-021;AST-UI-050..054;AST-UI-060..065;AST-VFX-010", "TC-GP-013"),
    ("SCR-PLAY-04", "REQ-007;REQ-013", "ASCII-UI", "AST-UI-021;AST-UI-043;AST-UI-044;AST-UI-050..054", "TC-GP-013;TC-PRG-003"),
    ("SCR-PLAY-05", "REQ-015", "ASCII-UI", "AST-UI-021;AST-UI-030;AST-UI-070;AST-UI-071", "TC-GP-014;TC-GP-015"),
    ("SCR-PLAY-06", "REQ-014;REQ-029", "ASCII-UI", "AST-UI-021;AST-VFX-012;AST-STORE-002", "TC-PRG-004"),
    ("SCR-MENU-02", "REQ-013", "ASCII-UI", "AST-UI-023;AST-UI-050..054;AST-UI-060..065", "TC-PRG-003;TC-UI-002"),
    ("SCR-MENU-03", "REQ-013", "ASCII-UI", "AST-UI-050..054;AST-UI-060..065", "TC-GP-013;TC-PRG-003"),
    ("SCR-SYS-01", "REQ-009;REQ-020", "ASCII-UI", "AST-UI-021;AST-UI-010..016", "TC-UI-002;TC-UI-007"),
    ("SCR-SYS-02", "REQ-018;REQ-020;REQ-022", "ASCII-UI", "AST-UI-021;AST-UI-018;AST-UI-019", "TC-A11Y-006;TC-A11Y-007;TC-UI-006"),
    ("SCR-SYS-03", "REQ-022", "ASCII-UI", "AST-UI-021;AST-UI-018;AST-UI-019", "TC-ANL-001;TC-ANL-002"),
    ("SCR-SYS-04", "REQ-016;REQ-020", "ASCII-UI", "AST-UI-021;AST-UI-070;AST-UI-071;AST-UI-060..065", "TC-TUT-002;TC-TUT-005"),
    ("SCR-SYS-05", "REQ-027;REQ-028", "ASCII-UI", "AST-UI-002;AST-UI-021", "TC-REL-002"),
    ("SCR-SYS-06", "REQ-021", "ASCII-UI", "AST-UI-021;AST-UI-010..016", "TC-UI-008;TC-SAV-003"),
    ("SCR-SYS-07", "REQ-009;REQ-021", "ASCII-UI", "AST-UI-021;AST-UI-010..016", "TC-UI-002;TC-UI-003"),
]
for sid, reqs, _, assets, tests in SCREENS:
    add("screen", sid, reqs, "screens-and-ui.md §2", "GAME-UI-01", "GAME-UI-01", assets, tests, "Specified", "screens-and-ui.md")

# ---- levels (24)
import json
levels = json.loads((ROOT / ".docs" / "gameplan" / "data" / "levels.json").read_text(encoding="utf-8"))["sites"]
for s in levels:
    sid = s["id"]
    design = "levels.md §5" if sid in {"LVL-01-01", "LVL-01-03", "LVL-01-06", "LVL-02-01", "LVL-02-05", "LVL-03-03", "LVL-03-06", "LVL-04-06"} else "levels.md §4"
    add("level", sid, "REQ-007;REQ-008;REQ-012;REQ-013;REQ-025;REQ-029", design,
        "GAME-BOARD-01;GAME-SHIFT-01", "GAME-CONTENT-01", f"data/levels.json#{sid};{s['story_piece_id']};{s['story_beat_id']}",
        "TC-DAT-001;TC-DAT-002;TC-GP-017", "Tested (data)", f"tools/verify_levels.py PASS; {s['tier']}/{s['type']}")

# ---- chapters, cast, story groups
for ch, title in [("CH-01", "The Empty Space"), ("CH-02", "Pieces of Everyone"), ("CH-03", "The Imperfect World"), ("CH-04", "The Final Piece")]:
    add("chapter", ch, "REQ-012;REQ-014", "levels.md §1; narrative.md §3", "GAME-PROGRESSION-01", "GAME-PROGRESSION-01",
        f"{ch} sites; chapter beats", "TC-PRG-001;TC-PRG-004", "Tested (data)", "levels.json chapter count")
CAST = [("CH-01", "Patch"), ("CH-02", "Quill"), ("CH-03", "Mara"), ("CH-04", "Tovan"), ("CH-05", "Nix"), ("CH-06", "The Curator")]
CAST_ASSETS = {"CH-01": "AST-CHAR-001..005", "CH-02": "AST-CHAR-006", "CH-03": "AST-CHAR-007", "CH-04": "AST-CHAR-008", "CH-05": "AST-CHAR-009", "CH-06": "AST-CHAR-010"}
CAST_SOUNDS = {"CH-01": "SFX-CHAR-001..004", "CH-02": "SFX-CHAR-005", "CH-03": "SFX-CHAR-006", "CH-04": "SFX-CHAR-007", "CH-05": "SFX-CHAR-008", "CH-06": "SFX-CHAR-009"}
for cid, name in CAST:
    add("character", cid, "REQ-013;REQ-014;REQ-027", "narrative.md §2", "GAME-PROGRESSION-01", "GAME-VFX-01",
        f"{CAST_ASSETS[cid]};{CAST_SOUNDS[cid]}", "TC-GP-013;TC-ANI-001", "Specified", f"{name} in narrative/art/audio")
STORY_GROUPS = [("STB-001..STB-009", "CH-01 + prologue"), ("STB-010..STB-017", "CH-02"), ("STB-018..STB-025", "CH-03"), ("STB-026..STB-033", "CH-04 + epilogue")]
for eid, note in STORY_GROUPS:
    add("story_family", eid, "REQ-013;REQ-014", "narrative.md §3–6", "GAME-PROGRESSION-01", "GAME-UI-01",
        f"{eid};SP memory mapping", "TC-GP-013;TC-DAT-003", "Specified", note)

# ---- reward/analytics families
add("reward_family", "DM-001..DM-020", "REQ-027", "reward-map.md §1–3", "GAME-VFX-01;GAME-AUDIO-01", "GAME-VFX-01", "ANM-VFX-001..006;SFX-GP-001..012", "TC-ANI-004;TC-AUD-002", "Specified", "20 reward rows")
add("analytics_family", "ANL-001..ANL-025", "REQ-022", "analytics-privacy.md §2", "GAME-ANALYTICS-01", "GAME-ANALYTICS-01", "SCR-SYS-03", "TC-ANL-001;TC-ANL-002;TC-ANL-003;TC-ANL-004;TC-ANL-005", "Specified", "25 consent-gated events")

# ---- animation families
ANM_GROUPS = [("ANM-UI-001..008", "screens/buttons"), ("ANM-MAP-001..006", "map"), ("ANM-CHAR-001..011", "characters"),
              ("ANM-OBJ-001..012", "objects/board"), ("ANM-VFX-001..008", "combo/VFX"), ("ANM-CAM-001..004", "camera"),
              ("ANM-AMB-001..034", "ambient 16 layers"), ("ANM-TUT-001..003", "tutorial"), ("ANM-END-001..003", "completion/finale")]
for eid, note in ANM_GROUPS:
    add("animation_family", eid, "REQ-018;REQ-027", "animation-audio.md §2", "GAME-VFX-01", "GAME-VFX-01", eid, "TC-ANI-001;TC-ANI-005", "Specified", note)

# ---- audio families
for eid, note in [("SFX-UI-001..015", "UI sfx"), ("SFX-GP-001..012", "gameplay sfx"), ("SFX-OBJ-001..006", "object sfx"),
                  ("SFX-CHAR-001..009", "character sfx"), ("SFX-AMB-001..004", "ambience loops"), ("MUS-001..014", "music tracks/layers"),
                  ("HAP-001..007", "haptics")]:
    add("audio_family", eid, "REQ-019;REQ-027", "animation-audio.md §3–5", "GAME-AUDIO-01", "GAME-AUDIO-01", eid, "TC-AUD-001;TC-AUD-002;TC-AUD-005", "Specified", note)

# ---- asset families
for eid, note in [("AST-UI-001..071", "44 UI files"), ("AST-ENV-101..134", "16 env layers"), ("AST-CHAR-001..010", "10 characters"),
                  ("AST-OBJ-001..042", "26 objects"), ("AST-VFX-001..012", "12 VFX"), ("AST-STORE-001..002", "2 store art"),
                  ("ANM-CHAR-001-sheet..ANM-CHAR-007-sheet", "6 generated sheets"), ("AST-FONT-001..002", "2 source-only fonts")]:
    add("asset_family", eid, "REQ-026;REQ-027", "art-assets.md §4; asset-engine.md §1", "ASSETS-01", "ASSETS-01", eid, "TC-ART-001;TC-ART-002", "Specified", note)

# ---- accessibility families
for eid, note in [("A11Y-COLOUR", "contrast/colour-blind/non-colour"), ("A11Y-MOTION", "reduced motion/photosensitivity"),
                  ("A11Y-INPUT", "text 150%/keyboard/screen-reader/touch/high-contrast")]:
    add("accessibility_family", eid, "REQ-017;REQ-018;REQ-020", "accessibility-localization.md §1", "GAME-UI-01", "GAME-UI-01", "SCR-SYS-02;AST-UI-060..065", "TC-A11Y-001;TC-A11Y-005;TC-A11Y-007;TC-A11Y-008", "Specified", note)

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(ROWS)
print(f"Wrote {OUT.relative_to(ROOT)}: {len(ROWS)} rows")
