#!/usr/bin/env python3
"""Validate fitboard-schema/1 site data and replay every canonical solution."""
from __future__ import annotations

import json
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS_PATH = ROOT / ".docs" / "gameplan" / "data" / "levels.json"

FAMILIES = {"SQUARE", "TRIANGLE", "ROUND", "IRREGULAR", "PATCH"}
SOCKET_FAMILIES = {"SQUARE", "TRIANGLE", "ROUND", "IRREGULAR", "OPEN", "PATCH"}
ROTATIONS = {"ANY", 0, 90, 180, 270}
CONFIGS = {"blueprint", "newshape"}
SIZE_FAMILIES = {"SQUARE", "TRIANGLE", "ROUND"}
EXPECTED_CHAPTERS = {
    "CH-01": ("LVL-01-", 6),
    "CH-02": ("LVL-02-", 6),
    "CH-03": ("LVL-03-", 6),
    "CH-04": ("LVL-04-", 6),
}


class SiteError(ValueError):
    pass


def require(cond: bool, message: str) -> None:
    if not cond:
        raise SiteError(message)


def validate_site_shape(site: dict, layout: dict, story_ids: set[str]) -> None:
    sid = site.get("id", "<missing-id>")
    require(site.get("id", "").startswith("LVL-"), f"{sid}: invalid site id")
    require(site.get("chapter") in EXPECTED_CHAPTERS, f"{sid}: unknown chapter")
    require(site.get("tier") in {"Tutorial", "Easy", "Medium", "Hard", "Expert"}, f"{sid}: bad tier")
    require(site.get("type") in {"tutorial", "standard", "shift", "finale"}, f"{sid}: bad type")
    story_id = site.get("story_piece_id", "")
    require(isinstance(story_id, str) and story_id.startswith("SP-"), f"{sid}: missing story piece id")
    require(story_id not in story_ids, f"{sid}: duplicate story piece id {story_id}")
    story_ids.add(story_id)
    require(site.get("story_beat_id", "").startswith("STB-"), f"{sid}: missing story beat id")
    require(site.get("music", "").startswith("MUS-"), f"{sid}: missing music id")
    require(isinstance(site.get("estimated_time_s"), int) and site["estimated_time_s"] > 0, f"{sid}: bad time")
    require(isinstance(site.get("target_success"), (int, float)) and 0 < site["target_success"] <= 1, f"{sid}: bad target")
    require(site.get("start_config") == "blueprint", f"{sid}: start_config must be blueprint")
    require(isinstance(site.get("gate_forms"), list), f"{sid}: gate_forms must be a list")
    for form in site["gate_forms"]:
        require(form in {"SQUARE", "CIRCLE", "TRIANGLE", "MISFIT"}, f"{sid}: bad gate form {form}")

    sockets = site.get("sockets", [])
    pieces = site.get("pieces", [])
    require(sockets, f"{sid}: no sockets")
    require(pieces, f"{sid}: no pieces")

    socket_ids = set()
    by_config = {c: [] for c in CONFIGS}
    for s in sockets:
        sid_s = s.get("id")
        require(isinstance(sid_s, str) and sid_s not in socket_ids, f"{sid}: duplicate/invalid socket id {sid_s}")
        socket_ids.add(sid_s)
        require(s.get("family") in SOCKET_FAMILIES, f"{sid}/{sid_s}: bad socket family")
        require(s.get("size") in (1, 2), f"{sid}/{sid_s}: bad socket size")
        require(s.get("rotation") in ROTATIONS, f"{sid}/{sid_s}: bad socket rotation")
        require(s.get("glyph_rule") in {"ANY", "NONE", story_id}, f"{sid}/{sid_s}: bad glyph rule")
        req = s.get("required_in")
        require(isinstance(req, list) and req and set(req) <= CONFIGS, f"{sid}/{sid_s}: bad required_in")
        require(isinstance(s.get("col"), int) and 0 <= s["col"] < layout["cols"], f"{sid}/{sid_s}: col out of bounds")
        require(isinstance(s.get("row"), int) and 0 <= s["row"] < layout["rows"], f"{sid}/{sid_s}: row out of bounds")
        if s.get("shift_socket"):
            require(s["family"] == "OPEN" and s["glyph_rule"] == story_id, f"{sid}/{sid_s}: bad shift socket rule")
            require("blueprint" in req and "newshape" in req, f"{sid}/{sid_s}: shift socket must be active in both configs")
        if s.get("heart"):
            require(s["family"] == "PATCH", f"{sid}/{sid_s}: heart must be a PATCH socket")
        for c in req:
            by_config[c].append(s)
    for c, active in by_config.items():
        positions = [(s["col"], s["row"]) for s in active]
        require(len(positions) == len(set(positions)), f"{sid}: overlapping socket layout positions in {c}")

    piece_ids = set()
    glyph_present = False
    for p in pieces:
        pid = p.get("id")
        require(isinstance(pid, str) and pid and pid not in piece_ids, f"{sid}: duplicate/invalid piece id {pid}")
        piece_ids.add(pid)
        require(p.get("family") in FAMILIES, f"{sid}/{pid}: bad piece family")
        require(p.get("size") in (1, 2), f"{sid}/{pid}: bad piece size")
        require(p.get("rotation") in (0, 90, 180, 270), f"{sid}/{pid}: bad piece rotation")
        require(p.get("glyph") == "NONE" or p.get("glyph") == story_id, f"{sid}/{pid}: bad piece glyph")
        require(p.get("bond") == "GENERIC" or p.get("bond") == story_id, f"{sid}/{pid}: bad piece bond")
        if p.get("glyph") != "NONE":
            glyph_present = True
            require(p.get("bond") == p.get("glyph"), f"{sid}/{pid}: story piece bond must equal glyph")
        for flag in ("can_resize", "can_split", "can_combine", "story"):
            require(isinstance(p.get(flag), bool), f"{sid}/{pid}: {flag} must be bool")
        if p.get("family") == "IRREGULAR":
            require(p["size"] == 1 and not p["can_resize"], f"{sid}/{pid}: Irregular is fixed Size I")
        if p.get("family") == "SQUARE":
            require(not p["can_combine"], f"{sid}/{pid}: Squares cannot combine")
        if p.get("family") == "PATCH":
            require(p.get("patch") is True, f"{sid}/{pid}: PATCH token needs patch=true")
            require(not p["story"], f"{sid}/{pid}: PATCH token is not a story piece")
        else:
            require(not p.get("patch"), f"{sid}/{pid}: only PATCH family may set patch=true")
        if p.get("story"):
            require(p.get("glyph") == story_id, f"{sid}/{pid}: story piece must carry the site story glyph")
    require(glyph_present, f"{sid}: no piece carries story glyph {story_id}")

    steps = site.get("solution")
    require(isinstance(steps, list) and steps, f"{sid}: missing canonical solution")
    if site.get("type") in {"shift", "finale"}:
        require(any(s.get("shift_socket") for s in sockets), f"{sid}: shift/finale site needs a shift socket")
        require(any("newshape" in s["required_in"] for s in sockets), f"{sid}: swap site needs newshape sockets")
    if sid == "LVL-04-06":
        require(any(s.get("heart") for s in sockets), f"{sid}: finale needs a heart PATCH socket")


