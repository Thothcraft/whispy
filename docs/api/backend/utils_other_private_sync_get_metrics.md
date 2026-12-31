# `utils.other.private_sync_get_metrics`

<small>`utils/other/private_sync_get_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/private_sync_get_metrics.py)</small>

Count authenticated private-sync object GET attempts at the HTTP boundary.

**`OBJECT_GETS`** = `Counter('omi_private_sync_object_get_total', 'Authenticated HTTP attempts to read one object from the configured private`

**`_GCS_URL_PREFIXES`** = `('https://storage.googleapis.com/', 'https://storage.mtls.googleapis.com/')`


## class `Reader(StrEnum)`

- **`RECEIPT_READBACK`** = `'receipt_readback'`
- **`PLAYBACK_INVENTORY`** = `'playback_inventory'`
- **`PLAYBACK_MEDIA`** = `'playback_media'`
- **`ARCHIVE_RECONCILE`** = `'archive_reconcile'`
- **`BATCH_SOURCE`** = `'batch_source'`
- **`SYNC_RECOVERY`** = `'sync_recovery'`
- **`SPEAKER_EVIDENCE`** = `'speaker_evidence'`
- **`OTHER`** = `'other'`

## Functions

### `object_get_reader(reader: Reader) -> Iterator[None]`

`@contextmanager`

### `instrument_storage_session(session, bucket_name: str) -> None`

Observe prepared requests after auth without changing the SDK transport.
