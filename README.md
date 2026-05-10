# Crawlee RAG Ingestion Production Kit

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-RAG%20ingestion-009688)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

A local-first web-to-RAG ingestion quality kit for turning crawled pages into
auditable chunks, retrieval fixtures, success reports, and cost reports.

Most crawling examples stop at extracted HTML or Markdown. This repo focuses on
the handoff after extraction: deterministic chunks, metadata that survives
debugging, retrieval checks, and transparent cost estimates before scaling.

Ships today:

- Local page fixtures instead of live crawling
- Deterministic word-window chunking
- Chunk metadata with source URL, title, ordinal, token estimate, and version
- Retrieval fixture evaluation for known queries
- Ingestion success report
- Cost report with page and chunk estimates
- FastAPI health and reports endpoints
- Local-only demo, tests, CI, package metadata, trust docs, production docs, and
  public boundary scan

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pytest
python examples/local-only-demo/demo_client.py
```

Run the FastAPI app:

```bash
uvicorn prodkit_rag_ingestion.app:app --reload
```

Read reports:

```bash
curl -s http://127.0.0.1:8000/reports
```

Inspect pages and chunks:

```bash
curl -s http://127.0.0.1:8000/pages
curl -s http://127.0.0.1:8000/chunks
```

Generate fixtures:

```bash
python scripts/generate_reports.py
```

Run the public boundary scan:

```bash
python scripts/scan_public_boundary.py
```

## Output Files

- `examples/fixtures/chunks.jsonl`
- `examples/fixtures/ingestion-success-report.json`
- `examples/fixtures/retrieval-report.json`
- `examples/fixtures/cost-report.json`

## What This Is Not

This is not a hosted crawler, a live scraping service, or a vector database.
It is a local reference kit for testing the quality of web-to-RAG ingestion
before connecting live crawling and indexing systems.

## Production Guides

- [Production docs map](production/README.md)
- [Chunk metadata](production/chunk-metadata.md)
- [Retrieval fixtures](production/retrieval-fixtures.md)
- [Success reports](production/success-reports.md)
- [Cost controls](production/cost-controls.md)
- [Deployment](production/deployment.md)
- [Observability](production/observability.md)
- [Troubleshooting](production/troubleshooting.md)

## License

MIT
