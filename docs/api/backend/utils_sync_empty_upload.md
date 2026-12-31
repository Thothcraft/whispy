# `utils.sync.empty_upload`

<small>`utils/sync/empty_upload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/empty_upload.py)</small>

Empty framed WALs have no audio payload; byte size alone never proves silence.

## class `EmptySyncUpload(Exception)`

No audio payload to admit; the route returns an empty success receipt.

## Functions

### `empty_framed_clip(stream: BinaryIO) -> bool`

### `prepare_sync_uploads(files: list[UploadFile], uid: str) -> list[UploadFile]`

### `nonempty_manifest_claims(claims: list[dict[str, str]] | None, filenames: Iterable[str]) -> list[dict[str, str]] | None`
