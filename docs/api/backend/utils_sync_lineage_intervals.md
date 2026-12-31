# `utils.sync.lineage_intervals`

<small>`utils/sync/lineage_intervals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/lineage_intervals.py)</small>

Stamp disambiguation among generations that strictly contain a segment.

Stamp appends and smart merge can grow one generation's stored interval over
its successor's, and a rollover mints its row at wall-clock ``created_at``
while ``started_at`` can be back-dated to cover pre-rollover buffered audio,
so no local clock reliably names the owner of an overlapped segment. Only the
phone's stamp can: among the caller's filtered matches it must name exactly
one canonical row — by row id or by canonical id — or the overlap stays
undecidable and the segment keeps no target. Stdlib only; callers pass objects
with ``id``,
``canonical``, ``start``, ``end`` and ``deleted`` attributes.

## Functions

### `pick_overlapping(matches: Sequence, stamped_target: Optional[str])`

The already-filtered match the stamp selects, or ``None`` while it stays ambiguous.
