# Deployment

Start local:

```bash
uvicorn prodkit_rag_ingestion.app:app --reload
```

Before remote deployment:

- replace local fixtures with reviewed crawl inputs
- keep chunk metadata stable
- store reports as build artifacts
- run retrieval fixtures after each ingestion change
- run tests and the public boundary scan
