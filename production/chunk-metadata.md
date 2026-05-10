# Chunk Metadata

Chunks should preserve source URL, page title, ordinal, token estimate, source
type, chunker name, and chunker version.

Stable metadata makes regenerated chunks easier to compare and debug.

The local FastAPI app exposes generated chunks at `GET /chunks` so metadata can
be inspected without reading fixture files directly.
