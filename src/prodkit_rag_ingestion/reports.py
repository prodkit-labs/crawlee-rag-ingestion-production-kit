from __future__ import annotations

from .models import Chunk, PageFixture
from .retrieval import evaluate_retrieval


def ingestion_success_report(pages: list[PageFixture], chunks: list[Chunk]) -> dict[str, object]:
    return {
        "page_count": len(pages),
        "chunk_count": len(chunks),
        "empty_chunk_count": sum(1 for chunk in chunks if not chunk.text.strip()),
        "total_token_estimate": sum(chunk.token_estimate for chunk in chunks),
        "passed": bool(pages) and bool(chunks) and all(chunk.text.strip() for chunk in chunks),
    }


def cost_report(
    pages: list[PageFixture],
    chunks: list[Chunk],
    *,
    cost_per_page: float = 0.002,
    cost_per_chunk: float = 0.0004,
) -> dict[str, object]:
    page_cost = len(pages) * cost_per_page
    chunk_cost = len(chunks) * cost_per_chunk
    return {
        "page_count": len(pages),
        "chunk_count": len(chunks),
        "cost_per_page": cost_per_page,
        "cost_per_chunk": cost_per_chunk,
        "estimated_total_cost": round(page_cost + chunk_cost, 6),
    }


def all_reports(pages: list[PageFixture], chunks: list[Chunk]) -> dict[str, object]:
    return {
        "ingestion": ingestion_success_report(pages, chunks),
        "retrieval": evaluate_retrieval(chunks),
        "cost": cost_report(pages, chunks),
    }
