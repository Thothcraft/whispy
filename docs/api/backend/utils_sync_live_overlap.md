# `utils.sync.live_overlap`

<small>`utils/sync/live_overlap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_overlap.py)</small>

Metadata-only live overlap admission; never treats a near-time stub as proof.

**`MAX_TOLERANCE_SECONDS`** = `86400.0`


## Functions

### `live_overlap_enabled() -> bool`

### `compatible_capture(left: dict, right: dict) -> bool`

### `span_contained(donor: dict, target: dict, *, tolerance_seconds: float = 0.0) -> bool`

Whether the donor's whole recorded span lies inside the target's.

Both sides must prove their extent with placed transcript segments. A row
whose only span is the ``finished_at`` wall-clock envelope is a coarse hint,
not proof the target captured the donor's speech, so it refuses rather than
authorizes the merge and the donor stays standalone.

The donor must also carry no segment that proves no position. An
``unplaced`` segment has no proven offset, so it cannot be shown to be
inside the target; the donor's extent would then cover only part of its
speech and absorbing it would lose the rest.

Tolerance tightens the target window and never loosens it, so it can only
refuse more. Shrinking the donor span is never acceptable: a donor holding
speech just outside the target would then pass and its audio would be lost.

### `batch_target_contains(row: dict, incoming: dict) -> bool`

A sealed batch recording cannot own earlier/later sync speech.

Its recording origin stays pinned for playback and its immutable batch
units. Adjacency and a phone's current socket stamp are not containment.
Keep a non-contained input standalone rather than invent negative offsets
or enlarge a short recording with an earlier chapter. Open recordings have
no authoritative end yet, but their start is already pinned.

### `live_overlap_seconds(row: dict, incoming: dict) -> float`

### `discoverable_live_overlap(row: dict, incoming: dict) -> bool`

Coarse admission for discovery: same partition, strict overlap, live lifecycle.

Deliberately content-agnostic: a same-device stub that has not written its
first transcript yet must still be returned as a hint so the assignment
transaction reads that document. The transaction's own re-read through
:func:`choose_live_overlap` stays the only authority and keeps still-empty
stubs excluded at commit time; reading them is what lets Firestore commit
contention retry the assignment once the listen writer adds content, instead
of publishing a twin the transaction never saw conflict on.

### `choose_live_overlap(rows: list[dict], incoming: dict, *, uid: str | None = None, record_comparison: bool = True) -> str | None`

## Internal functions

### `_tolerance(tolerance_seconds: float) -> timedelta`

A malformed tolerance resolves strict (0) instead of raising or loosening.

### `_strict_overlap_seconds(row: dict, incoming: dict, *, require_device: bool = True) -> float`

Strict same-partition interval overlap; ignores content and provenance.

### `_legacy_choose_live_overlap(rows: list[dict], incoming: dict) -> str | None`

### `_live_binding_score(row: dict, incoming: dict) -> float`
