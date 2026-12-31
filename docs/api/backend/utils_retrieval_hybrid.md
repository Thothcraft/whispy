# `utils.retrieval.hybrid`

<small>`utils/retrieval/hybrid.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/hybrid.py)</small>

Hybrid retrieval helpers — fuse semantic (vector) ranking with keyword (BM25) ranking.

Pure vector search misses exact-keyword queries ("phone number", a specific name,
an acronym) where the literal token matters more than semantic similarity. We rerank
the over-fetched vector candidates with BM25 over their text and fuse the two rankings
with Reciprocal Rank Fusion (RRF). This is the mem0-V3 / Graphiti pattern and needs no
extra dependency or index — BM25 runs in-memory over the small candidate set.

**`_TOKEN_RE`** = `re.compile('[a-z0-9]+')`


## Functions

### `bm25_scores(query: str, docs: List[str], k1: float = 1.5, b: float = 0.75) -> List[float]`

Classic Okapi BM25 score of `query` against each doc in `docs` (same order).

### `rrf_rerank(query: str, candidates: List[Dict[str, Any]], limit: int, k: int = 60) -> List[Dict[str, Any]]`

Rerank vector candidates by fusing their vector rank with a BM25 keyword rank.

`candidates` must be ordered best-first by vector relevance and each must carry a
'content' key. Returns a new list (copies), best-first, truncated to `limit`, each
annotated with '_hybrid_score' and '_bm25'.

## Internal functions

### `_tokenize(text: str) -> List[str]`
