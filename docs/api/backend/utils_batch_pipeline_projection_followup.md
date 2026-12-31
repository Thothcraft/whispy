# `utils.batch_pipeline.projection_followup`

<small>`utils/batch_pipeline/projection_followup.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_followup.py)</small>

Bounded async drain of persisted projection receipts, independent of assignment.

The result log is the durable outbox. Tasks are only wakeups: restart, failure or
flag rollback leaves the same persisted/ready rows for the next sweep. The
existing ready/enrichment transaction and content ledger own idempotency.

**`MAX_FOLLOWUPS`** = `4`

**`BACKOFF_BASE_SECONDS`** = `60.0`

**`_STARTED_NS`** = `time.time_ns()`

**`MAX_BACKOFF_ROWS`** = `20000`

**`BACKOFF_OUTCOMES`** = `frozenset({'blocked', 'retry', 'timeout', 'claim_busy', 'incomplete'})`

**`OUTCOMES`** = `Counter('omi_batch_pipeline_projection_followup_outcomes_total', 'Async projection follow-up attempts and discovery skip`

**`MAX_OWED`** = `256`

**`FOLLOWUP_TIMEOUT_SECONDS`** = `120.0`

**`CLAIM_RELEASE_TIMEOUT_SECONDS`** = `2.0`

**`CLAIM_PROOF_WAIT_SECONDS`** = `5.0`


## class `SiblingClaim`

The first ready sibling for a (page, binding) and the siblings skipped behind it.

``proof`` is the claimant's live privacy proof from its own session check,
published before its completion attempt. A sibling may coalesce on it only
through the existing C1 verification (covered ids, expiry, live token).

Decorators: `dataclass`

- **`ready`** = `asyncio.Event`
- **`proof`** = `FollowupPrivacyProof | None`
- **`waiting`** = `list`
- **`attempted`** = `bool`

## class `PersistedFollowup`

Decorators: `dataclass(frozen=True)`

- **`job`** = `dict`
- **`entry`** = `dict`
- **`binding`** = `ProjectionBinding`
- **`proof`** = `FollowupPrivacyProof | None`
- **`coalesced`** = `bool`

## class `ProjectionFollowups`

### `__init__(self, projector: Projector)`

### `seed_offset(self)`

Start this process's first pass at a hashed point between the oldest receipt and now.

Every process otherwise pages the same global head in lockstep after a
roll. The cursor is a discovery hint only: the page wraps to the head at
its end, so one full cycle still visits every row.

### `backed_off(self, segment) -> bool`

### `note(self, segment, outcome)`

### `discovered(self)`

### `begin_pass(self)`

A page fetched from the head (or with no mark yet) starts a pass: mark it now.

### `end_pass_past_mark(self)`

### `clock_now(self) -> float | None`

### `candidates(self)`

### `async schedule(self, priority = (), *, tail = (), discover = True)`

### `launch(self)`

### `launch_targeted(self)`

### `forget_page(self, segment)`

### `finished(self, segment, task, *, targeted = False)`

### `privacy_ids(segment, binding, job, entry)`

`@staticmethod`

### `ready_sibling_key(page, hints)`

`@staticmethod`

The coalesce key for a hint that the existing path would coalesce, else None.

Mirrors the legacy test exactly: async projection, the projection and every
part ``ready``. Malformed hints return None and take the authoritative path.

### `release_sibling_claim(self, key)`

End a claim. Siblings that skipped behind a claimant that never reached the
completion attempt run again on the ordinary path, so none loses its probe.

### `requeue_sibling(self, sibling)`

### `read_persisted(self, segment, *, prior = None, hints = None)`

### `async run(self, segment, *, track_backoff = True)`

`@with_batch_privacy_attempt`

### `async run_attempt(self, segment, *, track_backoff)`

### `unit_key(segment: str) -> str`

`@staticmethod`

Correlate attempts without emitting arbitrary source IDs or content.

### `async step(self, policy, phase, executor, function, *args, **kwargs)`

### `async finish_part(self, item, binding, receipt, index)`

**Internal methods**

### `async _run(self, segment)`

## Functions

### `instance_fraction() -> float`

Stable per-process point in [0, 1) from host, pid and process start time.
