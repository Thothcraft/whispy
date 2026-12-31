# `services.summary_debt_repair`

<small>`services/summary_debt_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/summary_debt_repair.py)</small>

Bounded completed-minimum repair, invoked by the existing scheduled sync sequencer sweep.

Only server-provenance debt is indexed. Historical rows without provenance are
not guessed from their nonempty title. The durable cursor rotates past blocked
owners; one global lease bounds admissions across replicas.

**`CURSOR`** = `'maintenance/summary_debt_repair_v1'`


## Functions

### `redrive(client: Any, uid: str, conversation_id: str, *, now: float) -> bool`

Reuse the same obligation; no new finalization generation is admitted.

### `tick(*, now: float | None = None, client: Any = None) -> dict[str, int]`
