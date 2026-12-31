# `utils.speakers.refinement`

<small>`utils/speakers/refinement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/refinement.py)</small>

Bounded v2 refinement of the one speaker evidence record; no IO or text storage.

## Functions

### `unit(vector)`

### `identities(cluster)`

### `merge_surplus(clusters, centroids, hint, *, channel_ids = ())`

Closest-first centroid linkage, never exceeding the policy distance.

Confident identities are transitive cannot-links. Missing or incompatible
embedding spaces abstain. The target is a hint, never a forced merge.

### `anchor_owner(clusters, *, channel_ids = (), energies = None, near_field_allowed = False)`

Channel attribution outranks voice; energy needs repeated strong separation.

### `pcm_energy(pcm)`
