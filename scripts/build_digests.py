#!/usr/bin/env python3
"""Build the shared economic briefing and per-member evidence digests for a snapshot (D25).

Member runs read these instead of full items, to cut tokens per run. Both are built
mechanically (no model), so they are free to rebuild and reproducible:
  - briefing.md: meeting and roster, previous statement, 12 months of votes, latest SEP,
    recent economic data, policy-relevant sentences from the minutes, the Chair's recent
    communications, and each voter's latest policy signal.
  - <member>.md: that member's most policy-relevant sentences, newest items first, each quoted
    verbatim with its snapshot item id; dissent statements in full; a staleness flag.
Every quote is a verbatim sentence from the cited item (checked by scripts/checks/digests.py).

Usage:
    python3 scripts/build_digests.py <snapshot>
Writes data/digests/<snapshot>/. Ends by running scripts/verify_snapshot.py.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

OUT = snap.REPO_ROOT / "data" / "digests"
STALE_DAYS = 31
MEMBER_WORDS = 1600
MINUTES_WORDS = 1100
CHAIR_WORDS = 900
SIGNAL_SENTENCES = 2

POLICY_TERMS = [r"inflation", r"\bpolicy\b", r"restrictive", r"neutral", r"accommodat", r"\brates?\b", r"federal funds",
                r"target range", r"tighten", r"\braise", r"\bhike", r"\bhold", r"\bcut", r"\blower", r"labou?r market",
                r"unemployment", r"expectations", r"outlook", r"\brisks?\b", r"dissent", r"appropriate",
                r"price stability", r"\bPCE\b", r"\bCPI\b", r"\bwages?\b", r"upside", r"downside", r"balance of risks"]
STANCE = re.compile(r"\b(I|my|we|our)\b[^.]{0,80}\b(believe|think|see|support|prefer|favor|expect|view|judge|anticipate|"
                    r"would|will|should|need)\b", re.I)


def slug(member: str) -> str:
    return re.sub(r"[^a-z]+", "-", member.split()[-1].lower()).strip("-")


def body_of(text: str) -> str:
    """Item text without the speech header block (title and '- Field:' lines)."""
    parts = text.split("\n\n")
    keep = [p for p in parts if not p.startswith("# ") and not re.match(r"^- (Member|Date|Venue|Type|Topic|Source):", p)]
    return "\n\n".join(keep)


def sentences(text: str) -> List[str]:
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z“\"(])|(?<=[.!?][\"”’)])\s+(?=[A-Z“\"(])", text)
    # Skip sentences that run across a PDF page break (they pick up the page header or number).
    page_marks = re.compile(r"Press Conference FINAL|Page \d+ of \d+|\f")
    return [p.strip() for p in parts if 40 <= len(p.strip()) <= 600 and not page_marks.search(p)]


def score(s: str) -> float:
    base = sum(len(re.findall(t, s, re.I)) for t in POLICY_TERMS)
    return base + (2 if STANCE.search(s) and base else 0)


def top_sentences(text: str, n: int) -> List[str]:
    sents = sentences(text)
    ranked = sorted(range(len(sents)), key=lambda i: (-score(sents[i]), i))[:n]
    return [sents[i] for i in sorted(ranked) if score(sents[i]) >= 2]


def chair_answers(transcript: str, surname: str) -> str:
    """Only the Chair's words from a press-conference transcript."""
    pieces = re.split(r"(\b[A-Z][A-Z' .-]{2,40}\.\s)", transcript)
    out, speaking = [], False
    for p in pieces:
        if re.fullmatch(r"\b[A-Z][A-Z' .-]{2,40}\.\s", p or ""):
            speaking = surname.upper() in p and ("CHAIR" in p)
            continue
        if speaking:
            out.append(p)
    return " ".join(out)


def quote(s: str, item_id: str) -> str:
    return f'- "{s}" [{item_id}]'


def words(lines: List[str]) -> int:
    return sum(len(x.split()) for x in lines)


def load(d: Path):
    manifest = snap.read_manifest(d)
    items = manifest["items"]
    get = lambda i: (d / i["path"]).read_text()  # noqa: E731
    return manifest, items, get


def member_items(items: List[dict], member: str) -> List[dict]:
    return sorted((i for i in items if i["id"].startswith("speech:") and i.get("member") == member),
                  key=lambda i: i["published_at"], reverse=True)


