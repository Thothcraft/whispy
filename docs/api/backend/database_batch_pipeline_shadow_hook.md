# `database.batch_pipeline_shadow_hook`

<small>`database/batch_pipeline_shadow_hook.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_shadow_hook.py)</small>

A2 shadow seams and the hook for batch writers that commit outside ``Store.run`` (projection apply, purge).

Kept outside ``database.jobstore`` on purpose: required core metrics are import-light, and the job-store package
(Postgres store, outbox, migrations) is imported only when this process runs in shadow or index mode.

## Functions

### `mirror_refresh(namespace: str, keys: Iterable[tuple[str, str]]) -> None`

After a commit outside ``Store.run``: re-copy ``keys`` [(table, key)] to the shadow. Never raises.

### `shadow_mode_enabled() -> bool`

Whether this process mirrors batch state into the Postgres shadow.

### `purge_owner(namespace: str, uid: str) -> int`

A5, at the end of a batch purge: erase ``uid``'s Postgres copy to match the purged primary.

Unlike ``mirror_refresh`` this RAISES: privacy erasure must not be best effort, and the purge that
calls it is bounded and retried. Retained copies remain reachable with shadow mode and admission disabled.

### `shadow_parity_collectors() -> tuple`

Caller metrics in every mode; optional parity/convergence/index metrics in their modes.

``omi_jobstore_shadow_{parity,convergence}_*`` live in the default registry; a process that serves its own
``CollectorRegistry`` (the batch worker) must register them there or the series are never exported.
Optional jobstore import failures keep the core caller collectors available.
Core collectors are required; their import does not traverse caller utilities or jobstore.

### `shadow_from_env(primary)`

The A2 seam: ``primary`` unchanged unless this process runs in shadow or index mode.

In shadow mode it defers to ``database.jobstore.dual_store.shadow_from_env`` (which requires explicit namespace/context,
a complete target and a driver); any failure there keeps the plain primary.

## Internal functions

### `_shadow_mode(*, index_only: bool = False) -> bool`
