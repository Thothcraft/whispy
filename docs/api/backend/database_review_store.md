# `database.review_store`

<small>`database/review_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_store.py)</small>

Owner-scoped proposal queue and transactional daily attention accounting.

Three answers per UTC day, including Not sure. Merely viewing a card costs
nothing. The offered source snapshot pins speaker metadata across cooldowns.
Uncertain answers suppress an evidence fingerprint, never an entire identity.

**`DAILY_BUDGET`** = `3`

**`_CONTENT_FIELDS`** = `{'item', 'source', 'change', 'edits', 'before', 'memory_edit', 'memory_hygiene', 'summary', 'transcript_overlay'}`


## class `ReviewNotFound(ValueError)`

## class `ReviewConflict(ValueError)`

## class `ReviewStale(ReviewConflict)`

The offered question no longer applies; retrying cannot repair it.

## Functions

### `client()`

### `user(uid: str)`

### `safe_id(value: str) -> str`

### `fingerprint(value: Any) -> str`

### `user_request_authority(uid: str)`

`@contextmanager`

Only this authenticated owner's explicit mutation may bypass Review admission.

### `is_user_request(uid)`

### `require_enabled(uid: str | None = None) -> None`

### `enqueue_review_proposal(uid: str, item: ReviewItem | ReviewItemV2, *, evidence_version: str, source: dict | None = None, edit_key: str | None = None, dream_run_id: str | None = None, now: datetime | None = None) -> str`

Dream writer: same stable item_id + same evidence version is an idempotent enqueue.

Identity, spelling and agent proposals share this queue. New evidence_version explicitly
permits re-asking an uncertain answer. Resolved decisions remain terminal.

### `validate_records(uid: str, tx, expected_records: dict | None) -> None`

Fence the offered target/evidence snapshots in the edit's transaction.

### `dream_question_item_id(uid: str, kind: str, source_ref: str, quote: str) -> str`

Id ``dream_review_policy.ask`` writes for a spelling or same-person question.

### `proposal_record_is_dream_origin(uid: str, record: dict | None) -> bool`

True for a Dream question, including rows written before ``dream_origin`` existed.

Those rows still carry the id ``ask`` assigned. An ordinary question uses a
different id and has no marker.

### `proposal_is_dream_origin(uid: str, item_id: str) -> bool`

True when Dream enqueued this spelling or same-person question.

### `list_proposals(uid: str) -> list[dict]`

### `remaining_today(uid: str, now: datetime | None = None) -> int`

### `offer_item(uid: str, item: ReviewItem | ReviewItemV2, source: dict, version: str) -> bool`

Atomically publish a version, preserving unanswered/terminal receipts.

### `begin_answer(uid: str, item_id: str, answer_hash: str, now: datetime | None = None) -> dict`

Reserve one of three daily slots before invoking a shared resolution path.

An interrupted application remains fenced (409), rather than risking a
duplicate edit. A terminal identical request is an exact retry no-op.

### `finish_answer(uid: str, item_id: str, *, applied: bool, uncertain: bool, offered_version: str, stale: bool = False) -> ReviewAnswerReceipt`

### `release_failed_answer(uid: str, item_id: str) -> None`

Release only a known failure before application; uncertain outcomes stay fenced.

### `encode_doc(uid: str, data: dict) -> dict`

### `decode_doc(uid: str, data: dict | None) -> dict | None`

### `require_doc(uid: str, data: dict | None) -> dict`

## Internal functions

### `_json_default(value)`

### `_json_hook(value)`
