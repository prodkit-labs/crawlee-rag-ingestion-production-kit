from fastapi.testclient import TestClient

from prodkit_rag_ingestion.app import create_app


def test_fastapi_reports_path() -> None:
    client = TestClient(create_app())

    assert client.get("/healthz").json() == {"status": "ok"}
    report = client.get("/reports").json()
    assert report["ingestion"]["passed"] is True
    assert report["retrieval"]["passed_count"] == 3
