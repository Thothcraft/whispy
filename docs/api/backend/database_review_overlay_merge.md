# `database.review_overlay_merge`

<small>`database/review_overlay_merge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_overlay_merge.py)</small>

Explicit conversation merge moves correction anchors and their Undo receipts atomically.

## Functions

### `transfer(uid, source_ids, destination_id, *, placements: list[list[int]] | None = None, firestore_client = None, merge_job_id: str | None = None, merge_lease_epoch: int = 0)`

``placements[k][i]`` is the destination index of segment ``i`` of ``source_ids[k]``.

The merge sorts its transcript by time, so overlapping sources interleave. Without
placements, each source's segments must be one block, in ``source_ids`` order.
