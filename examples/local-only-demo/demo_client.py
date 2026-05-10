from __future__ import annotations

import json

from prodkit_rag_ingestion.chunking import chunk_pages
from prodkit_rag_ingestion.fixtures import load_pages
from prodkit_rag_ingestion.reports import all_reports


def main() -> None:
    pages = load_pages()
    chunks = chunk_pages(pages)
    print(json.dumps(all_reports(pages, chunks), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
