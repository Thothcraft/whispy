# `utils.enrichment.fresh_demotion`

<small>`utils/enrichment/fresh_demotion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/fresh_demotion.py)</small>

Keep the reserved ``enrichment-fresh`` lane for fresh first summaries.

A row is bound to the fresh queue once, while its conversation is recent, and nothing used to
move it back. Under a backlog the 30-slot fresh queue then filled with hours-old work and new
recordings waited FIFO behind it while the 300-slot primary queue sat idle (prod 2026-11-16:
6,800 fresh tasks, oldest 2 h, primary 286 tasks / 19 in flight).

When the fresh queue delivers a first summary whose obligation is older than the demotion age,
the route re-binds it to the primary queue under a new token (the same fenced CAS shape the
sweep uses to promote, reversed) and answers 200 without spending a fresh slot on it.

Lifecycle: kill switch ``ENRICHMENT_FRESH_DEMOTE_AFTER_MIN=0`` (default: the promotion window,
``ENRICHMENT_FRESH_PROMOTE_MAX_AGE_MIN``, 30 min). Owner: enrichment lane.

**`ENV`** = `enrichment_config.FRESH_DEMOTE_ENV`

**`_IDENTITY_FIELDS`** = `('handler', 'audience', 'invoker_sa')`

**`DEMOTED`** = `_counter()`


## Functions

### `demote_after_seconds() -> float`

Obligation age after which a fresh-queue delivery is demoted; 0 disables demotion.

### `stale_fresh(row: dict[str, Any] | None, *, now: float) -> bool`

True for a fresh-bound first-summary obligation older than the demotion age.

### `demote_if_stale(row_id: str, token: str, *, now: float | None = None, client: Any = None) -> bool`

Re-bind this exact unleased fresh delivery to the primary queue. True means it was demoted.

Only the delivery holding the current token can demote; an active lease, a dormant row or a
changed binding leaves the row untouched. The new token makes this delivery stale, and the
re-enqueued task keeps the row's own ``due_at`` (a held row stays held). The row is marked
``fresh_demoted`` so the sweep never promotes it back.

## Internal functions

### `_counter() -> Counter`

### `_now() -> float`

### `_finished_long_ago(row: dict[str, Any], *, now: float, after: float) -> bool`

The conversation's own finish time (the clock promotion uses) is older than ``after``.

A sync upload can open its obligation long before the recording ends, so ``first_pending_at``
alone would demote a recording that just finished. Unknown or unreadable metadata keeps the
row where it is.
