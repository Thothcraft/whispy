# `database.batch_summary_debt`

<small>`database/batch_summary_debt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_summary_debt.py)</small>

Verify bound finalizer custody before arming batch projection summary debt.

## Functions

### `arm_projection_summary(uid, client, transaction, payload, current)`

Read the bound job before assignment writes; content and proof commit together.

A capture handoff retains finalization_job_id (and a stale queued status).
Never infer that this generation finished from the conversation's lifecycle
alone. Bind the proof to both job id and revision so a new finalizer restores
the ordinary generation fence. This creates no task: projection and repair
continue using the same conversation-keyed enrichment outbox.

Unbound rows retain the existing projection-debt policy; no finalizer
custody exception is minted. Canonical orphan completion supports that
shape without creating a finalization job.

### `verify_projection_finalization(uid, client, transaction, row)`

Return whether this generation is unbound or proved terminal, and its proof.
