# `utils.sync.ledger_completion`

<small>`utils/sync/ledger_completion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/ledger_completion.py)</small>

Fenced run-lease helpers shared by the pipeline and the uid sequencer.

This module is the lightweight top-level seam for ledger completion: importing
``utils.sync.pipeline`` here would drag its heavy dependency graph (pydub,
numpy, providers) into every ``uid_sequencer`` importer, so the fenced
completion boundary — which only needs the database layer — lives on its own.
The pipeline re-exports these names, so catch sites and test seams keep
working unchanged.

## class `SyncJobRunLeaseLost(RuntimeError)`

A worker tried to write after its run token stopped owning the job.

## Functions

### `bind_or_converge_sync_ledger_completion(*, job_id: str, uid: str, content_id: str | None, run_lock_token: str | None) -> Dict | None`

Bind a live lease to the durable ledger or converge a proven completion.

This synchronous DB-boundary helper is shared by Cloud Tasks, inline work,
and stale polling. A higher epoch displaces an old owner before any decode,
provider, ledger mutation, or stale failure can occur. A valid completion
that landed just before lease replacement becomes the current Redis result
through the caller's *current* fenced token rather than being overwritten
as a failure.

## Internal functions

### `_require_run_owner(mutation: FencedSyncJobMutation, *, job_id: str) -> Dict | None`

Turn a non-applied Redis CAS result into the worker's stop signal.
