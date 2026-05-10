from __future__ import annotations

from typing import Any

from .chunking import chunk_pages
from .fixtures import load_pages
from .reports import all_reports

try:
    from fastapi import FastAPI
except ModuleNotFoundError:  # pragma: no cover
    FastAPI = None  # type: ignore[assignment]


def create_app() -> Any:
    if FastAPI is None:
        raise RuntimeError("Install project dependencies to run the FastAPI app.")

    app = FastAPI(title="Crawlee RAG Ingestion Production Kit", version="0.1.0")

    @app.get("/healthz")
    def healthz() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/pages")
    def pages() -> dict[str, list[dict[str, str]]]:
        return {"pages": [page.__dict__ for page in load_pages()]}

    @app.get("/chunks")
    def chunks() -> dict[str, list[dict[str, object]]]:
        return {"chunks": [chunk.as_dict() for chunk in chunk_pages(load_pages())]}

    @app.get("/reports")
    def reports() -> dict[str, object]:
        pages = load_pages()
        chunks = chunk_pages(pages)
        return all_reports(pages, chunks)

    return app


app = create_app() if FastAPI is not None else None
