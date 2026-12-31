# `utils.batch_pipeline.cap_hold_admission`

<small>`utils/batch_pipeline/cap_hold_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/cap_hold_admission.py)</small>

Cap-held audio re-enters through batch admission, not legacy transcription (contract (h); C11).

``cap_hold_recovery.recover_selected`` (driven by ``/v2/cap-hold-recovery/sweep``) calls
``admit_held`` under its row claim once legacy sync is draining or dark. The held source is decoded
to one WAV and admitted like an upload under a content id derived from the hold, so a retried sweep
finds its own batch ledger and never creates a second unit. Batch projection then owns the
conversation and usage; the hold row is handed off, never settled as legacy-transcribed. The hold
keeps its audio until ``handoff_projected`` reads the batch content as completed; only then is it
erased (``cap_hold_recovery.finish_handoff``, driven by the same sweep).

Paid exactly once: a hold that legacy recovery already started spending on (any piece receipt or
processed path) is not eligible; it finishes on the legacy path during ``draining``.

This module imports nothing from ``utils.sync.pipeline`` (C11 keeps the neutral helpers elsewhere).

**`_UNSEALED`** = `frozenset({'staging', 'sealing'})`

**`_DONE`** = `frozenset({'batch_admitted', 'completed', 'retained', 'purged'})`


## class `HeldAdmission`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `HeldOutcome`
- **`batch_job_id`** = `str | None`

## Functions

### `held_content_id(uid: str, hold_id: str) -> str`

Derived content id; never the legacy ledger row the hold already owns.

### `handoff_projected(uid: str, batch_job_id: str, *, store: Any = None) -> bool`

True once the hand-off's batch content is durably completed (every unit projected).

Until then the hold keeps its audio: before projection the staged batch object is the only
other copy, and the batch bucket may expire objects by age. A partial ledger (held units)
is not completion. Read-only: never redrives, unlike ``intake.durable_status``.

### `eligible(row: Mapping[str, Any]) -> bool`

No legacy spend has started on this hold and its source is sealed.

### `enabled_for(row: Mapping[str, Any], mode: LegacySyncMode | None = None, *, uid: str | None = None) -> bool`

cap_hold_mode == 'batch_hold' (contract (c)) while legacy is draining or dark.

### `wav_units(path: str, capture_at: float, max_seconds: float)`

One held WAV as bounded capture units, on the capture clock (as ``decode_units`` packs WAL).

### `async admit_held(uid: str, snapshot: Any, row: Mapping[str, Any]) -> HeldAdmission`

Admit one claimed hold into batch. The caller holds the hold-row lease.

## Internal functions

### `_body(response: Any) -> dict`

### `_code(response: Any) -> str | None`
