#!/usr/bin/env python3
"""Validate the complete Perfect Block Fit design package (standard library only)."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_levels  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


def ids(pattern: str, text: str) -> list[str]:
    return re.findall(pattern, text)


def expand_test_refs(text: str) -> set[str]:
    found: set[str] = set()
    # explicit IDs
    found.update(re.findall(r"TC-[A-Z0-9]+-\d{3}", text))
    # ranges like TC-A11Y-001..009 and TC-GP-001..TC-GP-004
    for area, start, end in re.findall(r"TC-([A-Z0-9]+)-(\d{3})\.\.(?:TC-[A-Z0-9]+-)?(\d{3})", text):
        for n in range(int(start), int(end) + 1):
            found.add(f"TC-{area}-{n:03d}")
    return found


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md",
    "narrative.md", "economy.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
    "accessibility-localization.md", "analytics-privacy.md", "release-legal.md", "asset-engine.md",
    "deliverable-manifest.md", "data/levels.json", "data/asset-register.csv",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md",
    "registers/traceability.csv",
]
for rel in REQUIRED_FILES:
    ok((BASE / rel).is_file() and (BASE / rel).stat().st_size > 0, f"missing or empty required file: {rel}")

# N/A deliverables must not exist as empty placeholder files
for rel in ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md"]:
    ok(not (BASE / rel).exists(), f"N/A deliverable should not exist: {rel}")

# ---- register counts
req_md = read("registers/requirements.md")
reqs = re.findall(r"^\| `?(REQ-\d{3})`? \|", req_md, re.M)
ok(len(reqs) == 30 and len(set(reqs)) == 30, f"REQ count expected 30 unique, got {len(reqs)}/{len(set(reqs))}")
ok([f"REQ-{i:03d}" for i in range(1, 31)] == reqs, "REQ IDs are not REQ-001..REQ-030 in order")

asm_md = read("registers/assumptions.md")
asm = re.findall(r"^\| (ASM-\d{3}) \|", asm_md, re.M)
ok(len(asm) == 22 and len(set(asm)) == 22, f"ASM count expected 22, got {len(asm)}")

dec_md = read("registers/decision-log.md")
dec = re.findall(r"^\| (DEC-\d{3}) \|", dec_md, re.M)
ok(len(dec) == 22 and len(set(dec)) == 22, f"DEC count expected 22, got {len(dec)}")

oq_md = read("registers/open-questions.md")
oq = re.findall(r"^\| (OQ-\d{3}) \|", oq_md, re.M)
ok(len(oq) == 17 and len(set(oq)) == 17, f"OQ count expected 17, got {len(oq)}")

rsk_md = read("registers/risk-register.md")
rsk = re.findall(r"^\| (RSK-\d{3}) \|", rsk_md, re.M)
ok(len(rsk) == 14 and len(set(rsk)) == 14, f"RSK count expected 14, got {len(rsk)}")

pol_md = read("registers/policy-register.md")
pol = re.findall(r"^\| (POL-\d{3}) \|", pol_md, re.M)
ok(len(pol) == 12 and len(set(pol)) == 12, f"POL count expected 12, got {len(pol)}")

eth_md = read("ethics-audit.md")
eth = re.findall(r"^\| `(ETH-\d{3})` \|", eth_md, re.M)
ok(len(eth) == 34 and len(set(eth)) == 34, f"ETH count expected 34, got {len(eth)}")
ok(all("PASS" in line for line in eth_md.splitlines() if re.match(r"^\| `ETH-\d{3}` \|", line)), "some ETH row is not PASS")
eqs_seen = set(re.findall(r"EQ-(\d{2})", "\n".join(line for line in eth_md.splitlines() if re.match(r"^\| `ETH-\d{3}` \|", line))))
ok(eqs_seen == {f"{i:02d}" for i in range(1, 22)}, f"ethics audit does not cover EQ-01..EQ-21: missing {sorted(set(f'{i:02d}' for i in range(1,22)) - eqs_seen)}")

# ---- test cases
test_md = read("test-notes.md")
test_rows = re.findall(r"^\| `(TC-[A-Z0-9]+-\d{3})` \|", test_md, re.M)
ok(len(test_rows) == 86, f"TC count expected 86, got {len(test_rows)}")
ok(len(set(test_rows)) == 86, "duplicate TC IDs")
test_set = set(test_rows)
for area, expected in {"UI": 8, "GP": 17, "TUT": 5, "DAT": 4, "PRG": 5, "SAV": 6, "ANI": 5, "AUD": 5, "A11Y": 9, "ANL": 5, "PRF": 5, "PLT": 4, "ART": 2, "REL": 2, "ETH": 4}.items():
    got = len([t for t in test_rows if t.startswith(f"TC-{area}-")])
    ok(got == expected, f"TC-{area} count expected {expected}, got {got}")

# Requirement test references resolve
req_refs = expand_test_refs(req_md)
missing = sorted(req_refs - test_set)
# ignore date-like or other TC tokens? all TC tokens in requirements must resolve
ok(not missing, f"requirements.md references unknown tests: {missing}")

# ---- core content counts
levels = verify_levels.verify()
ok(levels["sites"] == 24 and levels["story_ids"] == 24 and len(levels["shift_sites"]) == 9, "level validator counts mismatch")

narr_md = read("narrative.md")
stb_all = set(re.findall(r"STB-\d{3}", narr_md))
ok(len(stb_all) == 33, f"narrative.md STB unique count expected 33, got {len(stb_all)}")
# delivery table rows: look for STB rows containing a backticked story beat near start
narr_delivery = narr_md.split("## 4. Story delivery table")[1].split("## 5.")[0]
story_rows = [line for line in narr_delivery.splitlines() if re.match(r"^\| `STB-\d{3}` \|", line)]
ok(len(story_rows) == 33, f"narrative delivery table rows expected 33, got {len(story_rows)}")

dm_md = read("reward-map.md")
dm_rows = re.findall(r"^\| `(DM-\d{3})` \|", dm_md, re.M)
ok(len(dm_rows) == 20 and len(set(dm_rows)) == 20, f"DM count expected 20, got {len(dm_rows)}")

anl_md = read("analytics-privacy.md")
anl_rows = re.findall(r"^\| `(ANL-\d{3})` \|", anl_md, re.M)
ok(len(anl_rows) == 25 and len(set(anl_rows)) == 25, f"ANL count expected 25, got {len(anl_rows)}")
ok(len(re.findall(r"^\| `ANL-\d{3}` \| `[a-z0-9_]+` \| 1 \|", anl_md, re.M)) == 25, "ANL rows missing snake_case/version fields")

scr_md = read("screens-and-ui.md")
scr_ids = set(re.findall(r"SCR-[A-Z]+-\d{2}", scr_md))
ok(len(scr_ids) == 19, f"SCR unique count expected 19, got {len(scr_ids)}: {sorted(scr_ids)}")
required_screens = {"SCR-BOOT-01", "SCR-MENU-01", "SCR-MENU-02", "SCR-MENU-03", "SCR-MAP-01", "SCR-MAP-02", "SCR-PLAY-01", "SCR-PLAY-02", "SCR-PLAY-03", "SCR-PLAY-04", "SCR-PLAY-05", "SCR-PLAY-06", "SCR-SYS-01", "SCR-SYS-02", "SCR-SYS-03", "SCR-SYS-04", "SCR-SYS-05", "SCR-SYS-06", "SCR-SYS-07"}
ok(required_screens <= scr_ids and scr_ids == required_screens, f"screen ID set mismatch: extra {sorted(scr_ids-required_screens)}, missing {sorted(required_screens-scr_ids)}")

mech_md = read("mechanics.md")
for pref, count in [("CTRL", 18), ("MECH", 14), ("OBJ", 22), ("TUT", 12)]:
    found = set(re.findall(rf"`?(?:{pref}|TUT)-?\d{{2,3}}`?", mech_md))
    if pref == "TUT":
        tut_ids = set(re.findall(r"TUT-\d{3}", mech_md))
        ok(len(tut_ids) >= 12, f"TUT IDs expected at least 12, got {len(tut_ids)}")
    else:
        ids_found = set(re.findall(rf"{pref}-\d{{2,3}}", mech_md))
        ok(len(ids_found) == count, f"{pref} count expected {count}, got {len(ids_found)}")
    _ = found

# ---- asset register + asset engine coverage
asset_rows = list(csv.DictReader((BASE / "data" / "asset-register.csv").open(encoding="utf-8", newline="")))
ok(len(asset_rows) == 110, f"asset-register.csv rows expected 110, got {len(asset_rows)}")
asset_cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
              "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh",
              "rig", "lod", "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
for row in asset_rows:
    for col in asset_cols:
        ok(bool(row.get(col, "").strip()), f"{row.get('asset_id')}: empty asset register field {col}")
    ok("2.5D" in row["generation_prompt"] and "top-left" in row["generation_prompt"] and "4 px #243047" in row["generation_prompt"],
       f"{row['asset_id']}: prompt missing 2.5D look tokens")
asset_ids = {r["asset_id"] for r in asset_rows}
ok(len(asset_ids) == 110, "duplicate asset IDs in asset-register.csv")
ok(all(r["generation_prompt"].strip() for r in asset_rows), "empty generation prompt in asset register")

engine = read("asset-engine.md")
# First-column IDs of markdown tables
first_col = re.findall(r"^\| `([^`]+)` \|", engine, re.M)
ok(len(first_col) == len(set(first_col)), "duplicate prompt/source-only row IDs in asset-engine.md")
# split generated vs source-only by section 11
sec11_idx = engine.find("## 11. Source-only and non-generated assets")
ok(sec11_idx > 0, "asset-engine.md missing section 11")
gen_part = engine[:sec11_idx]
src_part = engine[sec11_idx:]
gen_ids = re.findall(r"^\| `([^`]+)` \|", gen_part, re.M)
src_ids = re.findall(r"^\| `([^`]+)` \|", src_part, re.M)

gen_ast = [i for i in gen_ids if i.startswith("AST-")]
ok(len(gen_ast) == 110 and set(gen_ast) == asset_ids, f"asset-engine generated AST rows mismatch: {len(gen_ast)} rows, missing {sorted(asset_ids - set(gen_ast))}")
gen_sheets = [i for i in gen_ids if i.endswith("-sheet")]
ok(len(gen_sheets) == 6, f"animation sheet rows expected 6, got {len(gen_sheets)}")
gen_sfx = [i for i in gen_ids if i.startswith("SFX-")]
ok(len(gen_sfx) == 69, f"SFX variant rows expected 69, got {len(gen_sfx)}")
sfx_bases = {re.sub(r"-v\d+$", "", i) for i in gen_sfx}
ok(len(sfx_bases) == 46, f"SFX base IDs expected 46, got {len(sfx_bases)}")
gen_mus = [i for i in gen_ids if i.startswith("MUS-")]
ok(len(gen_mus) == 14, f"MUS rows expected 14, got {len(gen_mus)}")
ok(len([i for i in gen_ids if i.startswith("ANM-") and not i.endswith("-sheet")]) == 0, "unexpected generated ANM row in section 10 (sheets belong in Batch 7)")

# source-only
src_fonts = [i for i in src_ids if i.startswith("AST-FONT-")]
src_shots = [i for i in src_ids if i.startswith("AST-SHOT-")]
src_video = [i for i in src_ids if i.startswith("AST-VIDEO-")]
ok(len(src_fonts) == 2, f"source-only fonts expected 2, got {len(src_fonts)}")
ok(len(src_shots) == 6, f"source-only screenshots expected 6, got {len(src_shots)}")
ok(len(src_video) == 1, f"source-only video storyboard expected 1, got {len(src_video)}")
src_proc_anm = [i for i in src_ids if i.startswith("ANM-")]
ok(len(src_proc_anm) == 65, f"procedural ANM rows expected 65, got {len(src_proc_anm)}")

# animation-audio IDs
anim_md = read("animation-audio.md")
anm_rows = re.findall(r"^\| `(ANM-[A-Z]+-\d{3})` \|", anim_md, re.M)
ok(len(anm_rows) == 71 and len(set(anm_rows)) == 71, f"ANM rows expected 71, got {len(anm_rows)}")
engine_generated_anm = {i[:-len("-sheet")] for i in gen_sheets}
ok(set(anm_rows) == (set(src_proc_anm) | engine_generated_anm), f"ANM IDs in animation-audio.md do not match asset-engine rows: missing {sorted(set(anm_rows) - (set(src_proc_anm) | engine_generated_anm))}")
sfx_base_rows = re.findall(r"^\| `(SFX-[A-Z]+-\d{3})` \|", anim_md, re.M)
ok(len(sfx_base_rows) == 46 and set(sfx_base_rows) == sfx_bases, f"SFX base IDs in animation-audio.md mismatch: {len(sfx_base_rows)} vs {len(sfx_bases)}")
mus_rows = re.findall(r"^\| `(MUS-\d{3})` \|", anim_md, re.M)
ok(len(mus_rows) == 14 and set(mus_rows) == set(gen_mus), f"MUS IDs in animation-audio.md mismatch: {len(mus_rows)} vs {len(gen_mus)}")
hap_rows = re.findall(r"^\| `(HAP-\d{3})` \|", anim_md, re.M)
ok(len(hap_rows) == 7 and len(set(hap_rows)) == 7, f"HAP rows expected 7, got {len(hap_rows)}")

# ---- traceability CSV
trace_rows = list(csv.DictReader((BASE / "registers" / "traceability.csv").open(encoding="utf-8", newline="")))
ok(len(trace_rows) == 116, f"traceability rows expected 116, got {len(trace_rows)}")
trace_req_rows = [r for r in trace_rows if r["entity_type"] == "requirement"]
ok(len(trace_req_rows) == 30 and {r["entity_id"] for r in trace_req_rows} == set(reqs), "traceability requirement rows do not cover all 30 REQs")
ok(len({r["entity_id"] for r in trace_rows if r["entity_type"] == "screen"}) == 19, "traceability screen rows expected 19")
ok(len({r["entity_id"] for r in trace_rows if r["entity_type"] == "level"}) == 24, "traceability level rows expected 24")

# component IDs
reuse_rows = list(csv.DictReader((BASE / "reuse-register.csv").open(encoding="utf-8", newline="")))
component_ids = {r["component_id"] for r in reuse_rows}
ok(len(reuse_rows) == 24, f"reuse register rows expected 24, got {len(reuse_rows)}")
# known IDs
all_known = (set(reqs) | test_set | scr_ids | {s["id"] for s in levels["replays"]} | component_ids |
             set(anm_rows) | set(sfx_base_rows) | set(mus_rows) | set(hap_rows) | set(asset_ids) |
             set(dm_rows) | set(anl_rows) | set(stb_all) | set(eth) | set(rsk) | set(pol))
trace_test_refs: set[str] = set()
for r in trace_rows:
    ok(bool(r["requirement_id"].strip()) and bool(r["design_id"].strip()) and bool(r["system_id"].strip()) and bool(r["test_id"].strip()),
       f"traceability row {r['entity_type']}/{r['entity_id']} has empty required fields")
    for ref in expand_test_refs(r["test_id"]):
        trace_test_refs.add(ref)
    # exact token checks for key ID families
    for tok in re.findall(r"\b(?:REQ|SCR|LVL|TC|GAME|ORG|ANM|SFX|MUS|HAP|DM|ANL|STB|POL|LIC)-[A-Z0-9-]+\b", " ".join([r["requirement_id"], r["system_id"], r["component_id"], r["asset_or_data_id"], r["test_id"]])):
        if ".." in r["asset_or_data_id"] and tok in r["asset_or_data_id"]:
            continue
        if tok.startswith("LIC-") or tok.startswith("POL-"):
            continue
        if tok.startswith("GAME-") and tok not in component_ids:
            ok(False, f"traceability references unknown component {tok} in {r['entity_id']}")
        elif tok.startswith("ORG-") and tok not in component_ids:
            ok(False, f"traceability references unknown org component {tok} in {r['entity_id']}")
unknown_tests = sorted(trace_test_refs - test_set)
ok(not unknown_tests, f"traceability references unknown tests: {unknown_tests}")

# exact asset IDs in traceability (skip ranges)
for r in trace_rows:
    for tok in re.findall(r"AST-[A-Z]+-\d{3}", r["asset_or_data_id"]):
        # skip if part of a range token like AST-OBJ-001..007 (neighbouring chars contain ..)
        if f"{tok}.." in r["asset_or_data_id"] or f"..{tok}" in r["asset_or_data_id"]:
            continue
        if tok.startswith("AST-FONT") or tok.startswith("AST-SHOT") or tok.startswith("AST-VIDEO"):
            continue
        if tok not in asset_ids:
            ok(False, f"traceability references unknown asset {tok} in {r['entity_id']}")

# ---- required phrases
for rel, phrases in {
    "asset-engine.md": ["Coverage result: PASS — zero missing prompts", "199 generated outputs"],
    "ethics-audit.md": ["0 open FIX", "Thank You Test"],
    "test-notes.md": ["HOLD — awaiting prototype test results", "HOLD — verification pending", "none yet"],
    "PROGRESS.md": ["one-go", "PASS — zero missing prompts", "HOLD — awaiting prototype test results"],
    "GAME-DESIGN.md": ["HOLD — awaiting prototype test results", "HOLD — verification pending", "199 generated outputs"],
}.items():
    text = read(rel) if rel != "asset-engine.md" else engine
    for ph in phrases:
        if ph == "200":
            continue
        ok(ph in text, f"{rel}: expected phrase missing: {ph}")

# ---- no forbidden placeholders / artifacts
for rel in REQUIRED_FILES:
    if rel.endswith(".md") or rel.endswith(".csv"):
        text = read(rel)
        for bad in ["TBD", "TODO", "FIXME", "Lorem ipsum"]:
            ok(bad not in text, f"{rel}: forbidden placeholder token '{bad}'")
        ok("? no" not in text and "? no —" not in text, f"{rel}: editing artifact '? no' found")
        ok("GAME-SA V" not in text, f"{rel}: malformed component ID artifact")
        ok("ANL_" not in text, f"{rel}: malformed analytics ID artifact")

# cross-file count consistency for headline numbers
for rel in ["GAME-DESIGN.md", "PROGRESS.md", "deliverable-manifest.md"]:
    t = read(rel)
    ok("199 generated" in t or "199 generated outputs" in t or "199 generated prompt" in t or "199" in t, f"{rel}: 199 output count not mentioned")
    ok("110" in t, f"{rel}: 110 visual count not mentioned")
    ok("86" in t, f"{rel}: 86 test count not mentioned")

if ERRORS:
    print(f"FAIL — {len(ERRORS)} error(s) out of {CHECKS} checks")
    for e in ERRORS:
        print("  -", e)
    sys.exit(1)
print(f"PASS — {CHECKS} checks across {len(REQUIRED_FILES)} package files")
print(f"  REQ 30 · ASM 22 · DEC 22 · OQ 17 · RSK 14 · POL 12 · ETH 34 · TC 86 · DM 20 · ANL 25")
print(f"  Sites 24 (9 shift/finale) · Screens 19 · Story beats 33 · Assets 110 · ANM 71 · SFX 46 base/69 outputs · MUS 14 · HAP 7")
print(f"  Asset engine: 199 generated prompt outputs + 74 source-only; traceability: {len(trace_rows)} rows")
