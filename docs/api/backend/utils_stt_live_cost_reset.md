# `utils.stt.live_cost_reset`

<small>`utils/stt/live_cost_reset.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_cost_reset.py)</small>

Explicit operator action on cost gates only; no account data or serving override.

## Functions

### `async reset_cost_target(redis, *, target: str, environment: str, reason: str, stage: int = 100, apply: bool = False)`

Dry-run by default. Reset all scopes and audit in one WATCH transaction.

Stage 0 reverses a mistaken release with a five-minute bench. Stage 100
clears evidence, never pins health: new provider failures can bench again.
Run after the rolling deployment completes to avoid old local fault-state
reconciliation. The endpoint/account namespace is the runtime's own.
