# `utils.sync.staging_custody`

<small>`utils/sync/staging_custody.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/staging_custody.py)</small>

Legacy staging cleanup requires a completed ledger and surviving originals.

The receipt is stored alongside the content-ledger success result. Old jobs with
no receipt retain their staging; neither a terminal failure nor time alone is
permission to destroy the last server copy. Privacy erasure uses its own purge.

## class `OriginalCustody(TypedDict)`

- **`path`** = `str`
- **`archive`** = `str`
- **`sha256`** = `str`

## class `StagedCustody(TypedDict)`

- **`path`** = `str`
- **`md5`** = `str`

## class `StagingCustodyReceipt(TypedDict)`

- **`version`** = `int`
- **`originals`** = `list[OriginalCustody]`
- **`staging`** = `list[StagedCustody]`

## Functions

### `make_staging_custody_receipt(uid: str, raw_paths: Sequence[str], archive_paths: Sequence[str]) -> StagingCustodyReceipt | None`

Bind every source byte to an archive; generated segments are derivatives.

This runs before local cleanup and before the completion ledger commit.
Archive paths contain the plaintext SHA-256 minted by archive_capture_bytes.
Cleanup rechecks those archive objects before deleting generation-pinned
staging, and compares staging MD5 to these original local bytes.

### `add_staging_derivatives(uid: str, receipt: StagingCustodyReceipt | None, segment_paths: Iterable[str]) -> StagingCustodyReceipt | None`

### `cleanup_sync_staging(paths: Sequence[str], *, uid: str | None = None, content_id: str | None = None, job_id: str | None = None) -> int`

Fail closed on missing receipts, storage/ledger errors, or held ranges.

## Internal functions

### `_digests(path: str) -> tuple[str, str]`
