# `utils.conversations.v3.backfill`

<small>`utils/conversations/v3/backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/backfill.py)</small>

Per-owner v3 repair: plan, estimate, run and undo backfill runs.

A run re-derives one owner's legacy pendant/phone conversations in [since, until) through the live
v3 builder and notes path (service.reconcile(derive=True) and service._process). The operator plans
it (backend/scripts/conversations_v3_backfill.py), which writes the run ledger and a start marker;
the five-minute sweep starts it once CONVERSATIONS_V3_BACKFILL=on, and each partition then runs as a
task on the dedicated backfill queue, one at a time per owner. Undo restores the legacy rows exactly
and removes the derived copies. A ``rederive-live`` run instead replans the owner's finished live v3
windows from their sealed sources after a planner fix; its undo restores every row it changed,
created or retired from the run's priors. Runbook: backend/docs/runbooks/conversations-v3.md.

**`PARTITION_ROWS`** = `48`

**`LIVE_MODE`** = `runs.LIVE_MODE`

**`LIVE_PARTITION_ROWS`** = `192`

**`STEP_SECONDS`** = `20 * 60`

**`OWNERSHIP_RECHECK_SECONDS`** = `60 * 60`

**`DEFAULT_QUEUE`** = `'conversations-v3-backfill'`

**`STARTS_PER_SWEEP`** = `20`

**`INPUT_USD_PER_MILLION`** = `0.1`

**`OUTPUT_USD_PER_MILLION`** = `0.6`

**`TOKENS_PER_WORD`** = `1.4`

**`OUTLINE_TOKENS`** = `{'in': 1100, 'out': 350}`

**`NOTES_TOKENS`** = `{'in': 5000, 'out': 1500}`

**`SHORT_TASKS_TOKENS`** = `{'in': 1500, 'out': 250}`

**`AGENT_MIN_WORDS`** = `1500`

**`AGENT_MAX_USD`** = `0.02`


## class `BackfillRetry(Exception)`

The step could not run now (owner busy); the task is retried by the queue.

## Functions

### `plan_partitions(meta, since, until, *, max_rows = PARTITION_ROWS, historical_sitdown = False)`

Cut [since, until) into partitions of at most max_rows documents, at recorded silence.

A cut is placed at the last gap of at least five minutes (outline.SILENCE, the live hard window
boundary), so no live stretch spans two partitions. Only a gap-free run longer than max_rows is
cut at its largest gap; that partition is marked forced_cut and the run reports the count.
Historical sit-down plans require a 900-second boundary and refuse forced cuts.

### `classify_window(meta)`

Counts for the operator: legacy candidates and what stays legacy, with the reason.

Metadata carries no transcript, so a candidate whose transcript is unreadable (or that no window
claims) is only found by the builder; the estimate's `sources` is the loaded donor count.

### `estimate_partition(uid, partition, run_id, *, rederive = False, now = None)`

Read-only: load the partition exactly as the builder will and price its model calls.

Windows are known only after the outline, so each silence-bounded stretch is priced as one
window: an upper bound on notes for split stretches is not attempted. Writes nothing.

### `new_run_id(now = None)`

### `create_run(uid, *, since, until, mode, operator, code_sha, partitions, estimate, counts, historical_sitdown = False, run_id = None, firestore_client = None)`

Write the planned run and its start marker; the sweep starts it when the switch is on.

### `enqueue_step(uid, run_id, index, phase = 'derive', seq = 0, gen = 0, *, schedule_at = None)`

Named per run, resume generation, partition, phase and drain sequence: a redelivery dedupes.

### `next_partition(run)`

### `resume_run(uid, run_id, *, firestore_client = None)`

Re-arm a stalled (retries exhausted), blocked or never-started run from its first unfinished partition.

### `async start_planned()`

Sweep hook: dispatch the first partition of planned runs. Inert while the switch is off.

### `async run_step(uid, run_id, index, phase)`

One task: derive a partition (once) and drain its notes; chain the next step.

### `undo_run(uid, run_id, *, firestore_client = None)`

Restore every legacy donor of a run exactly and remove its derived rows.

Undo holds both the backfill and the live builder leases, so no pass commits (or stamps another
row with this run) while it enumerates, restores and deletes. Donors are restored before copies
are removed, so an interrupted undo can show a duplicate, never hide a conversation; it is
idempotent and simply rerun. A donor whose backfilled copy the owner deleted is kept converted,
with the copies it shares, so undo never resurrects a deletion; the ledger counts them.

### `classify_live_window(meta)`

Counts for the operator before a live re-derive: what the window holds, by metadata only.

### `estimate_live_partition(uid, partition, run_id, *, now = None, historical_sitdown = False, internal_end = False)`

Read-only preview of one live re-derive partition. Writes nothing and calls no model.

Before counts are exact. After counts come from the real planner with one window per stretch
(each stretch outlined as a single conversation), so ``windows_after`` is the fewest windows the
run can make; the outline can split a stretch into more windows (each with at least 300 words, or
the manual-end window), which adopt more rows, so the run retires at most about
``rows_retired_est`` (eligible rows minus the windows that adopt one). Spend is priced
like a backfill: one outline per stretch, plus notes or tasks for every window after.

### `undo_live_run(uid, run_id, *, firestore_client = None)`

Restore every row a live re-derive changed, created or retired, exactly, from its priors.

Same fences as a backfill undo: both builder leases, no notes in flight. Each group of rows that
shares a source restores in one transaction (rows and their sources' claims together), so an
interrupted undo is simply rerun. Refuses while a newer live re-derive restamped one of the rows
(undo that one first) or after the owner deleted a rebuilt row (restoring would resurrect it).

## Internal functions

### `_utc(value)`

### `_usd(tokens_in, tokens_out)`

### `_task_id(uid, run_id, index, phase, seq, gen)`

### `_undo_refused(uid, run_id, reason, firestore_client)`

### `_kept_by_deletion(donors, derived, kept)`

Close the owner's deletions over the run: rows linked to a kept donor stay, and so do their donors.

Restoring a donor the owner deleted a copy of would resurrect it; deleting a sibling copy that
shares a kept donor would drop the rest of that speech from Home. Both stay as backfilled v3.

### `_adopting(windows, existing, protected)`

How many windows adopt an eligible row's id (service._match: earliest unused overlapping row).

### `_undo_groups(priors)`

Priors that share a source restore together, so each source gets its exact claim list back.
