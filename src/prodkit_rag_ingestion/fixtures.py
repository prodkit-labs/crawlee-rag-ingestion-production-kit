from __future__ import annotations

import json
from pathlib import Path

from .models import PageFixture

ROOT = Path(__file__).resolve().parents[2]


def load_pages(path: Path | None = None) -> list[PageFixture]:
    source = path or ROOT / "examples" / "fixtures" / "pages.json"
    rows = json.loads(source.read_text(encoding="utf-8"))
    return [PageFixture(**row) for row in rows]