def build_member_digest(d: Path, member: str, notes: dict) -> str:
    manifest, items, get = load(d)
    cutoff = datetime.fromisoformat(manifest["cutoffs"]["fed_communication"])
    mine = member_items(items, member)
    lines = [f"# Evidence digest — {member}", "",
             f"Snapshot `{d.name}`. Verbatim sentences selected mechanically (D25); each cites its item id.", ""]
    own = [i for i in mine if i["type"] != "press_conference"]
    if own:
        newest = date.fromisoformat(own[0]["published_at"][:10])
        gap = (cutoff.date() - newest).days
        flag = f" — **STALE: more than a month before the cutoff; treat the current view as inferred**" if gap > STALE_DAYS else ""
        lines.append(f"Newest own item: {newest} ({gap} days before the Fed-communication cutoff {cutoff.date()}){flag}.")
    else:
        lines.append("No own items in the window.")
    note = notes.get(member)
    if note:
        lines.append(f"Evidence status: **{note['evidence']}** ({note['decision']}). {note['summary']}")
    lines.append("")
    budget = MEMBER_WORDS
    per_item = [8, 7, 6, 5, 4, 4, 3, 3, 3, 3, 3, 3]
    for n, i in enumerate(mine):
        text = get(i)
        if i["type"] == "press_conference":
            text = chair_answers(text, member.split()[-1])
        if i["type"] == "dissent_statement":
            picked = [s for s in sentences(body_of(text))][:12]
        else:
            picked = top_sentences(body_of(text), per_item[min(n, len(per_item) - 1)])
        if not picked:
            continue
        block = [f"### {i['published_at'][:10]} · {i['type'].replace('_', ' ')} · {i['title'][:90]}"] + \
                [quote(s, i["id"]) for s in picked] + [""]
        if words(block) > budget and n > 1:
            break
        lines += block
        budget -= words(block)
    return "\n".join(lines) + "\n"


def bp(change) -> str:
    return "" if change is None else "{:+.0f} bp".format(change * 100)


