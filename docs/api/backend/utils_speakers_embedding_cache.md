# `utils.speakers.embedding_cache`

<small>`utils/speakers/embedding_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/embedding_cache.py)</small>

Bounded process-local clip cache, shared by sync and async extraction paths.

No audio is retained. Endpoint + model id isolates embedding spaces. Entries are
copies so centroid callers cannot mutate another pass's embedding. Failures and
invalid vectors never enter the bank; TTL also bounds model redeploy staleness.

**`MODEL_ID`** = `'wespeaker-resnet34:v2'`

**`MAX_ENTRIES`** = `2048`

**`TTL_SECONDS`** = `1800`


## Functions

### `key(audio: bytes, model_id: str) -> str`

### `get(cache_key: str) -> np.ndarray | None`

### `put(cache_key: str, embedding: np.ndarray) -> None`
