# `database.audio_chunk_metadata`

<small>`database/audio_chunk_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/audio_chunk_metadata.py)</small>

Shared metadata parser for prefix listings and exact uploaded objects.

**`PRIVATE_CLOUD_EXTENSIONS`** = `['.batch.enc', '.batch.bin', '.opus.enc', '.opus', '.enc', '.bin']`


## Functions

### `audio_chunk_entry(blob: Any, *, source_identity: bool, primary_bucket: str) -> Optional[Dict[str, Any]]`

One shared parser for listings and exact-path metadata reads.
