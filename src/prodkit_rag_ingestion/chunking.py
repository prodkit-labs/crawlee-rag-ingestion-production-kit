from __future__ import annotations

from .models import Chunk, PageFixture


def estimate_tokens(text: str) -> int:
    return max(1, (len(text.split()) * 4 + 2) // 3)


def chunk_page(page: PageFixture, *, max_words: int = 42) -> list[Chunk]:
    words = page.body.split()
    chunks: list[Chunk] = []
    for index in range(0, len(words), max_words):
        ordinal = index // max_words + 1
        text = " ".join(words[index : index + max_words])
        chunks.append(
            Chunk(
                chunk_id=f"{page.page_id}-{ordinal}",
                page_id=page.page_id,
                url=page.url,
                title=page.title,
                ordinal=ordinal,
                text=text,
                token_estimate=estimate_tokens(text),
                metadata={
                    "source": "local-fixture",
                    "chunker": "word-window",
                    "version": "1",
                },
            )
        )
    return chunks


def chunk_pages(pages: list[PageFixture], *, max_words: int = 42) -> list[Chunk]:
    chunks: list[Chunk] = []
    for page in pages:
        chunks.extend(chunk_page(page, max_words=max_words))
    return chunks