def active_sockets(sockets: list[dict], config: str) -> list[dict]:
    return [s for s in sockets if config in s["required_in"]]


def valid_placement(piece: dict, socket: dict, config: str) -> tuple[bool, str]:
    if config not in socket["required_in"]:
        return False, "socket closed in config"
    if socket["size"] != piece["size"]:
        return False, "size mismatch"
    if socket["family"] == "OPEN":
        if piece["family"] == "PATCH":
            return False, "OPEN does not accept PATCH"
    elif socket["family"] != piece["family"]:
        return False, "family mismatch"
    if socket["rotation"] != "ANY" and socket["rotation"] != piece["rotation"]:
        return False, "rotation mismatch"
    rule = socket["glyph_rule"]
    if rule == "ANY":
        pass
    elif rule == "NONE":
        if piece["glyph"] != "NONE":
            return False, "belonging mark mismatch"
    elif piece["glyph"] != rule:
        return False, "belonging mark mismatch"
    if piece.get("patch") and socket["family"] != "PATCH":
        return False, "PATCH token only fits PATCH socket"
    return True, "ok"


def replay_site(site: dict) -> dict:
    sid = site["id"]
    sockets = {s["id"]: s for s in site["sockets"]}
    pieces = {p["id"]: dict(p, location="satchel") for p in site["pieces"]}
    placed: dict[str, str] = {}  # socket id -> piece id
    config = "blueprint"
    shift_seen = False

    def active_ids(cfg: str) -> set[str]:
        return {s["id"] for s in active_sockets(site["sockets"], cfg)}

    def is_complete(cfg: str) -> bool:
        return all(sock_id in placed for sock_id in active_ids(cfg))

    def check_story() -> bool:
        return any(pieces[pid]["glyph"] == site["story_piece_id"] for pid in placed.values())

    steps = site["solution"]
    for idx, step in enumerate(steps):
        op = step.get("op")
        if op == "rotate":
            pid = step["piece"]
            require(pid in pieces, f"{sid} step {idx}: unknown piece {pid}")
            p = pieces[pid]
            require(p["location"] == "satchel", f"{sid} step {idx}: cannot rotate placed piece {pid}")
            turns = step.get("turns")
            require(turns in (0, 1, 2, 3), f"{sid} step {idx}: turns must be 0..3")
            p["rotation"] = (p["rotation"] + 90 * turns) % 360
        elif op == "resize":
            pid = step["piece"]
            require(pid in pieces, f"{sid} step {idx}: unknown piece {pid}")
            p = pieces[pid]
            require(p["location"] == "satchel", f"{sid} step {idx}: cannot resize placed piece {pid}")
            require(p["can_resize"], f"{sid} step {idx}: {pid} cannot resize")
            require(p["family"] in SIZE_FAMILIES, f"{sid} step {idx}: family {p['family']} cannot resize")
            require(step.get("size") in (1, 2) and step["size"] != p["size"], f"{sid} step {idx}: bad resize target")
            p["size"] = step["size"]
        elif op == "combine":
            a_id, b_id, result = step.get("piece"), step.get("with"), step.get("result")
            require(a_id in pieces and b_id in pieces, f"{sid} step {idx}: combine pieces missing")
            require(a_id != b_id, f"{sid} step {idx}: combine needs two pieces")
            a, b = pieces[a_id], pieces[b_id]
            require(a["location"] == "satchel" and b["location"] == "satchel", f"{sid} step {idx}: combine pieces must be in satchel")
            require(result and result not in pieces, f"{sid} step {idx}: combine result id invalid")
            for p in (a, b):
                require(p["family"] == "TRIANGLE" and p["can_combine"], f"{sid} step {idx}: piece {p['id']} cannot combine")
            require(a["size"] == b["size"], f"{sid} step {idx}: combine size mismatch")
            require(a["glyph"] == b["glyph"] and a["bond"] == b["bond"], f"{sid} step {idx}: combine bond/glyph mismatch")
            pieces[result] = {
                "id": result, "family": "SQUARE", "size": a["size"], "rotation": 0,
                "glyph": a["glyph"], "bond": a["bond"],
                "can_resize": a["can_resize"] and b["can_resize"], "can_split": True,
                "can_combine": False, "story": a["glyph"] != "NONE", "location": "satchel",
            }
            del pieces[a_id]
            del pieces[b_id]
        elif op == "split":
            pid, results = step.get("piece"), step.get("results")
            require(pid in pieces, f"{sid} step {idx}: split piece missing")
            p = pieces[pid]
            require(p["location"] == "satchel", f"{sid} step {idx}: split piece must be in satchel")
            require(p["family"] == "SQUARE" and p["can_split"], f"{sid} step {idx}: {pid} cannot split")
            require(isinstance(results, list) and len(results) == 2 and len(set(results)) == 2, f"{sid} step {idx}: split needs two results")
            require(all(r and r not in pieces and r != pid for r in results), f"{sid} step {idx}: split result id invalid")
            for r in results:
                pieces[r] = {
                    "id": r, "family": "TRIANGLE", "size": p["size"], "rotation": 0,
                    "glyph": p["glyph"], "bond": p["bond"], "can_resize": p["can_resize"],
                    "can_split": False, "can_combine": True, "story": p["story"], "location": "satchel",
                }
            del pieces[pid]
        elif op == "place":
            pid, sock_id = step.get("piece"), step.get("socket")
            require(pid in pieces, f"{sid} step {idx}: place piece missing {pid}")
            p = pieces[pid]
            require(p["location"] == "satchel", f"{sid} step {idx}: piece {pid} not in satchel")
            require(sock_id in sockets, f"{sid} step {idx}: unknown socket {sock_id}")
            s = sockets[sock_id]
            require(sock_id not in placed, f"{sid} step {idx}: socket {sock_id} occupied")
            ok, why = valid_placement(p, s, config)
            require(ok, f"{sid} step {idx}: invalid placement {pid}->{sock_id}: {why}")
            placed[sock_id] = pid
            p["location"] = sock_id
            if s.get("shift_socket"):
                require(site["type"] in {"shift", "finale"}, f"{sid} step {idx}: shift socket on non-shift site")
                config = "newshape"
                shift_seen = True
                keep = active_ids("newshape")
                to_return = [k for k in list(placed) if k not in keep]
                for k in to_return:
                    back_pid = placed.pop(k)
                    pieces[back_pid]["location"] = "satchel"
            if is_complete(config) and idx != len(steps) - 1:
                raise SiteError(f"{sid} step {idx}: board completed before final step")
        else:
            raise SiteError(f"{sid} step {idx}: unknown op {op}")

    require(is_complete(config), f"{sid}: solution does not complete the board; missing {sorted(active_ids(config) - set(placed))}")
    require(check_story(), f"{sid}: completed without the story piece placed")
    if site["type"] in {"shift", "finale"}:
        require(config == "newshape" and shift_seen, f"{sid}: shift site did not end in newshape")
    else:
        require(config == "blueprint", f"{sid}: non-shift site must end in blueprint")
    if site["id"] == "LVL-04-06":
        require(any(sockets[k].get("heart") and pieces[v].get("patch") for k, v in placed.items()), f"{sid}: finale did not place PATCH token in heart")
    return {
        "id": sid, "steps": len(steps), "config": config,
        "sockets_filled": len(placed), "pieces_end": len(pieces),
    }


