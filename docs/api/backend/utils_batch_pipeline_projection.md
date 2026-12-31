# `utils.batch_pipeline.projection`

<small>`utils/batch_pipeline/projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection.py)</small>

Replayable projection of committed batch output through legacy sync intake.

Synchronous worker seam: offload the call from an async serving coordinator.
No admission flag is consulted: already accepted work drains after rollback.

**`OWNER_CHAIN_LIMIT`** = `64`

**`OWNER_CHAIN_SECONDS`** = `30.0`

**`OWNER_DRAIN_STEP_ROWS`** = `128`

**`CANDIDATE_WAIT_SECONDS`** = `10.0`

**`HELD_PARTIAL_PAGE`** = `32`

**`PROJECTION_HEAD_RETRY_SECONDS`** = `24 * 3600.0`

**`PAYLOAD_CONTRACT_ERRORS`** = `(ValueError, InvalidTag)`


## class `WalkHint`

What an owner-chain walk already knows about one row. Never an authority.

``successor``: the walk reached this row as its projection watermark's
successor while holding the owner claim, so the read-only pre-check
transactions are skipped; the assignment transaction reruns the same
predecessor, privacy, binding and receipt fences.

Decorators: `dataclass(frozen=True)`

- **`successor`** = `bool`
- **`prefetched`** = `'Prefetched | None'`
- **`defer_index`** = `bool`
- **`parallel_candidate`** = `bool`
- **`deadline`** = `float | None`

## class `StepDeadline(Exception)`

A walk step's budget ran out between parts of one multipart row.

## class `Walk(NamedTuple)`

- **`followups`** = `list[str]`
- **`advanced`** = `list[str]`
- **`more`** = `bool`
- **`stop`** = `str`
- **`blocked_head`** = `tuple[str, object] | None`
- **`eager_followups`** = `tuple[str, ...]`

## class `Projector`

### `__init__(self, store: FirestoreStore, load_result: Callable[[WorkItem, str], dict], *, projection_store = None, assign_conversation: Callable | None = None, publish: Callable = publish_client_completion, playback: Callable | None = None, fetch_audio: Callable[[WorkItem], bytes] | None = None, clock: Callable[[], float] = time.time, require_lineage_fence: bool = False)`

### `has_outbox_coverage(self) -> bool`

### `request_drain(self, owner_id: str, *, reason: str = 'unknown') -> None`

### `owe_followups(self, segment_ids) -> None`

### `owes_followups(self) -> bool`

`@property`

Walk-owed follow-ups are waiting even if no async row was seen this pass.

### `owes_drains(self) -> bool`

`@property`

### `owes_index(self) -> bool`

`@property`

### `start_drains(self) -> None`

Hand discovered owners to this process's drain. Event-loop thread only.

### `schedule_index_flush(self, owner_id: str | None = None) -> None`

Converge owed search work off-chain, optionally for one owner.

### `persist(self, segment_id: str) -> None`

Only ordered assignment holds the owner claim; receipts are the outbox.

### `async start_followups(self, priority = (), *, discover = True, include_walk = False)`

### `project(self, segment_id: str) -> dict | None`

### `apply_outbox_snapshot(self, segment_id, job, entry, binding) -> str`

Apply a delivery through the ordinary policy and receipt fences.

### `complete_content(self, segment_id, binding, *, policy = None, silence = False)`

### `publish_completion(self, binding, result, *, policy)`

### `complete_held(self, binding)`

Complete an upload as partial once its unprojected units are all held.

No provider call, no job/intent write and no retention: held audio stays
for a reviewed redrive, whose ordinary completion upgrades the ledger.
The poll reads the partial from the ledger, so nothing is published to
the legacy Redis job (its fence accepts only all-success results).

### `sweep_held(self, limit: int = HELD_PARTIAL_PAGE, *, deadline: float | None = None, max_pages: int | None = None) -> dict[str, int]`

Resume from the shared checkpoint, with local progress during read or write failures.

### `release_held_scan(self, limit: int | None = None) -> dict[str, int]`

One bounded page of held units whose record target may be restored.

### `assign_record_silence(self, item, binding, session, *, hint = None)`

### `resolve_failing_head(self, segment_id, job, entry, binding, error: BaseException) -> bool`

The generic poison-head rule at a chain head (lead ruling 5d2ae7).

A non-transient exception nothing can resolve holds this unit and
advances the watermark; transient failures and fresh awaiting-writer
conflicts retry with a durable bound. ``ProjectionBlocked`` and privacy
fences keep their own, more precise dispositions and never pass here.

### `assign_parts(self, item, entry, binding, *, finish = True, policy = None, hint = None, job = None)`

### `supersede(self, session)`

### `finish_part(self, item, binding, receipt, index, *, policy = None)`

### `persist_playback(self, item: WorkItem, binding, canonical: str, receipt: dict)`

### `status(self, uid: str, content_id: str) -> dict | None`

### `project_owner(self, owner_id: str, *, recovered: str | None = None, limit: int = OWNER_CHAIN_LIMIT, budget_seconds: float = OWNER_CHAIN_SECONDS) -> list[str]`

Walk one owner's result log forward from its projection watermark.

A recovered unit commits at the log tail, behind successors the global
cursor may already have passed. This targeted wake assigns the owner's
unprojected rows in chain order within one pass and stops at the first
row that does not advance the watermark. Every row still passes the
transactional predecessor, privacy and receipt fences. Returns async
rows whose follow-ups should run next: the rows this walk persisted
plus their contents' persisted, not-yet-ready siblings, grouped by
content with the ``recovered`` unit's content first. With the owner
drain on, an owner the wake left unfinished is handed to the drain.

### `drain_step(self, owner_id: str, budget_seconds: float, *, prefetch = None) -> Walk`

One bounded, claim-holding step of the owner drain (blocking).

``prefetch`` is the drain turn's read-ahead, kept across its steps.

### `chain_prefetch(self, owner_id: str)`

A read-ahead for one owner's chain, or None when switched off.

### `sweep(self, limit: int | None = None) -> dict[str, int]`

Bounded durable-log recovery; no in-memory callback is an outbox.

**Internal methods**

### `_persist_read(self, segment_id, job, entry, binding, *, hint = None, claimed = False)`

`@settle_refusals(assignment=True)`

### `_project_read(self, segment_id, job, entry, binding, *, hint = None, claimed = False)`

`@settle_refusals()`

### `_project(self, segment_id, job, entry, binding, *, hint = None)`

### `_assign(self, segment_id, job, entry, binding, *, finish = True, hint = None)`

### `_payload(self, item, entry, hint)`

### `_index_options(self, hint) -> dict`

### `_start_candidate(self, binding, part, part_payload)`

Run the candidate hint lookup beside context and build.

It starts after this row's predecessor committed, exactly when the
serial lookup would have run, for the span the words predict. Returns
(span, future), or None when the span cannot be predicted.

### `_parallel_candidate(pending, span, deadline = None) -> tuple[bool, dict | None]`

`@staticmethod`

(found, candidate): the parallel lookup's conversation for exactly this span.

No match is not trusted: a conversation committed after the lookup
started would be missed, so the caller looks again inline, as the
serial path does. The wait never outlasts the walk step.

### `_finish(self, segment_id, job, entry, binding)`

`@settle_refusals()`

### `_sweep_held_pages(self, limit: int = HELD_PARTIAL_PAGE, *, deadline: float | None = None, max_pages: int | None = None) -> dict[str, int]`

Pages of held units chained into one bounded pass; one partial attempt per upload.

A ``deadline`` (a ``time.monotonic`` instant) or ``max_pages`` chains
full pages back to back — checked only between pages, so a pass
overruns its deadline by at most one page — while neither bound keeps
the legacy single-page contract. ``pages`` counts the pages fetched by
this call; ``units`` counts held documents
examined; ``reads`` is what the caller should charge its read budget:
one read per examined document plus, per attempted upload, 5 reads per
sibling and 7 (the code-derived worst case of prepare_accounting plus
the complete_partial transaction, which walk every sibling), floored
at the benchmark's measured per-attempt worst case.
``more`` marks a pass stopped on a full page or a failed fetch with the
cursor kept, so the caller can resume it without waiting out its
interval. The upload dedupe spans the whole pass — across budget stops
too — and resets only when a short page wraps the cursor.

### `_mirror_assignment(self, session) -> None`

### `_note_head_blocked(self, segment_id: str, error: BaseException) -> None`

Stamp a bounded-retry head's first failure time; one write per episode.

### `_hold_failing_head(self, segment_id: str, job: dict, binding: ProjectionBinding) -> bool`

Hold a poison head: quarantine_held receipt, audio retained, watermark advanced.

### `_quarantine_payload_contract(self, item, binding, policy, error, *, session = None)`

Hold a committed payload that can never validate: the walk retries a
chain head forever, so an unhandled contract ``ValueError`` wedges every
later capture behind it. Same held disposition as a structural
assignment conflict: quarantine receipt, watermark advance, recovery
owns the unit, audio retained.

### `_walk_owner(self, owner_id: str, *, recovered: str | None, limit: int, budget_seconds: float, seed: tuple[str, ProjectionBinding] | None = None) -> tuple[list[str], list[str]]`

Returns (follow-ups, rows this walk advanced in chain order).

### `_walk(self, owner_id: str, *, recovered: str | None, limit: int, budget_seconds: float, seed: tuple[str, ProjectionBinding] | None = None, prefetch = None) -> Walk`

Walk the owner's log in chain order from its projection watermark.

``seed`` is an async row the caller just persisted. It is owed a
follow-up when the watermark shows it advanced (a partial multipart
did not), or when the watermark cannot be read.

With the owner drain on, a budgeted walk holds the advisory owner claim
for its whole step and passes each row it reached as the watermark's
successor a ``WalkHint``. Read-ahead and deferred indexing follow their
own switches. The ordered transaction fences are unchanged either way.

### `_walk_rows(self, owner_id, *, recovered, limit, budget_seconds, seed, drain, prefetch, deferred) -> Walk`

### `_sweep_finish(self, size: int, counts: dict[str, int], blocked: Counter[tuple[str, str]], touched: set[str]) -> bool`

Advance persisted/ready rows that the pending-only assignment page skips.

Async rows belong to the follow-up drain; seeing one keeps it scheduled.
Synchronous-policy rows replay assignment and finish exactly as the
mixed page did, so no persisted or ready obligation loses its retry.

## Functions

### `error_type(error: BaseException) -> str`

Bounded exception class token for an error log line.

google-cloud-firestore's ``@transactional`` retries a commit ``Aborted``
a fixed number of times, then raises ``ValueError('Failed to commit
transaction in N attempts')`` from the last ``Aborted``. That is commit
contention, the class the bounded outer retry names
``FirestoreContentionExhausted``, so it is logged under that name. Any
other ``ValueError`` keeps its own name.

### `fence_reason_field(error: BaseException) -> str`

Bounded privacy-fence reason for an error log line; never IDs or text.

### `projection_exception_transient(error: BaseException) -> bool`

Whether a failing step is infrastructure contention, not content poison.

Keeps the exception taxonomy's declared retryable kinds waiting (#23946):
storage/authorization OSErrors (PermissionError included) wait for the
sweep, under this rule's durable bound, never a first-failure hold.

### `payload_contract_violation(error: BaseException) -> bool`

Whether retrying the same committed bytes cannot fix this error.

Every other ValueError on the assignment path is a contract violation of
the committed result or manifest (spans, split, word bounding, source
decode). A tampered or wrongly-keyed artifact body fails authenticated
decryption as ``InvalidTag`` — equally permanent. Firestore commit
contention also surfaces as ``ValueError`` and must stay retryable;
``error_type`` names that shape ``FirestoreContentionExhausted``.

### `head_holds_without_retry(error: BaseException, job: dict | None, *, now: float | None = None) -> bool`

The generic poison-head rule: only a writer or infrastructure may keep
a chain head waiting. Everything else holds the unit on first failure.

The assign seams already disposition payload-contract violations and
structural conflicts (#23946, #23932); this walk/sweep-level rule is the
floor beneath every other escaping kind, and the backstop for a contract
ValueError raised outside those seams.

### `head_retry_bound_exceeded(entry: dict, now: float) -> bool`

### `projection_phase(phase: str, policy: ProjectionPolicy | None = None) -> Iterator[None]`

`@contextmanager`

Static phase tokens only; never log bindings, payloads or exception text.

### `build_incoming(item: WorkItem, binding, payload: dict, *, geolocation = None, batch_segment_id = None, policy = None) -> dict`

Use legacy word alignment, segment grouping and minimum conversation shape.

### `publish_client_completion(binding, result: dict) -> None`

A current Redis lease publishes only the already durable ledger result.

Missing Redis jobs are recovered by intake/WAL from the content ledger;
they must never make an accepted job eligible for legacy compute again.

### `record_speech_step(binding, source: str, previous: float, committed: float) -> None`

Fair-use speech for one durable charge step, exactly once per step.

### `reissue_window_seconds() -> float`

Re-issue a step only while its once-key is certainly live (TTL less a two-day margin).

### `record_speech_steps(binding, source: str, steps, times, now: float) -> None`

Re-issue every recent durable charge step; each once-key lands at most once.

A step whose Redis write was lost after its commit is repaired by any later
attempt, even one that charges a newer step. A step of unknown age, or older
than the window, is skipped: its once-key may have expired, and re-admitting
it would count the same speech twice (it is outside the fair-use read anyway).

### `record_speech(binding, accounting: dict, now: float) -> None`

Fair-use speech before an ordinary completion; after a partial only the remainder.
