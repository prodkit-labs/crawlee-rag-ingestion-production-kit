from prodkit_rag_ingestion.chunking import chunk_pages
from prodkit_rag_ingestion.fixtures import load_pages
from prodkit_rag_ingestion.reports import cost_report, ingestion_success_report
from prodkit_rag_ingestion.retrieval import evaluate_retrieval


def test_reports_pass_for_local_fixtures() -> None:
    pages = load_pages()
    chunks = chunk_pages(pages)

    assert ingestion_success_report(pages, chunks)["passed"] is True
    assert evaluate_retrieval(chunks)["passed_count"] == 3
    assert cost_report(pages, chunks)["estimated_total_cost"] > 0
