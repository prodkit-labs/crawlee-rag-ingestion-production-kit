from __future__ import annotations

from .models import Chunk

QUERIES: dict[str, str] = {
    "web policy": "url policy denied allowed domains",
    "chunk metadata": "chunk metadata source version token",
    "cost report": "cost page chunk estimate",
}


def score_chunk(query: str, chunk: Chunk) -> int:
    terms = set(query.lower().split())
    text = f"{chunk.title} {chunk.text}".lower()
    return sum(1 for term in terms if term in text)


def evaluate_retrieval(chunks: list[Chunk]) -> dict[str, object]:
    results: list[dict[str, object]] = []
    for query_id, query in QUERIES.items():
        ranked = sorted(chunks, key=lambda chunk: score_chunk(query, chunk), reverse=True)
        top = ranked[0]
        results.append(
            {
                "query_id": query_id,
                "query": query,
                "top_chunk_id": top.chunk_id,
                "score": score_chunk(query, top),
                "passed": score_chunk(query, top) > 0,
            }
        )
    return {
        "query_count": len(results),
        "passed_count": sum(1 for result in results if result["passed"]),
        "results": results,
    }
