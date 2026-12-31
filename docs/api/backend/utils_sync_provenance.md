# `utils.sync.provenance`

<small>`utils/sync/provenance.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/provenance.py)</small>

**`_CAPTURE_PROVENANCE_SLOP_SECONDS`** = `30 * 60`


## Functions

### `capture_matches_server_conversation(uid: str, conversation_id: Optional[str], filenames: List[str], client_device_id: Optional[str], *, snapshot_out: dict | None = None) -> bool`

Bind fresh classification to a server-created conversation time window.
