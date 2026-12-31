# `database.speaker_learning_jobs`

<small>`database/speaker_learning_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_learning_jobs.py)</small>

Bounded durable ledger for manual speaker-teaching jobs.

One document per conversation at ``users/{uid}/speaker_learning_jobs/{conversation_id}``
holds a bounded map of jobs; every read is a direct document get — no queries,
no index changes. A job is committed atomically with the label that authorizes
it (assignment transaction) or at first explicit deferral (``ensure_job``), is
claimed under a short lease by the coordinator, and finishes against the same
publication fences the extractors already use. Deterministic job ids make
duplicate delivery a no-op; expired leases are reclaimed by the next trigger.

**`MAX_JOBS`** = `32`

**`MAX_SEGMENT_IDS`** = `200`

**`MAX_LEDGER_BYTES`** = `256 * 1024`

**`MAX_ATTEMPTS`** = `5`

**`JOB_LIFETIME`** = `timedelta(days=7)`

**`LEASE_DURATION`** = `timedelta(minutes=2)`

**`RETRY_DELAYS`** = `(30, 120, 600, 3600)`

**`RETRYABLE_OUTCOMES`** = `frozenset({'no_audio', 'no_chunks', 'uncovered_audio', 'transcription_failed', 'embedding_failed', 'transient_failure', `

**`JOB_EVENTS_KEY`** = `'_speaker_learning_job_events'`

**`JOB_QUEUED_KEY`** = `'_speaker_learning_queued'`

**`_TERMINAL_OUTCOMES`** = `frozenset({'stored', 'exhausted', 'superseded', 'deleted', 'locked', 'discarded', 'disabled', 'capacity_exhausted', 'seg`

**`_KNOWN_OUTCOMES`** = `RETRYABLE_OUTCOMES | _TERMINAL_OUTCOMES`

**`_NORMALIZED_OUTCOMES`** = `{'missing': 'deleted', 'person_missing': 'deleted', 'conversation_missing': 'deleted', 'stale_assignment': 'superseded',`

**`_PUBLIC_TERMINAL_STATES`** = `{'disabled': 'disabled', 'insufficient_speech': 'needs_more_speech'}`


## Functions

### `extract_learning_receipt_markers(receipt: dict, current: dict) -> None`

Move the assignment transaction's transient job markers onto the in-memory result.

### `get_firestore_client() -> Any`

### `run_transactional(client: Any, fn: Callable[..., Any], **kwargs: Any) -> Any`

### `jobs_ref(user_ref: Any, conversation_id: str) -> Any`

### `ensure_job(uid: str, conversation_id: str, *, person_id: Optional[str], segment_ids: list, card_generation: Optional[int] = None, now: Optional[datetime] = None, firestore_client: Any = None, sample_rate: Optional[int] = None) -> Optional[str]`

Persist the deferred job if its authorization still holds; return its id or None.

### `claim_next_job(uid: str, conversation_id: str, *, assignment: Optional[Mapping[str, Any]] = None, now: Optional[datetime] = None, firestore_client: Any = None) -> Optional[dict]`

Reconcile the ledger and claim the oldest eligible job under a fresh lease.

### `finish_job(uid: str, conversation_id: str, job_id: str, lease_token: str, outcome: str, *, now: Optional[datetime] = None, firestore_client: Any = None) -> bool`

Record the claimed attempt's outcome; a stale lease token is a no-op.

### `prepare_assignment_jobs(transaction: Any, user_ref: Any, conversation_id: str, conversation: Mapping[str, Any], resolved: list, *, person_id: Optional[str], is_user: bool, use_for_speech_training: bool, evidence_source: str, user_doc: Mapping[str, Any], people: Mapping[str, Any], updates: dict, now: datetime, owner_segment_ids: Optional[list] = None) -> tuple`

Stage the ledger write inside the assignment transaction.

Reads the ledger (plus person docs live jobs reference) before any write and
validates existing jobs against the already-decoded updated conversation —
the persisted receipt still reads old inside this transaction, so the
transactional authority helpers cannot be used here. Queues the job this
assignment earns and returns ``(ref, payload, events)``; ``payload`` is
None when nothing changed.

### `project_person_learning(uid: str, person: dict, *, firestore_client: Any = None, now: Optional[datetime] = None, projection_cache: Optional[dict] = None) -> dict`

Project the durable ledger onto a person's public learning state.

``pending`` requires a still-existing, still-authorized, runnable job;
terminal outcomes map onto the existing public enum (stored + usable
profile → learned, disabled → disabled, true shortage → needs_more_speech,
everything else → unknown). Reconciliation may atomically terminalize an
expired or revoked job; no provider call ever runs here.

## Internal functions

### `_client(firestore_client: Any) -> Any`

### `_now() -> datetime`

### `_as_utc(value: Any) -> Optional[datetime]`

### `_job_id(target: str, person_id: Optional[str], generation: Any, segment_ids: Any, card_generation: Any) -> str`

### `_new_job(conversation_id: str, target: str, person_id: Optional[str], generation: Any, segment_ids: list, card_generation: Any, now: datetime, sample_rate: Optional[int] = None) -> dict`

### `_transition_terminal(job: dict, outcome: str) -> None`

### `_source_status(conversation: Optional[Mapping[str, Any]]) -> Optional[str]`

### `_normalize_outcome(outcome: Any) -> str`

### `_finite_nonzero_vector(vector: Any) -> bool`

### `_person_stored(person: Mapping[str, Any], job: Mapping[str, Any], uid: str) -> bool`

### `_owner_stored(user_doc: Mapping[str, Any], job: Mapping[str, Any]) -> bool`

### `_gather(transaction: Any, user_ref: Any, uid: str, conversation_id: str, jobs: Mapping[str, dict]) -> tuple`

### `_authority_check(transaction: Any, user_ref: Any, uid: str, conversation_id: str, user_doc: Mapping, people: Mapping) -> Callable[[Mapping[str, Any]], Optional[str]]`

### `_reconcile_jobs(jobs: dict, *, source_status: Optional[str], now: datetime, check: Callable[[Mapping[str, Any]], Optional[str]]) -> list`

### `_ledger_size(jobs: Mapping[str, Any]) -> int`

### `_job_created(job: Mapping[str, Any]) -> datetime`

### `_trim_jobs(jobs: dict, events: list, protect: frozenset = frozenset()) -> bool`

Evict oldest-terminal-then-oldest-active entries until count and byte budgets hold.

### `_admit(jobs: dict, job_id: str, job: dict, events: list) -> None`

### `_person_state_update(user_doc: Mapping[str, Any], person: Optional[Mapping[str, Any]], job: Mapping[str, Any], job_id: str) -> Optional[dict]`

The public state write a job transition earns, or None when the pointer moved on.

### `_admit_legacy_jobs(transaction: Any, user_ref: Any, uid: str, conversation_id: str, now: datetime, conversation: Optional[Mapping[str, Any]], user_doc: Mapping[str, Any], people: dict, jobs: dict, writes: list, events: list) -> bool`

One bounded admission of receipt-authorized work when the ledger never existed.

Labels written before the ledger shipped have a consent receipt but no
durable job; the first lifecycle claim rebuilds at most ``MAX_JOBS`` of
them under the normal attempt/expiry budgets. Identities come only from
receipted decisions and ``authorized_teaching_segments`` — never inferred.

### `_ledger_transaction(client: Any, uid: str, conversation_id: str, now: datetime, body: Callable[[Any, dict, Callable[[Mapping[str, Any]], Optional[str]], Optional[str], Any, Mapping, Mapping, Any, list, list], bool], *, admit_legacy: bool = False) -> dict`

Read the ledger world, run ``body``, reconcile, and stage writes — reads first.

``body(transaction, jobs, check, source_status, conversation, user_doc,
people, user_ref, writes, events)`` mutates ``jobs``, appends ``(ref, update)`` extra document
writes to ``writes`` and ``(target, outcome)`` pairs to ``events``; it returns
True when the ledger doc itself changed. Every transactional read happens
before the first staged write; counter events are emitted post-commit only.

### `_read_only_body(transaction, jobs, check, source_status, conversation, user_doc, people, user_ref, writes, events) -> bool`
