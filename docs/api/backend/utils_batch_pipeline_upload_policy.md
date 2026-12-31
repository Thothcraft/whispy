# `utils.batch_pipeline.upload_policy`

<small>`utils/batch_pipeline/upload_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/upload_policy.py)</small>

Bound upload retries and retain deletion references beyond possible cloud IO.

**`UPLOAD_CHUNK_BYTES`** = `8 * 1024 * 1024`

**`UPLOAD_TIMEOUT`** = `(10, 120)`

**`UPLOAD_RETRY_SECONDS`** = `120`

**`UPLOAD_STREAM_SECONDS`** = `15 * 60`

**`UPLOAD_PENDING_SECONDS`** = `30 * 60`


## class `UploadStream(BytesIO)`

### `__init__(self, body: bytes)`

### `read(self, size: int | None = -1) -> bytes`
