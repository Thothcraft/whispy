# `database.batch_pipeline_projection_protocol`

<small>`database/batch_pipeline_projection_protocol.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_protocol.py)</small>

Result projection replay/binding protocol shared by store and session.

**`_SOURCE_MARKERS`** = `SOURCE_MARKERS`

**`PROJECTION_HEAD_BLOCKED_SINCE`** = `'projection_blocked_since'`

**`PROJECTION_HEAD_BLOCK_TYPE`** = `'projection_block_type'`


## class `ProjectionBlocked(RuntimeError)`

A predecessor, immutable binding, or ledger owner is not ready.

## class `ProjectionPredecessorPending(ProjectionBlocked)`

The owner chain must replay an earlier committed row before this one.

## class `ProjectionGenerationAmbiguous(ProjectionBlocked)`

Validated intake reached the unresolved generation fence; never assign text.

## class `ProjectionReplay(Exception)`

### `__init__(self, receipt: dict)`

## Functions

### `normalized_binding(raw: dict[str, Any]) -> ProjectionBinding`

### `source_reader_marked(entry: dict[str, Any], job: dict[str, Any]) -> bool`

Whether a protocol-2 result row is a source-reuse row this reader may project.

The ordered merger copies the job's ``source_reuse_version`` /
``source_alias_version`` onto the result row. A merger built before source
reuse (a GPU pump image older than the intake that stamped the job) copies
only ``protocol_version``: the row is then protocol 2 with no marker, and
refusing it stops the owner's whole projection chain behind it
(2026-11-16 incident). Explicit job requirements are checked against the
registry; every non-null copy must match that job. Missing/null copies are
recovered and counted once. Older jobs without the map retain these rules:

- no ``source_reuse_key`` on the job: never a source row;
- any marker field present on the row: at least one non-null marker, and
  every non-null marker must be 1 (a present-but-wrong marker is refused,
  never inherited from the job);
- no marker field on the row: inherit the immutable job's marker, and
  count it. This is the permanent compatibility path for independently
  deployed metadata copiers, not a temporary rollout allowance.

## Internal functions

### `_observe_inheritance()`
