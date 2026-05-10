from __future__ import annotations

import json
from pathlib import Path

from prodkit_rag_ingestion.chunking import chunk_pages
from prodkit_rag_ingestion.fixtures import load_pages
from prodkit_rag_ingestion.reports import cost_report, ingestion_success_report
from prodkit_rag_ingestion.retrieval import evaluate_retrieval

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "examples" / "fixtures"


def write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    pages = load_pages()
    chunks = chunk_pages(pages)
    (FIXTURES / "chunks.jsonl").write_text(
        "\n".join(json.dumps(chunk.as_dict(), sort_keys=True) for chunk in chunks) + "\n",
        encoding="utf-8",
    )
    write_json(FIXTURES / "ingestion-success-report.json", ingestion_success_report(pages, chunks))
    write_json(FIXTURES / "retrieval-report.json", evaluate_retrieval(chunks))
    write_json(FIXTURES / "cost-report.json", cost_report(pages, chunks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
