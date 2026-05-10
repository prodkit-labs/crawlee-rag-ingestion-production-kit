from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class PageFixture:
    page_id: str
    url: str
    title: str
    body: str


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    page_id: str
    url: str
    title: str
    ordinal: int
    text: str
    token_estimate: int
    metadata: dict[str, str]

    def as_dict(self) -> dict[str, object]:
        return asdict(self)
