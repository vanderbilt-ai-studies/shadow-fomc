#!/usr/bin/env python3
"""Verify snapshots automatically and write tests/verification-report.md.

Runs every check for every snapshot that exists (or only the ones named), prints a summary,
and rewrites the report: failures and items that need the owner come first. Collectors call
this at the end of every run, so the report is always current.

Checks live in two places:
  - core checks here: nothing past its cutoff; a frozen snapshot still matches its hash
  - one module per data source in scripts/checks/ (e.g. checks/fed_records.py), each
    exposing CHECKS: a list of functions taking a Context and returning a list of Results.
    A new collector adds its own module there; no change to this file is needed.

Usage:
    python3 scripts/verify_snapshot.py [<snapshot> ...]
Exit status is 1 if any check FAILED.
"""

from __future__ import annotations

import importlib
import json
import pkgutil
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable, Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot as snap  # noqa: E402

REPORT = snap.REPO_ROOT / "tests" / "verification-report.md"
PASS, FAIL, NEEDS_YOU, INFO = "PASS", "FAIL", "NEEDS YOU", "INFO"


@dataclass
class Result:
    check: str
    status: str
    detail: str = ""


@dataclass
class Context:
    name: str
    dir: Path
    meeting: dict
    manifest: dict
    _cache: Dict[str, object] = field(default_factory=dict)

    def items(self, type_: str, id_prefix: str = "") -> List[dict]:
        return [i for i in self.manifest.get("items", []) if i["type"] == type_ and i["id"].startswith(id_prefix)]

    def text(self, item: dict) -> str:
        return (self.dir / item["path"]).read_text()

    def json(self, item: dict):
        return json.loads(self.text(item))


Check = Callable[[Context], List[Result]]


def core_checks(ctx: Context) -> List[Result]:
    errors = snap.validate(ctx.dir, ctx.meeting)
    out = [Result("Nothing past its cutoff; manifest valid", FAIL if errors else PASS,
                  "; ".join(errors[:5]) if errors else f"{len(ctx.manifest.get('items', []))} items")]
    if (ctx.dir / snap.FROZEN).exists():
        problems = [e for e in snap.verify(ctx.dir, ctx.meeting) if "hash" in e]
        out.append(Result("Frozen snapshot unchanged", FAIL if problems else PASS, "; ".join(problems)))
    spot = snap.REPO_ROOT / "tests" / "spot-checks.md"
    if spot.exists():
        section = re.search(rf"<!-- begin {re.escape(ctx.name)} -->(.*?)<!-- end {re.escape(ctx.name)} -->",
                            spot.read_text(), flags=re.S)
        if section:
            open_boxes = section.group(1).count("- [ ]")
            out.append(Result("Manual spot-checks still open", INFO,
                              f"{open_boxes} box(es) in tests/spot-checks.md not covered by automation or a cross-check"))
    return out


def load_checks() -> List[Check]:
    import checks  # scripts/checks/
    found: List[Check] = []
    for mod in sorted(pkgutil.iter_modules(checks.__path__), key=lambda m: m.name):
        module = importlib.import_module(f"checks.{mod.name}")
        found.extend(getattr(module, "CHECKS", []))
    return found


def verify_one(name: str, meeting: dict, checks: List[Check]) -> List[Result]:
    d = snap.SNAPSHOTS_DIR / name
    try:
        manifest = snap.read_manifest(d)
    except Exception as e:
        return [Result("Manifest readable", FAIL, str(e))]
    ctx = Context(name, d, meeting, manifest)
    results = core_checks(ctx)
    for check in checks:
        try:
            results.extend(check(ctx))
        except Exception as e:  # a crashing check is a failure, not a pass
            results.append(Result(getattr(check, "__name__", "check"), FAIL, f"check crashed: {e!r}"))
    return results


def write_report(all_results: Dict[str, List[Result]], path: Path = REPORT) -> None:
    flat = [(n, r) for n, rs in all_results.items() for r in rs]
    count = lambda s: sum(1 for _, r in flat if r.status == s)  # noqa: E731
    lines = [
        "# Verification report",
        "",
        f"Generated {datetime.now(snap.ET).strftime('%Y-%m-%d %H:%M %Z')} by `scripts/verify_snapshot.py`, "
        "which runs after every collector. **Skim the first two sections**; the table below is the detail.",
        "",
        f"**{len(all_results)} snapshots · {count(PASS)} passed · {count(FAIL)} failed · "
        f"{count(NEEDS_YOU)} need you · {count(INFO)} notes**",
        "",
        "## Failed",
        "",
    ]
    lines += [f"- **{n}** — {r.check}: {r.detail}" for n, r in flat if r.status == FAIL] or ["None."]
    lines += ["", "## Needs you", ""]
    lines += [f"- **{n}** — {r.check}: {r.detail}" for n, r in flat if r.status == NEEDS_YOU] or ["None."]
    lines += ["", "## All checks", ""]
    for n, rs in all_results.items():
        lines += [f"### {n}", "", "| Check | Result | Detail |", "| --- | --- | --- |"]
        lines += [f"| {r.check} | {r.status} | {r.detail.replace('|', '/')} |" for r in rs]
        lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines))


def main(argv: Optional[List[str]] = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    meetings = snap.load_meetings()
    names = argv or [n for n in meetings if (snap.SNAPSHOTS_DIR / n / snap.MANIFEST).exists()]
    unknown = [n for n in names if n not in meetings]
    if unknown:
        print(f"ERROR: unknown snapshot(s): {', '.join(unknown)}", file=sys.stderr)
        return 1
    checks = load_checks()
    results = {n: verify_one(n, meetings[n], checks) for n in names}
    write_report(results)
    failed = needs = 0
    for n, rs in results.items():
        f = [r for r in rs if r.status == FAIL]
        y = [r for r in rs if r.status == NEEDS_YOU]
        failed += len(f)
        needs += len(y)
        print(f"{n}: {sum(r.status == PASS for r in rs)} passed, {len(f)} failed, {len(y)} need you")
        for r in f:
            print(f"  FAIL {r.check}: {r.detail}")
    print(f"report: {REPORT.relative_to(snap.REPO_ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
