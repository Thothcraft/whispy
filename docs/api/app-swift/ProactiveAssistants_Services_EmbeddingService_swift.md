# `EmbeddingService.swift`

<small>`ProactiveAssistants/Services/EmbeddingService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/EmbeddingService.swift)</small>

## enum `TaskEmbeddingSource : String, Sendable`

Which table an embedding-index entry came from. `action_items` and
`staged_tasks` are separate SQLite tables whose autoincrement rowids both
start at 1, so a raw-`Int64`-keyed index silently collides low ids across the
two tables. Carrying the source makes the key unique and lets search results
be resolved against the correct table deterministically.

## struct `TaskEmbeddingKey : Hashable, Sendable`

Composite key for the in-memory task-embedding index (source + row id).

## actor `EmbeddingService`

Actor-based service for embeddings using Gemini (3072-dim)

### `embed(text: String, taskType: String? = nil, authorization: RuntimeOwnerAuthorizationSnapshot)`

Generate embedding for a single text using Gemini (3072-dim)
- Parameters:
- text: Text to embed
- taskType: Optional Gemini task type (e.g. "RETRIEVAL_DOCUMENT", "RETRIEVAL_QUERY")

### `embedBatch(texts: [String], taskType: String? = nil, authorization: RuntimeOwnerAuthorizationSnapshot)`

Batch embed multiple texts using Gemini (3072-dim, up to 100 per call)
- Parameters:
- texts: Texts to embed
- taskType: Optional Gemini task type (e.g. "RETRIEVAL_DOCUMENT", "RETRIEVAL_QUERY")

### `loadIndex()`

Load embeddings from SQLite into memory (action_items + staged_tasks, capped)

### `addToIndex(source: TaskEmbeddingSource, id: Int64, embedding: [Float])`

Add a single embedding to the in-memory index (respects maxIndexSize).
`source` disambiguates action_items vs staged_tasks so colliding rowids do
not overwrite each other.

### `removeFromIndex(source: TaskEmbeddingSource, id: Int64)`

Remove an entry from the index

### `searchSimilar(query: [Float], topK: Int = 10)`

Search for similar items using cosine similarity via Accelerate/vDSP.
Each result carries its `source` so the caller resolves it against the
correct table (action_items vs staged_tasks) instead of guessing.

### `backfillIfNeeded()`

Batch-embed all tasks missing embeddings (action_items + staged_tasks)

### `floatsToData(_ floats: [Float])`

Convert [Float] to Data (for SQLite BLOB storage)

### `dataToFloats(_ data: Data)`

Convert Data (BLOB) back to [Float] (expects 3072-dim Gemini embeddings)

## enum `EmbeddingError : LocalizedError`
