#!/usr/bin/env python3
"""Write the material for an owner's E8 read: for each member output, its views and EVERY packet line it cites (#32).

Same layout as tests/e8-final-material.md: the preferred move, the economy view and policy reasons as written, then every
line of the member's own packet evidence (briefing and digest) tagged with each id it cites, with no selection and no
truncation. Model-grader verdicts are not shown. Reads stored files only; no model call.

Usage:
    python3 scripts/e8_material.py <out.md> "<title>" <label>=<member-dir-or-call-dir> [...]
A member dir holds packet.md and out/ (prediction.json, reasoning.md).
"""
import json
import sys
from pathlib import Path
from typing import Dict, List

BRIEFING = "# Economic briefing"


def cited_lines(packet: str, cid: str) -> List[str]:
    tag = f"[{cid}]"
    lines = packet[packet.find(BRIEFING):].splitlines()
    found, seen = [], set()
    for i, line in enumerate(lines):
        if tag not in line:
            continue
        if line.startswith("#"):  # a section tagged with the id: keep its body
            body = []
            for nxt in lines[i + 1:]:
                if nxt.startswith("#"):
                    break
                if nxt.strip():
                    body.append(nxt.strip())
            text = line.lstrip("# ").strip() + (": " + " / ".join(body) if body else "")
        else:
            text = line.strip().lstrip("- ").strip()
        if text not in seen:
            seen.add(text)
            found.append(text)
    return found


def move(pp: Dict) -> str:
    tr = pp.get("target_range") or []
    rng = f", to {tr[0]}–{tr[1]}%" if len(tr) == 2 else ""
    return f"{pp.get('action')} {pp.get('change_bp')} bp{rng}"


def section(n: int, label: str, d: Path) -> str:
    packet = (d / "packet.md").read_text()
    p = json.loads((d / "out" / "prediction.json").read_text())
    ev, pp = p.get("economy_view", {}), p.get("policy_preference", {})
    uses: Dict[str, List[str]] = {}
    for part, cites in (("economy", ev.get("citations", [])), ("policy", pp.get("citations", []))):
        for c in cites:
            uses.setdefault(c, []).append(part)
    out = [f"## {n}. {p.get('member')} ({label})", "", f"**Preferred move:** {move(pp)}", "",
           f"**Economy view:** {ev.get('summary', '')}", "", f"**Policy reasons:** {pp.get('reasons', '')}", "",
           f"**Every cited quote** ({len(uses)} ids):", ""]
    for cid, parts in uses.items():
        out.append(f"- `{cid}` (cited for {' + '.join(parts)}):")
        lines = cited_lines(packet, cid)
        out += [f"    - {line}" for line in lines] or ["    - *(no line in this member's packet carries this id)*"]
    reasoning = d / "out" / "reasoning.md"
    if reasoning.exists():
        out += ["", "<details><summary>Reasoning as written</summary>", "", reasoning.read_text().strip(), "", "</details>"]
    return "\n".join(out) + "\n"


def main(argv: List[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    out, title, pairs = Path(argv[0]), argv[1], [a.split("=", 1) for a in argv[2:]]
    head = (f"# {title}\n\n*Simulation — not statements by Federal Reserve officials.* For each output: its preferred move, "
            "its economy view and policy reasons as written, and **every** line of its own packet tagged with each id it "
            "cites (no selection, no truncation). The model grader's verdicts are not shown.\n\nMark **yes** if the economy "
            "view and preferred policy both follow from what it cites (small overreach is fine), **no** if either doesn't or a "
            "quote it relies on isn't there.\n")
    out.write_text(head + "\n" + "\n".join(section(i, label, Path(d)) for i, (label, d) in enumerate(pairs, 1)))
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
