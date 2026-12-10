#!/usr/bin/env python3
"""Flag profile wording a member presents as if its cited evidence said it (#32, member rule 7).

A member's profile is background (rule 3): its quotes may not be in the evidence the member can cite. The December
failure (#32) was the simulated Warsh building his case on a test quoted in his profile ("clearly and at sufficient
speed … we have work to do") while citing evidence lines that don't contain it. This check finds every run of 5 words
that a member's output shares with a quotation in the Profile section of its packet (the member's own words, as the
profile quotes them) but that appears nowhere in the packet's evidence (the economic briefing and the member's
digest). Citation ids are ignored. A flagged phrase is "labeled" when its sentence in the output says
it comes from the profile (rule 7); otherwise it is "unlabeled", and the check fails.

It reads only stored files and makes no model call. It is separate from the scorer-locked checker
(`check_member_output.py`, #18) and changes no score.

Usage:
    python3 scripts/check_profile_wording.py <packet.md> <out-dir>       # one member
    python3 scripts/check_profile_wording.py --run <run-dir>             # every member of a run
"""
import json
import re
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Set, Tuple

N = 5
PROFILE_START = "## Profile"
PROFILE_END = "## How to run"
EVIDENCE_START = "# Economic briefing"
LABEL = re.compile(r"\bprofile\b", re.I)


CITATION = re.compile(r"\[[^\]]*:[^\]]*\]|`[^`]*`")  # [speech:warsh:…] ids and `code`
QUOTED = re.compile(r"[\"“]([^\"”]{20,})[\"”]")       # the member's own words, as the profile quotes them


def words(text: str) -> List[str]:
    text = CITATION.sub(" ", text)
    return re.findall(r"[a-z0-9]+", text.lower().replace("’", "'").replace("'", ""))


def grams(ws: List[str], n: int = N) -> Set[Tuple[str, ...]]:
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def sections(packet: str) -> Tuple[str, str]:
    """(profile text, evidence text) from a run packet."""
    p0, p1, e0 = packet.find(PROFILE_START), packet.find(PROFILE_END), packet.find(EVIDENCE_START)
    if min(p0, p1, e0) < 0:
        raise ValueError("packet is missing its Profile or evidence section")
    return packet[p0:p1], packet[e0:]


def strings(obj) -> Iterable[str]:
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v)


def output_sentences(out_dir: Path) -> List[str]:
    texts = []
    pred = out_dir / "prediction.json"
    if pred.exists():
        texts += list(strings(json.loads(pred.read_text())))
    reasoning = out_dir / "reasoning.md"
    if reasoning.exists():
        texts.append(reasoning.read_text())
    return [s for t in texts for s in re.split(r"(?<=[.!?])\s+|\n+", t) if s.strip()]


def check(packet_path: Path, out_dir: Path) -> List[Dict]:
    """One entry per output sentence that carries flagged profile wording."""
    profile, evidence = sections(packet_path.read_text())
    quoted = set().union(*[grams(words(q)) for q in QUOTED.findall(profile)] or [set()])
    suspect = quoted - grams(words(evidence))
    found = []
    for sentence in output_sentences(out_dir):
        ws = words(sentence)
        hits = [i for i in range(len(ws) - N + 1) if tuple(ws[i:i + N]) in suspect]
        if not hits:
            continue
        # merge overlapping 5-word windows into phrases
        phrases, start, end = [], hits[0], hits[0] + N
        for i in hits[1:]:
            if i <= end:
                end = i + N
            else:
                phrases.append(" ".join(ws[start:end]))
                start, end = i, i + N
        phrases.append(" ".join(ws[start:end]))
        found.append({"phrases": phrases, "labeled": bool(LABEL.search(sentence)), "sentence": sentence.strip()[:300]})
    return found


def report(name: str, found: List[Dict]) -> str:
    unlabeled = [f for f in found if not f["labeled"]]
    lines = [f"{name}: {len(unlabeled)} unlabeled, {len(found) - len(unlabeled)} labeled"]
    for f in found:
        lines.append(f"  - {'labeled' if f['labeled'] else 'UNLABELED'}: {' | '.join(f['phrases'])}")
    return "\n".join(lines)


def main(argv: List[str]) -> int:
    if len(argv) == 2 and argv[0] == "--run":
        members = sorted(p for p in Path(argv[1]).glob("members/*") if (p / "packet.md").exists())
        pairs = [(m.name, m / "packet.md", m / "out") for m in members]
    elif len(argv) == 2:
        pairs = [(Path(argv[1]).as_posix(), Path(argv[0]), Path(argv[1]))]
    else:
        print(__doc__)
        return 2
    failed = False
    for name, packet, out in pairs:
        found = check(packet, out)
        failed |= any(not f["labeled"] for f in found)
        print(report(name, found))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
