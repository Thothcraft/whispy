# `utils.memory.legacy_backfill`

<small>`utils/memory/legacy_backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/legacy_backfill.py)</small>

NON-DESTRUCTIVE legacy → canonical processing backfill (WS-C).

Safety contract (locked directive):
- **COPY only** — reads legacy ``users/{uid}/memories`` via ``get_non_filtered_memories``
  (read-only); applies the same active-row filter as ``get_memories`` in-process. Writes canonical
  ``memory_items`` via ``apply_long_term_patch_firestore``. Legacy rows are **never** deleted,
  updated, or invalidated by this module.
- **Idempotent (Q4)** — deterministic canonical ``memory_id`` per legacy row (hash of uid + legacy id).
- **Resumable** — per-user checkpoint on ``memory_state/apply_control`` (``legacy_backfill_*`` fields).
- **Dry-run** — reports intended writes without touching canonical or legacy stores.
- **Count-verified** — reconciles active legacy source count vs canonical submission ids.

Admin-only: invoke explicitly per uid; no cron, no auto-run.

**`DEFAULT_BATCH_SIZE`** = `50`

**`LEGACY_SCAN_PAGE_SIZE`** = `500`

**`WRITABLE_LEGACY_BACKFILL_BUCKETS`** = `{LegacyBackfillBucket.reviewed_long_term, LegacyBackfillBucket.manual_required_promotion}`

**`_DOWNLOADS_PATTERN`** = `re.compile('(?:\\blocal downloads include\\b|\\bdownloads include\\b|~/downloads\\b|/downloads/)', re.I)`

**`_FOCUS_PATTERN`** = `re.compile('^\\s*focused on\\b', re.I)`

**`_GAUNTLET_MARKER_PATTERN`** = `re.compile('\\bgauntlet\\s+recall\\s+page\\b|\\bgauntlet\\s+marker\\s*:\\s*gauntlet[-_][a-z0-9]|\\bmarker\\s+gauntlet[-_`

**`_RAW_EMAIL_PATTERN`** = `re.compile('^\\s*email from\\b', re.I)`

**`_ATTENTION_TELEMETRY_PATTERN`** = `re.compile('^\\s*distracted on\\b', re.I)`

**`_FILE_INVENTORY_PATTERN`** = `re.compile('\\b\\d[\\d,]*\\s+local files indexed\\b', re.I)`

**`_LOCAL_PROJECT_DISCOVERY_PATTERN`** = `re.compile('\\bworks on a local project named\\b', re.I)`

**`_IMPERATIVE_PATTERN`** = `re.compile('^\\s*(address|review|persist|seed|run|make|add|fix|check|confirm|use|build|deploy|merge|push)\\b', re.I)`

**`_SENSITIVE_PATTERN`** = `re.compile('\\b(api[-_ ]?key|secret|token|password|credential|private key|access key|bearer|oauth|session cookie)\\b', r`

**`_PROFILE_PATTERN`** = `re.compile('\\b(user|david|david zhang|the user)\\b.*\\b(prefers|uses|wants|does not want|avoids|follows|works|is|has|op`


## class `LegacyBackfillBucket(str, Enum)`

- **`reviewed_long_term`** = `'reviewed_long_term'`
- **`manual_required_promotion`** = `'manual_required_promotion'`
- **`profile_required_promotion`** = `'profile_required_promotion'`
- **`archive_review`** = `'archive_review'`
- **`hold_noise`** = `'hold_noise'`
- **`hold_sensitive`** = `'hold_sensitive'`

## class `LegacyBackfillRemediationAction(str, Enum)`

Read-only recommendation for a pre-admission legacy backfill item.

- **`archive`** = `'archive'`
- **`keep`** = `'keep'`
- **`review`** = `'review'`

## class `BackfillReport`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`dry_run`** = `bool`
- **`source_count`** = `int`
- **`intended_count`** = `int`
- **`written_count`** = `int`
- **`skipped_already_present`** = `int`
- **`skipped_both_store_duplicate`** = `int`
- **`skipped_semantic_duplicate`** = `int`
- **`destination_count`** = `int`
- **`verified`** = `bool`
- **`discrepancy`** = `Optional[str]`
- **`resumed_from_index`** = `int`
- **`completed`** = `bool`
- **`legacy_rows_touched`** = `int`
- **`vector_sync_failures`** = `int`
- **`keyword_sync_failures`** = `int`
- **`kg_extraction_failures`** = `int`
- **`errors`** = `List[str]`
- **`selected_bucket`** = `Optional[str]`
- **`bucket_counts`** = `Dict[str, int]`
- **`bucket_samples`** = `BucketSampleMap`
- **`skipped_bucket_not_selected`** = `int`
- **`skipped_bucket_not_writable`** = `int`
- **`skipped_non_admissible`** = `int`
- **`admissible_count`** = `int`

## class `LegacyBackfillRowResult`

Decorators: `dataclass(frozen=True)`

- **`control`** = `MemoryControlState`
- **`written`** = `bool`
- **`skip_reason`** = `Optional[str]`
- **`vector_sync_failed`** = `bool`
- **`keyword_sync_succeeded`** = `bool`
- **`kg_extraction_failed`** = `bool`

## class `LegacyBackfillRemediationEntry`

A content-free cleanup recommendation for an existing canonical item.

Decorators: `dataclass(frozen=True)`

- **`memory_id`** = `str`
- **`action`** = `LegacyBackfillRemediationAction`
- **`reason`** = `str`
- **`bucket`** = `Optional[str]`
- **`user_asserted`** = `bool`
- **`captured_at`** = `datetime`
- **`evidence_count`** = `int`
- **`content_hash`** = `Optional[str]`

## class `LegacyBackfillRemediationPlan`

Read-only plan for canonical rows written by the historical backfill.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`candidate_count`** = `int`
- **`action_counts`** = `Dict[str, int]`
- **`samples`** = `Dict[str, List[LegacyBackfillRemediationEntry]]`

## class `LegacyBackfillRemediationApplyReport`

Result of the deliberately narrow legacy-backfill archive transition.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`dry_run`** = `bool`
- **`expected_archive_count`** = `Optional[int]`
- **`candidate_count`** = `int`
- **`archived_count`** = `int`
- **`idempotent_count`** = `int`
- **`vector_sync_failures`** = `int`
- **`keyword_sync_failures`** = `int`
- **`kg_invalidation_failures`** = `int`
- **`errors`** = `List[str]`

## class `LegacyBackfillRemediationArchiveResult`

Named result for one durable archive transition and its derived repairs.

Decorators: `dataclass(frozen=True)`

- **`control`** = `MemoryControlState`
- **`archived`** = `bool`
- **`idempotent`** = `bool`
- **`vector_sync_failed`** = `bool`
- **`keyword_sync_failed`** = `bool`
- **`kg_invalidation_failed`** = `bool`

## Functions

### `row_content(row: LegacyRow) -> str`

Public content accessor for inventory/orchestrators (no new behavior).

### `legacy_backfill_memory_id(*, uid: str, legacy_memory_id: str) -> str`

Q4 hash-derived neutral canonical id for one legacy row.

### `legacy_backfill_idempotency_key(*, uid: str, legacy_memory_id: str) -> str`

### `legacy_source_fingerprint(legacy_rows: Sequence[LegacyRow]) -> str`

### `live_extraction_memory_id_for_legacy_row(*, uid: str, legacy_row: LegacyRow) -> Optional[str]`

Canonical id used by live extraction for the same conversation content, if derivable.

### `semantic_materialization_key(*, uid: str, legacy_row: LegacyRow) -> Optional[str]`

In-run dedup key: live extraction id when derivable, else normalized (source_id, content).

### `both_store_canonical_duplicate_exists(*, uid: str, legacy_row: LegacyRow, db_client: Any) -> bool`

True when a live canonical write already materialized this legacy row under a different id.

### `is_active_legacy_row(row: LegacyRow) -> bool`

Mirror ``get_memories`` default semantics: active, non-user-rejected rows only.

### `legacy_backfill_noise_reason(content: str) -> Optional[str]`

Return a stable reason when historical content must never enter admission.

These are source artifacts or test/attention telemetry, not candidate facts.
Keep this deterministic and conservative: ambiguous content belongs in review,
never in this denylist.

### `classify_legacy_backfill_bucket(row: LegacyRow) -> LegacyBackfillBucket`

Route a legacy memory into the safest first-pass migration bucket.

### `is_legacy_backfill_admissible(row: LegacyRow) -> bool`

Whether a legacy row may enter hidden canonical admission staging.

### `classify_legacy_backfill_remediation(item: MemoryItem) -> LegacyBackfillRemediationEntry`

Classify an existing backfilled canonical item without mutating it.

Manual assertions and explicitly reviewed historical rows are preserved.
Known source artifacts are recommended for Archive, while all ambiguous
historical profile rows remain review-only. This deliberately avoids an LLM
decision so a plan is deterministic and auditable before any future apply run.

### `build_legacy_backfill_remediation_plan(uid: str, *, db_client: Any = None, sample_size: int = 5) -> LegacyBackfillRemediationPlan`

Build a metadata-only, read-only remediation plan for historical imports.

The plan intentionally scopes itself to active canonical rows with explicit
``legacy_backfill`` provenance. Unattributed historical rows are excluded
until a separate lineage audit can explain their ingress.

### `apply_legacy_backfill_remediation_archives(uid: str, *, expected_archive_count: Optional[int] = None, dry_run: bool = True, run_id: Optional[str] = None, operator_context: Optional[str] = None, db_client: Any = None) -> LegacyBackfillRemediationApplyReport`

Archive only the deterministic planner's legacy-backfill noise recommendations.

This is intentionally a count-locked, per-account operator action. It never
deletes memory content or touches ambiguous, sensitive, manually asserted, or
unattributed rows. Actual transitions use ``apply_long_term_patch_firestore``.

### `bucket_counts_and_samples(rows: Sequence[LegacyRow], *, sample_size: int = 5) -> tuple[Dict[str, int], BucketSampleMap]`

Public inventory helper; wraps the internal classifier tally.

### `fetch_active_legacy_memories(uid: str, *, db_client: Any, get_non_filtered_memories_fn: LegacyReader, scan_page_size: int = LEGACY_SCAN_PAGE_SIZE) -> List[LegacyRow]`

Public read-only active legacy scan for inventory/orchestrators.

### `reconcile_backfill_counts(uid: str, legacy_rows: Sequence[LegacyRow], *, db_client: Any = None) -> tuple[int, int, bool, Optional[str]]`

Return (source_count, destination_count, verified, discrepancy).

### `backfill_user_bucketed(uid: str, *, bucket: LegacyBackfillBucket | str | None = None, dry_run: bool = True, operator_context: Optional[str] = None, db_client: Any = None, get_non_filtered_memories_fn: LegacyReader = get_non_filtered_memories, run_id: Optional[str] = None) -> BackfillReport`

Bucket legacy rows and optionally apply one reviewed bucket.

``bucket=None`` is inventory-only. Real writes must name one bucket, and only
buckets in ``WRITABLE_LEGACY_BACKFILL_BUCKETS`` are accepted.

### `backfill_user(uid: str, *, dry_run: bool = False, batch_size: int = DEFAULT_BATCH_SIZE, resume: bool = True, max_rows: Optional[int] = None, continue_on_error: bool = False, stop_requested: Optional[Callable[[], bool]] = None, operator_context: Optional[str] = None, db_client: Any = None, get_non_filtered_memories_fn: LegacyReader = get_non_filtered_memories, run_id: Optional[str] = None) -> BackfillReport`

Stage active legacy memories as canonical admission candidates.

**Does not modify or delete legacy data** — read-only on ``database.memories``.
This is an explicit, bounded, per-UID repair tool; it never discovers users.

## Internal functions

### `_empty_str_list() -> List[str]`

### `_empty_bucket_counts() -> Dict[str, int]`

### `_empty_bucket_samples() -> BucketSampleMap`

### `_snapshot_payload(snapshot: Any) -> Payload`

### `_row_str(row: LegacyRow, key: str, default: str = '') -> str`

### `_row_content(row: LegacyRow) -> str`

### `_legacy_source_attribution(payload: Payload, *, unresolved_attribution: str) -> Payload`

Preserve a structured legacy subject without inventing a primary-user subject.

### `_load_canonical_item(uid: str, memory_id: str, *, db_client: Any) -> Optional[MemoryItem]`

### `_is_active_processed_canonical_item(item: MemoryItem) -> bool`

### `_is_active_processed_backfill_destination(item: MemoryItem) -> bool`

### `_is_active_backfill_destination(item: MemoryItem) -> bool`

### `_coerce_aware_utc(value: datetime) -> datetime`

### `_coerce_optional_legacy_datetime(value: Any) -> Optional[datetime]`

### `_is_legacy_backfill_item(item: MemoryItem) -> bool`

### `_archive_remediation_candidates(uid: str, *, db_client: Any) -> List[MemoryItem]`

Return only active, explicitly attributed rows the deterministic planner archives.

### `_archive_legacy_backfill_item_via_apply(*, uid: str, item: MemoryItem, control: MemoryControlState, run_id: str, db_client: Any) -> LegacyBackfillRemediationArchiveResult`

Archive one planner-approved item through the canonical apply ledger.

The expected revision and content hash turn concurrent edits into a safe failure
rather than archiving an item whose classification may no longer be valid.

### `_legacy_bucket_sample(row: LegacyRow, *, bucket: LegacyBackfillBucket) -> Payload`

### `_bucket_counts_and_samples(rows: Sequence[LegacyRow], *, sample_size: int = 5) -> tuple[Dict[str, int], BucketSampleMap]`

### `_fetch_active_legacy_memories(uid: str, *, db_client: Any, get_non_filtered_memories_fn: LegacyReader, scan_page_size: int = LEGACY_SCAN_PAGE_SIZE) -> List[LegacyRow]`

Read-only raw-page scan; active filtering never mutates legacy rows.

### `_read_control_state(uid: str, *, db_client: Any, create_if_missing: bool = True) -> MemoryControlState`

### `_persist_control_state(control: MemoryControlState, *, db_client: Any) -> None`

### `_legacy_evidence_id(*, uid: str, legacy_memory_id: str, index: int) -> str`

### `_build_backfill_evidence(*, uid: str, legacy_row: LegacyRow, index: int) -> MemoryEvidence`

### `_persist_evidence(uid: str, evidence: MemoryEvidence, *, db_client: Any) -> None`

### `_new_backfill_operation(*, uid: str, legacy_row: LegacyRow, canonical_memory_id: str, control: MemoryControlState, evidence_ids: List[str], logical_payload: Payload, bucket: Optional[LegacyBackfillBucket] = None) -> MemoryOperation`

### `_upgrade_pending_admission_candidate(*, uid: str, item: MemoryItem, bucket: LegacyBackfillBucket, control: MemoryControlState, run_id: str, db_client: Any) -> LegacyBackfillRowResult`

### `_apply_one_legacy_row(*, uid: str, legacy_row: LegacyRow, index: int, control: MemoryControlState, run_id: str, db_client: Any, bucket: Optional[LegacyBackfillBucket] = None) -> LegacyBackfillRowResult`

Write one canonical item. Returns control, write status, and side-effect status.

### `_legacy_row_has_canonical_destination(*, uid: str, legacy_row: LegacyRow, items_by_id: Dict[str, MemoryItem]) -> bool`

### `_count_destination_backfill_items(uid: str, legacy_rows: Sequence[LegacyRow], *, db_client: Any) -> int`

### `_coerce_legacy_backfill_bucket(value: LegacyBackfillBucket | str | None) -> Optional[LegacyBackfillBucket]`
