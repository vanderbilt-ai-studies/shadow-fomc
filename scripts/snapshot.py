#!/usr/bin/env python3
"""Snapshot container for Shadow FOMC: cutoffs, manifest validation, freeze and verify.

Every meeting run reads one snapshot: a folder of dated inputs plus manifest.json.
Nothing published at or after the cutoff that applies to an item's type may be in it
(SPEC.md section 4). Freezing records a hash; a frozen snapshot must never change.

Usage:
    python3 scripts/snapshot.py add-meeting --start YYYY-MM-DD --end YYYY-MM-DD [--sep]
                                [--variant NAME] [--data-cutoff night_before|blackout]
    python3 scripts/snapshot.py cutoffs
    python3 scripts/snapshot.py init <snapshot>
    python3 scripts/snapshot.py validate <snapshot>
    python3 scripts/snapshot.py freeze <snapshot>
    python3 scripts/snapshot.py verify <snapshot>

<snapshot> is a name from data/meetings.json (<decision-day>[-<variant>]) or a path to its folder.
Exit status is 0 on success and 1 on any validation or verification failure.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Optional
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
REPO_ROOT = Path(__file__).resolve().parent.parent
MEETINGS_FILE = REPO_ROOT / "data" / "meetings.json"
SNAPSHOTS_DIR = REPO_ROOT / "data" / "snapshots"
MANIFEST = "manifest.json"
FROZEN = "FROZEN.json"

# Which cutoff applies to each item type (SPEC.md section 4).
# Members' own words stop at the blackout; official records and data run to the data cutoff.
FED_COMMUNICATION = "fed_communication"
DATA = "data"
ITEM_TYPES: Dict[str, str] = {
    "speech": FED_COMMUNICATION,
    "testimony": FED_COMMUNICATION,
    "interview": FED_COMMUNICATION,
    "press_conference": FED_COMMUNICATION,
    "dissent_statement": FED_COMMUNICATION,
    "essay": FED_COMMUNICATION,
    "statement": DATA,
    "implementation_note": DATA,
    "sep": DATA,
    "minutes": DATA,
    "vote_record": DATA,
    "roster": DATA,
    "economic_data": DATA,
}
REQUIRED_FIELDS = ("id", "type", "title", "source_url", "published_at", "retrieved_at", "path")
DATE_ONLY = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class SnapshotError(Exception):
    pass


# ---------------------------------------------------------------- cutoffs

@dataclass(frozen=True)
class Cutoffs:
    """Exclusive cutoffs: an item is allowed only if published strictly before the instant."""

    fed_communication: datetime
    data: datetime

    def for_type(self, item_type: str) -> datetime:
        return self.fed_communication if ITEM_TYPES[item_type] == FED_COMMUNICATION else self.data

    def to_json(self) -> dict:
        return {
            FED_COMMUNICATION: self.fed_communication.isoformat(),
            DATA: self.data.isoformat(),
            "_rule": "exclusive: items must be published strictly before these instants (ET)",
        }


def blackout_start(meeting_start: date) -> datetime:
    """Midnight ET at the start of the second Saturday before the meeting's first day."""
    days_back = (meeting_start.weekday() - 5) % 7 or 7  # Saturday is weekday 5
    first_saturday = meeting_start - timedelta(days=days_back)
    second_saturday = first_saturday - timedelta(days=7)
    return datetime.combine(second_saturday, time(0, 0), tzinfo=ET)


def compute_cutoffs(meeting: dict) -> Cutoffs:
    start = date.fromisoformat(meeting["meeting_start"])
    comm = blackout_start(start)
    rule = meeting.get("data_cutoff", "night_before")
    if rule == "night_before":
        data = datetime.combine(start, time(0, 0), tzinfo=ET)  # i.e. through 11:59:59 p.m. the night before
    elif rule == "blackout":
        data = comm
    else:
        raise SnapshotError(f"unknown data_cutoff rule {rule!r}")
    return Cutoffs(fed_communication=comm, data=data)


def load_meetings(path: Path = MEETINGS_FILE) -> Dict[str, dict]:
    return json.loads(path.read_text())["snapshots"]


