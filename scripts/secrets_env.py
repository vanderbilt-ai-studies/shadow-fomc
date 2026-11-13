"""Read API keys without ever putting them in code, git, logs, or chat (issue #4).

Order: the environment variable first, then a .env file in the repo root (ignored by git).
The key's value is never printed; errors say only where the key was looked for.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parent.parent


class MissingKey(Exception):
    pass


def read_dotenv(path: Path) -> dict:
    """Parse simple KEY=VALUE lines; ignores blanks, comments, an optional 'export ', and quotes."""
    values = {}
    if not path.exists():
        return values
    for line in path.read_text().splitlines():
        m = re.match(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$", line)
        if not m or line.lstrip().startswith("#"):
            continue
        value = m.group(2)
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[m.group(1)] = value
    return values


def get_key(name: str, dotenv: Optional[Path] = None) -> str:
    value = os.environ.get(name) or read_dotenv(dotenv or REPO_ROOT / ".env").get(name)
    if not value:
        raise MissingKey(f"{name} is not set. Set the environment variable or add a line {name}=... "
                         f"to {REPO_ROOT / '.env'} (that file is ignored by git).")
    return value


def fred_api_key(dotenv: Optional[Path] = None) -> str:
    return get_key("FRED_API_KEY", dotenv)


def redact(text: str, secret: str) -> str:
    """Remove a secret from text before it is logged or shown (e.g. a URL containing api_key=...)."""
    return text.replace(secret, "<FRED_API_KEY>") if secret else text
