# `OCREmbeddingService.swift`

<small>`Rewind/Services/OCREmbeddingService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Services/OCREmbeddingService.swift)</small>

## actor `OCREmbeddingService`

Actor-based service for embedding screenshot OCR text using Gemini embeddings
and performing disk-based vector search (no in-memory index).
Embeds per-screenshot concatenated OCR text with app context prefix.
Uses batched embedding with a 60-second flush window. The lossless sync rollout compacts
completed five-minute (app, window) buckets and embeds only their longest OCR row.

### `reset()`

Drop all owner-bound queued state. Called at the account-transition
boundary: queued items carry the previous owner's DB rowids and OCR
text, and flushing them after the pool retargets would write the
previous owner's embeddings into the next owner's database.

### `flushPendingEmbeddings()`

Explicitly flush all pending screenshots, cancelling any timer that owns
the same queue first.

## enum `BackfillOutcome : Sendable, Equatable`

### `backfillIfNeeded()`
