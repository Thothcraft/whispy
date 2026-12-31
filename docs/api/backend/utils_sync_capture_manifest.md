# `utils.sync.capture_manifest`

<small>`utils/sync/capture_manifest.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/capture_manifest.py)</small>

Short-lived server-signed manifests binding fresh sync bytes to a conversation.

**`MANIFEST_TTL_SECONDS`** = `15 * 60`

**`MANIFEST_CLAIM_TTL_SECONDS`** = `6 * 60 * 60`


## Functions

### `validate_file_claims(raw_claims: Iterable[dict[str, Any]]) -> list[dict[str, str]]`

### `issue_capture_manifest(uid: str, client_device_id: str, conversation_id: str, file_claims: Iterable[dict[str, Any]], *, now: Optional[int] = None) -> str`

### `claim_conversation_manifest(uid: str, conversation_id: str, file_claims: Iterable[dict[str, Any]]) -> bool`

Allow one immutable fresh content set per server conversation.

### `verify_capture_manifest(token: Optional[str], uid: str, client_device_id: Optional[str], conversation_id: Optional[str], filenames: Iterable[str], *, now: Optional[int] = None) -> Optional[list[dict[str, str]]]`

### `manifest_claims_match_paths(claims: list[dict[str, str]], paths: Iterable[str]) -> bool`

## Internal functions

### `_secret() -> bytes`