def build_briefing(d: Path) -> str:
    manifest, items, get = load(d)
    by_id = {i["id"]: i for i in items}
    meeting = manifest["meeting"]
    L = [f"# Economic briefing — snapshot `{d.name}`", "",
         f"Meeting {meeting['meeting_start']} to {meeting['meeting_end']}; SEP meeting: {'yes' if meeting.get('sep') else 'no'}. "
         f"Fed-communication cutoff {manifest['cutoffs']['fed_communication'][:10]}; data cutoff {manifest['cutoffs']['data'][:10]}. "
         "Built mechanically (D25); quotes are verbatim with item ids.", ""]
    roster = next((json.loads(get(i)) for i in items if i["type"] == "roster"), None)
    if roster:
        L += ["## Roster [fed:roster]", f"Voters: {', '.join(roster['voters'])}. Chair: {roster.get('chair')}; Vice Chair: {roster.get('vice_chair')}.",
              *([f"Note: {n}" for n in roster.get("notes", [])]), ""]
    stmt = next((i for i in items if i["type"] == "statement"), None)
    if stmt:
        L += [f"## Previous statement [{stmt['id']}]", "", get(stmt).strip(), ""]
    votes = sorted((json.loads(get(i)) | {"_id": i["id"]} for i in items if i["type"] == "vote_record"), key=lambda v: v["meeting"])
    if votes:
        L += ["## Decisions and votes, last 12 months", "", "| Meeting | Target range | Change | Vote | Dissents (type, lean, preferred) | Source |",
              "| --- | --- | --- | --- | --- | --- |"]
        for v in votes:
            ds = "; ".join(f"{x['name']} ({x.get('type')}, {x.get('lean')}, {bp(x['preferred_change'])})"
                           for x in v["dissents"]) or "none"
            ch = "" if v["change"] is None else f"{v['change']*100:+.0f} bp"
            L.append(f"| {v['meeting']} | {v['target_range'][0]}–{v['target_range'][1]} | {ch} | {v['vote_for']}–{v['vote_against']} | {ds} | [{v['_id']}] |")
        L.append("")
    sep_item = next((i for i in items if i["type"] == "sep"), None)
    if sep_item:
        s = json.loads(get(sep_item))
        hs = list(s["dots"])
        L += [f"## Latest SEP ({s['meeting']}) [{sep_item['id']}]", "", "| Variable | " + " | ".join(hs) + " |", "| --- |" + " --- |" * len(hs)]
        for name, v in s["variables"].items():
            L.append(f"| {name} median | " + " | ".join(v["median"].get(h, "") for h in hs) + " |")
        L += ["", "Federal funds rate dots (midpoint: count): " + "; ".join(
            f"{h}: " + ", ".join(f"{m}×{c}" for m, c in sorted(s["dots"][h].items(), reverse=True)) for h in hs),
              f"Participants: {s.get('participants_note')}", ""]
    econ = sorted((i for i in items if i["type"] == "economic_data"), key=lambda i: i["id"])
    if econ:
        L += ["## Economic data (as first known on the as-of date)", ""]
        for i in econ:
            r = json.loads(get(i))
            obs = r["observations"][-6:]
            line = f"- **{r['name']}** [{i['id']}], as of {r['as_of']} (vintage {r['vintage_date']}): " + ", ".join(f"{o['date'][:7]} {o['value']}" for o in obs)
            if r.get("derived") and r["derived"]["values"]:
                dv = r["derived"]["values"][-6:]
                line += f". {r['derived']['method'].capitalize()}: " + ", ".join(f"{o['date'][:7]} {o['value']}" for o in dv)
            L.append(line)
        L.append("")
    mins = next((i for i in items if i["type"] == "minutes"), None)
    if mins:
        L += [f"## Minutes of the previous meeting — policy-relevant sentences [{mins['id']}]", ""]
        picked = top_sentences(get(mins), 60)
        out, used = [], 0
        for snt in picked:
            if used + len(snt.split()) > MINUTES_WORDS:
                break
            out.append(quote(snt, mins["id"]))
            used += len(snt.split())
        L += out + [""]
    if roster and roster.get("chair"):
        chair = roster["chair"]
        L += [f"## The Chair's recent communications ({chair})", ""]
        used = 0
        for i in member_items(items, chair)[:4]:
            text = get(i)
            if i["type"] == "press_conference":
                text = chair_answers(text, chair.split()[-1])
            picked = top_sentences(body_of(text), 7)
            block = [f"### {i['published_at'][:10]} · {i['type'].replace('_', ' ')}"] + [quote(s, i["id"]) for s in picked]
            if used + words(block) > CHAIR_WORDS and used:
                break
            L += block + [""]
            used += words(block)
    if roster:
        L += ["## Each voter's latest policy signal", ""]
        for v in roster["voters"]:
            mine = [i for i in member_items(items, v) if i["type"] != "press_conference"]
            if not mine:
                L.append(f"- {v}: no items in the window.")
                continue
            i = mine[0]
            picked = top_sentences(body_of(get(i)), SIGNAL_SENTENCES)
            L.append(f"- **{v}** ({i['published_at'][:10]}): " + " ".join(f'"{s}" [{i["id"]}]' for s in picked))
        L.append("")
    L.append("Simulation inputs — quotes are public statements; the simulation's own text is not.")
    return "\n".join(L) + "\n"


def build(name: str) -> Dict[str, int]:
    d = snap.SNAPSHOTS_DIR / name
    notes_file = snap.REPO_ROOT / "data" / "member-notes.json"
    notes = json.loads(notes_file.read_text()).get("members", {}) if notes_file.exists() else {}
    out = OUT / name
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.md"):
        old.unlink()
    sizes = {}
    briefing = build_briefing(d)
    (out / "briefing.md").write_text(briefing)
    sizes["briefing"] = len(briefing)
    roster = next((i for i in snap.read_manifest(d)["items"] if i["type"] == "roster"), None)
    voters = json.loads((d / roster["path"]).read_text())["voters"] if roster else []
    for v in voters:
        text = build_member_digest(d, v, notes)
        (out / f"{slug(v)}.md").write_text(text)
        sizes[slug(v)] = len(text)
    return sizes


def main(argv: Optional[List[str]] = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__)
        return 2
    sizes = build(argv[0])
    print(f"{argv[0]}: briefing ≈ {sizes.pop('briefing') // 4:,} tokens; digests ≈ " +
          ", ".join(f"{k} {v // 4:,}" for k, v in sizes.items()) + " tokens (chars/4)")
    import verify_snapshot
    return verify_snapshot.main([])


if __name__ == "__main__":
    sys.exit(main())