def add_meeting(start: str, end: str, sep: bool, variant: Optional[str] = None,
                data_cutoff: str = "night_before", path: Path = MEETINGS_FILE) -> str:
    """Register a snapshot for any meeting by date. Returns the snapshot name.

    The name is the decision day (meeting_end), plus "-<variant>" when given.
    """
    start_d, end_d = date.fromisoformat(start), date.fromisoformat(end)
    if not 0 <= (end_d - start_d).days <= 2:
        raise SnapshotError(f"meeting end {end} should be 0-2 days after start {start}")
    if data_cutoff not in ("night_before", "blackout"):
        raise SnapshotError(f"unknown data_cutoff rule {data_cutoff!r}")
    if variant is not None and not re.match(r"^[a-z0-9][a-z0-9-]*$", variant):
        raise SnapshotError(f"variant must be lowercase letters, digits, and hyphens: {variant!r}")
    name = end + (f"-{variant}" if variant else "")
    config = json.loads(path.read_text())
    if name in config["snapshots"]:
        raise SnapshotError(f"snapshot {name!r} already exists in {path.name}")
    config["snapshots"][name] = {"meeting_start": start, "meeting_end": end, "sep": sep, "data_cutoff": data_cutoff}
    path.write_text(json.dumps(config, indent=2) + "\n")
    return name


# ---------------------------------------------------------------- timestamps

def parse_published(value: str) -> datetime:
    """Datetime with offset, or a bare date treated conservatively as 11:59:59 p.m. ET that day."""
    if not isinstance(value, str):
        raise SnapshotError(f"published_at must be a string, got {value!r}")
    if DATE_ONLY.match(value):
        return datetime.combine(date.fromisoformat(value), time(23, 59, 59), tzinfo=ET)
    return parse_aware(value, "published_at")


def parse_aware(value: str, field: str) -> datetime:
    try:
        dt = datetime.fromisoformat(value)
    except (TypeError, ValueError):
        raise SnapshotError(f"{field} is not an ISO date/time: {value!r}")
    if dt.tzinfo is None:
        raise SnapshotError(f"{field} has no time zone offset: {value!r}")
    return dt


# ---------------------------------------------------------------- manifest

def manifest_path(snapshot_dir: Path) -> Path:
    return snapshot_dir / MANIFEST


def read_manifest(snapshot_dir: Path) -> dict:
    path = manifest_path(snapshot_dir)
    if not path.exists():
        raise SnapshotError(f"no {MANIFEST} in {snapshot_dir}")
    return json.loads(path.read_text())


def write_manifest(snapshot_dir: Path, manifest: dict) -> None:
    manifest_path(snapshot_dir).write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")


def init_snapshot(snapshot_dir: Path, name: str, meeting: dict) -> None:
    if snapshot_dir.exists():
        raise SnapshotError(f"{snapshot_dir} already exists")
    snapshot_dir.mkdir(parents=True)
    (snapshot_dir / "items").mkdir()
    write_manifest(snapshot_dir, {
        "snapshot": name,
        "meeting": {k: meeting[k] for k in ("meeting_start", "meeting_end", "sep")},
        "cutoffs": compute_cutoffs(meeting).to_json(),
        "items": [],
    })


