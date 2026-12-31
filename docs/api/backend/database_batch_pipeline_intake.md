# `database.batch_pipeline_intake`

<small>`database/batch_pipeline_intake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_intake.py)</small>

Atomic batch protocol ownership, durable projection binding and queue admission.

**`PROTOCOL`** = `'batch_v1'`


## class `AdmissionDisabled(RuntimeError)`

Cohort was rolled back while staging; no durable work was admitted.

## Functions

### `admit(store: Store, items: list[WorkItem], binding: ProjectionBinding, now: float, *, namespace: str, intake: dict | None = None, require_artifacts: bool = False, policy: BatchUnitPolicy | None = None, enqueue: Callable[..., bool] | None = None, adopt: Callable[[dict], bool] | None = None, record_barrier: dict | None = None, coalescing_group: dict | None = None, source_aliases: dict | None = None, packing_observations: dict | None = None, intake_refusal: allowance_hold.IntakeRefusal | None = None) -> dict`

Admit one content upload atomically.

``enqueue(tx, item, now, *, policy)`` replaces the GPU-ring enqueue for every
item (the C8 provider-STT stage writes its units outside the ring) and must
record the admission ``policy`` on the job as the ring does. ``adopt`` lets a caller take over a
non-batch ledger row it has re-validated inside this transaction (a legacy
row legacy can no longer finish); the batch ledger write below replaces it.
A verified intake refusal can park new GPU units before they reach the ring.

### `cache_completed(store: Store, uid: str, content_id: str, job_id: str, intake: dict, now: float) -> bool`

Expose a completed legacy receipt without recompute or Redis dependence.
