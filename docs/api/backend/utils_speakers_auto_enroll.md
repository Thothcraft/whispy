# `utils.speakers.auto_enroll`

<small>`utils/speakers/auto_enroll.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/auto_enroll.py)</small>

Bounded, encrypted vector-only enrollment from explicit speaker receipts.

No IO. The database layer owns consent, source/deletion fences and atomic writes.
Only newly measured, segment-bound Omi-v2 evidence can enter this pool.

**`POOL_FIELD`** = `'speaker_auto_enroll_pool'`

**`AUTHORITY_FIELD`** = `'speaker_auto_enroll_authority'`

**`REVOKED_FIELD`** = `'speaker_auto_enroll_revoked'`

**`MAX_PEOPLE`** = `400`

**`MODEL`** = `'wespeaker-voxceleb-resnet34-LM:v2'`

**`DIM`** = `256`

**`MAX_CONTRIBUTIONS`** = `5`

**`MAX_AGE_SECONDS`** = `90 * 86400`

**`HALF_LIFE_SECONDS`** = `30 * 86400`

**`MIN_SECONDS`** = `10.0`

**`MAX_DISTANCE`** = `0.35`

**`OWNER_DISTANCE`** = `0.5`


## Functions

### `enabled() -> bool`

### `retained(user: Mapping[str, Any]) -> bool`

### `audio_allowed(user: Mapping, embedding: Any, expected_privacy_version: Any) -> bool`

The verified-audio fallback enforces the same owner/retention authority.

### `owner_safe(embedding: Any, owner: Any) -> bool`

### `explicit_segments(conversation: Mapping, person_id: str) -> list`

### `unit(value: Any) -> Any`

### `pool_token(blob: Any) -> Any`

### `authority_after(owner: Mapping, pools: Mapping) -> dict`

### `cache_authority(uid: str, person: Mapping, context: Mapping) -> dict`

### `cached_authorized(person_id: str, cached: Mapping, context: Mapping, *, now: Any = None) -> bool`

### `binding(segment: Mapping[str, Any]) -> str`

### `evidence_bindings(segments: Any, keys: Mapping, placements: Mapping, measured: Mapping, prior: Mapping) -> dict`

### `accepted_bindings(bindings: Mapping, cache: Mapping, before: Mapping, prior: Mapping) -> dict`

Do not retroactively grant enrollment authority to an old measured cache.

### `decode_evidence(data: bytes | None) -> dict`

Read only bounded, model-stamped evidence; old unbound caches abstain.

### `candidate(conversation: Mapping, person_id: str, requested: Any, evidence: Mapping, owner: Any) -> Any`

One explicit acoustic voice, disjoint measured speech and owner exclusion.

### `seal(uid: str, person_id: str, entries: list) -> str`

### `open_pool(uid: str, person_id: str, blob: Any) -> list`

### `active(entries: list, now: float) -> list`

### `vector(entries: list, now: float, owner: Any) -> Any`

### `refresh(entries: list, contribution: dict, now: float) -> Any`

### `retract(uid: str, pid: str, blob: Any, conversations: Any, segments: Any = None) -> dict`

### `legacy_voiceprint(person: Mapping) -> Any`

### `usable(uid: str, person: Mapping, allowed: Any) -> Any`

## Internal functions

### `_aad(uid: str, person_id: str) -> bytes`

### `_open_pool(uid: str, person_id: str, blob: Any) -> list | None`