def add_item(snapshot_dir: Path, meeting: dict, item: dict, content: bytes) -> None:
    """Write one item's file and append it to the manifest, refusing anything past its cutoff.

    For collection scripts (#2-#4). `item` needs every REQUIRED_FIELDS key; `path` is
    relative to the snapshot folder and should live under items/.
    """
    if (snapshot_dir / FROZEN).exists():
        raise SnapshotError(f"{snapshot_dir.name} is frozen; it cannot be changed")
    errors = check_item(item, compute_cutoffs(meeting), snapshot_dir, require_file=False)
    if errors:
        raise SnapshotError("; ".join(errors))
    manifest = read_manifest(snapshot_dir)
    if any(existing["id"] == item["id"] for existing in manifest["items"]):
        raise SnapshotError(f"duplicate id {item['id']!r}")
    target = snapshot_dir / item["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content)
    manifest["items"].append(item)
    write_manifest(snapshot_dir, manifest)


def check_item(item: dict, cutoffs: Cutoffs, snapshot_dir: Path, require_file: bool = True) -> List[str]:
    label = f"item {item.get('id', '?')!r}"
    missing = [f for f in REQUIRED_FIELDS if not item.get(f)]
    if missing:
        return [f"{label}: missing {', '.join(missing)}"]
    errors = []
    if item["type"] not in ITEM_TYPES:
        return [f"{label}: unknown type {item['type']!r} (known: {', '.join(sorted(ITEM_TYPES))})"]
    if not re.match(r"^https?://", item["source_url"]):
        errors.append(f"{label}: source_url is not an http(s) URL")
    try:
        published = parse_published(item["published_at"])
        retrieved = parse_aware(item["retrieved_at"], "retrieved_at")
    except SnapshotError as e:
        return errors + [f"{label}: {e}"]
    cutoff = cutoffs.for_type(item["type"])
    if published >= cutoff:
        errors.append(
            f"{label}: published {item['published_at']} is not before the "
            f"{ITEM_TYPES[item['type']]} cutoff {cutoff.isoformat()}"
        )
    if DATE_ONLY.match(item["published_at"]):
        published_day = date.fromisoformat(item["published_at"])
        if published_day > retrieved.astimezone(ET).date():
            errors.append(f"{label}: published after it was retrieved")
    elif published > retrieved:
        errors.append(f"{label}: published after it was retrieved")
    rel = Path(item["path"])
    if rel.is_absolute() or ".." in rel.parts or rel.name in (MANIFEST, FROZEN):
        errors.append(f"{label}: path must be inside the snapshot folder: {item['path']!r}")
    elif require_file and not (snapshot_dir / rel).is_file():
        errors.append(f"{label}: file not found: {item['path']}")
    return errors


def validate(snapshot_dir: Path, meeting: dict) -> List[str]:
    """Return a list of problems; an empty list means the snapshot is valid."""
    try:
        manifest = read_manifest(snapshot_dir)
    except (SnapshotError, json.JSONDecodeError) as e:
        return [str(e)]
    errors = []
    cutoffs = compute_cutoffs(meeting)
    if manifest.get("snapshot") != snapshot_dir.name:
        errors.append(f"manifest names snapshot {manifest.get('snapshot')!r}, folder is {snapshot_dir.name!r}")
    recorded = manifest.get("cutoffs", {})
    for key, expected in ((FED_COMMUNICATION, cutoffs.fed_communication), (DATA, cutoffs.data)):
        if recorded.get(key) != expected.isoformat():
            errors.append(f"manifest {key} cutoff {recorded.get(key)!r} != computed {expected.isoformat()}")
    seen = set()
    listed = set()
    for item in manifest.get("items", []):
        errors.extend(check_item(item, cutoffs, snapshot_dir))
        if item.get("id") in seen:
            errors.append(f"duplicate id {item.get('id')!r}")
        seen.add(item.get("id"))
        if item.get("path"):
            listed.add(Path(item["path"]).as_posix())
    for f in content_files(snapshot_dir):
        if f not in listed and f != MANIFEST:
            errors.append(f"file not listed in manifest: {f}")
    return errors


# ---------------------------------------------------------------- freeze / verify

def content_files(snapshot_dir: Path) -> List[str]:
    return sorted(
        p.relative_to(snapshot_dir).as_posix()
        for p in snapshot_dir.rglob("*")
        if p.is_file() and p.name != FROZEN and p.name != ".DS_Store"
    )


def snapshot_hash(snapshot_dir: Path) -> str:
    h = hashlib.sha256()
    for rel in content_files(snapshot_dir):
        h.update(rel.encode() + b"\0")
        h.update(hashlib.sha256((snapshot_dir / rel).read_bytes()).hexdigest().encode() + b"\n")
    return h.hexdigest()


def freeze(snapshot_dir: Path, meeting: dict) -> str:
    if (snapshot_dir / FROZEN).exists():
        raise SnapshotError(f"{snapshot_dir.name} is already frozen; frozen snapshots are never re-frozen")
    errors = validate(snapshot_dir, meeting)
    if errors:
        raise SnapshotError("refusing to freeze an invalid snapshot:\n  " + "\n  ".join(errors))
    digest = snapshot_hash(snapshot_dir)
    (snapshot_dir / FROZEN).write_text(json.dumps({
        "snapshot": snapshot_dir.name,
        "sha256": digest,
        "file_count": len(content_files(snapshot_dir)),
        "frozen_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }, indent=2) + "\n")
    return digest


def verify(snapshot_dir: Path, meeting: dict) -> List[str]:
    """Problems that should stop a run: not frozen, hash mismatch, or invalid contents."""
    frozen = snapshot_dir / FROZEN
    if not frozen.exists():
        return [f"{snapshot_dir.name} is not frozen"]
    recorded = json.loads(frozen.read_text())["sha256"]
    actual = snapshot_hash(snapshot_dir)
    errors = []
    if actual != recorded:
        errors.append(f"hash mismatch: frozen {recorded[:12]}…, now {actual[:12]}… — the snapshot changed after freezing")
    return errors + validate(snapshot_dir, meeting)


# ---------------------------------------------------------------- CLI

def resolve(arg: str, meetings: Dict[str, dict]) -> tuple:
    path = Path(arg)
    name = path.name if (path.is_dir() or "/" in arg) else arg
    if name not in meetings:
        raise SnapshotError(f"unknown snapshot {name!r} (known: {', '.join(meetings)})")
    snapshot_dir = path if (path.is_dir() or "/" in arg) else SNAPSHOTS_DIR / name
    return snapshot_dir, meetings[name]


def fmt(dt: datetime) -> str:
    shown = dt - timedelta(seconds=1)
    return f"before {dt.strftime('%Y-%m-%d %H:%M %Z')}  (last allowed: {shown.strftime('%a %b %d, %I:%M:%S %p %Z')})"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=["add-meeting", "cutoffs", "init", "validate", "freeze", "verify"])
    parser.add_argument("snapshot", nargs="?")
    parser.add_argument("--start", help="add-meeting: first day of the meeting (YYYY-MM-DD)")
    parser.add_argument("--end", help="add-meeting: decision day (YYYY-MM-DD)")
    parser.add_argument("--sep", action="store_true", help="add-meeting: meeting has a Summary of Economic Projections")
    parser.add_argument("--variant", help="add-meeting: suffix such as 'early' or 'rehearsal'")
    parser.add_argument("--data-cutoff", default="night_before", choices=["night_before", "blackout"],
                        help="add-meeting: when economic data and official records stop")
    args = parser.parse_args(argv)
    try:
        if args.command == "add-meeting":
            if not (args.start and args.end):
                parser.error("add-meeting needs --start and --end")
            name = add_meeting(args.start, args.end, args.sep, args.variant, args.data_cutoff)
            c = compute_cutoffs(load_meetings()[name])
            print(f"added {name}\n  Fed communication: {fmt(c.fed_communication)}\n  Data:              {fmt(c.data)}")
            return 0
        meetings = load_meetings()
        if args.command == "cutoffs":
            for name, meeting in meetings.items():
                c = compute_cutoffs(meeting)
                print(f"{name}\n  Fed communication: {fmt(c.fed_communication)}\n  Data:              {fmt(c.data)}")
            return 0
        if not args.snapshot:
            parser.error(f"{args.command} needs a snapshot name")
        snapshot_dir, meeting = resolve(args.snapshot, meetings)
        if args.command == "init":
            init_snapshot(snapshot_dir, snapshot_dir.name, meeting)
            print(f"created {snapshot_dir}")
            return 0
        if args.command == "freeze":
            print(f"frozen {snapshot_dir.name}: sha256 {freeze(snapshot_dir, meeting)}")
            return 0
        errors = validate(snapshot_dir, meeting) if args.command == "validate" else verify(snapshot_dir, meeting)
    except SnapshotError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    if errors:
        print(f"{args.command} FAILED for {snapshot_dir.name}:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    count = len(read_manifest(snapshot_dir)["items"])
    print(f"{args.command} OK: {snapshot_dir.name} ({count} items)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