def verify(levels_path: Path = LEVELS_PATH) -> dict:
    data = json.loads(levels_path.read_text(encoding="utf-8"))
    require(data.get("schema") == "fitboard-schema/1", "bad schema id")
    require(data.get("version") == 1, "bad schema version")
    sites = data.get("sites", [])
    require(len(sites) == 24, f"expected 24 sites, got {len(sites)}")
    ids = [s.get("id") for s in sites]
    require(len(ids) == len(set(ids)), "duplicate site ids")
    layout = data["layout_bounds"]
    story_ids: set[str] = set()
    for site in sites:
        validate_site_shape(site, layout, story_ids)
    require(len(story_ids) == 24, f"expected 24 story piece ids, got {len(story_ids)}")
    for chapter, (prefix, count) in EXPECTED_CHAPTERS.items():
        chapter_sites = [s for s in sites if s["chapter"] == chapter]
        require(len(chapter_sites) == count, f"{chapter}: expected {count} sites, got {len(chapter_sites)}")
        require([s["index"] for s in chapter_sites] == list(range(1, count + 1)), f"{chapter}: indexes not 1..{count}")
        require(all(s["id"].startswith(prefix) for s in chapter_sites), f"{chapter}: id prefix mismatch")
    shifts = [s["id"] for s in sites if s["type"] in {"shift", "finale"}]
    require(len(shifts) == 9, f"expected 9 shift/finale sites, got {len(shifts)}")
    replays = [replay_site(s) for s in sites]
    return {"sites": len(sites), "story_ids": len(story_ids), "shift_sites": shifts, "replays": replays}


if __name__ == "__main__":
    try:
        result = verify()
    except SiteError as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: unexpected error: {exc}")
        sys.exit(1)
    print(f"PASS: {result['sites']} sites, {result['story_ids']} story pieces, {len(result['shift_sites'])} shift/finale sites")
    for row in result["replays"]:
        print(f"  {row['id']}: {row['steps']} steps -> {row['config']}, {row['sockets_filled']} sockets")
