# `models.finalization_owner`

<small>`models/finalization_owner.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/finalization_owner.py)</small>

The Firestore ownership fence shared by Python finalization and workerd.

Only rows marked pending in their creation transaction may enter Go
admission. A legacy or explicit Python decision is permanent. Handback
advances the epoch and pins Python. Go job documents retain their Go tag,
even after retirement, so delayed Python tasks cannot claim them.

Readers use this check on snapshots they already hold. It depends on
durable state, never on a process's rollout configuration.

**`ENGINE_FIELD`** = `'finalization_engine'`

**`EPOCH_FIELD`** = `'finalization_owner_epoch'`

**`REFUSAL`** = `'finalization_owned_elsewhere'`


## class `FinalizationOwnedElsewhere(RuntimeError)`

A Python processor attempted to enter a non-Python finalization.

## Functions

### `python_owns_finalization(row: Mapping[str, Any]) -> bool`
