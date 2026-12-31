# `utils.sync.donor_dedupe`

<small>`utils/sync/donor_dedupe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/donor_dedupe.py)</small>

Conservative stored-sync transfer policy against a frozen live snapshot.

Callers own the rollout gate and pass the transactionally decoded, pre-merge
reference. No evolving donor union can become evidence for another donor.

## class `DonorDedupe`

Decorators: `dataclass(frozen=True)`

- **`kept`** = `list[dict]`
- **`capture`** = `int`
- **`lexical`** = `int`
- **`exact_retry`** = `int`
- **`incomplete_reason`** = `str`

## Functions

### `live_reference(row: dict) -> bool`

### `dedupe_donor(incoming: list[dict], donor: dict, live: dict) -> DonorDedupe`

Frame coverage, documented lexical fallback, then proven exact retry.

Inputs already carry absolute ``timestamp`` values; offsets may be rebased.
Receipt uniqueness is checked over the entire original donor, never slices.
Stored chapters use a bounded local lexical search instead of the 64-line
fresh-intake limit. Capture receipts are still checked over the whole donor;
slicing must never turn duplicate receipt identities into unique proof.
