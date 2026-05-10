from fastapi.testclient import TestClient

from prodkit_rag_ingestion.app import create_app


def test_fastapi_reports_path() -> None:
    client = TestClient(create_app())

    assert client.get("/healthz").json() == {"status": "ok"}
    assert client.get("/pages").json()["pages"][0]["page_id"] == "web-policy"
    assert client.get("/chunks").json()["chunks"][0]["metadata"]["chunker"] == "word-window"
    report = client.get("/reports").json()
    assert report["ingestion"]["passed"] is True
    assert report["retrieval"]["passed_count"] == 3
