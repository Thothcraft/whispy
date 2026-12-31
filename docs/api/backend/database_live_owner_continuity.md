# `database.live_owner_continuity`

<small>`database/live_owner_continuity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/live_owner_continuity.py)</small>

Short-lived owner-encrypted acoustic handoff, never a speaker-id handoff.

Redis supplies TTL and atomic per-device generation fencing. Payloads use the
same authenticated per-user framing as the private speaker-embedding cache.

**`GAP_SECONDS`** = `120`

**`MAX_PAYLOAD_BYTES`** = `16384`


## Functions

### `begin(uid: str, device: str, token: str) -> tuple[Optional[dict[str, Any]], str]`

Consume at most one donor; a newer socket fences every older writer.

### `donor_authority(uid: str, conversation: str) -> Optional[dict]`

Read durable receipt authority, failing closed on missing/ineligible donors.

### `authority_snapshot(uid: str, conversations: tuple[str, ...], *, firestore_client: Any = None) -> dict[str, Optional[dict]]`

Read receiving, acoustic donor and rollover donor at one transaction read time.

Separate awaited reads can each be current while their combination has
never been authoritative. Only projected receipt/privacy fields are read;
no transcript or user evidence is written by this transaction.

### `publish(uid: str, device: str, token: str, payload: Optional[dict[str, Any]], revision: int) -> None`

CAS publication/withdrawal; late completion from an old socket loses.

## Internal functions

### `_client() -> Any`

`@lru_cache(maxsize=1)`

### `_keys(uid: str, device: str) -> tuple[str, str]`
