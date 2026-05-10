from prodkit_rag_ingestion.chunking import chunk_page
from prodkit_rag_ingestion.models import PageFixture


def test_chunk_page_keeps_metadata() -> None:
    chunks = chunk_page(
        PageFixture(
            page_id="demo",
            url="https://example.com/demo",
            title="Demo",
            body="one two three four five six",
        ),
        max_words=3,
    )

    assert len(chunks) == 2
    assert chunks[0].chunk_id == "demo-1"
    assert chunks[0].metadata["chunker"] == "word-window"
