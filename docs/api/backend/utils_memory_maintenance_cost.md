# `utils.memory.maintenance_cost`

<small>`utils/memory/maintenance_cost.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/maintenance_cost.py)</small>

Luna Flex cost model for canonical short-term maintenance (dreaming).

Rates match the gpt-x-luna card dated 2026-09-22 short-context prices: half of
gpt-5.6-luna per operator directive (David Zhang, 2026-09-23), pending
official published rates. Flex is priced at the
gateway's batch/Flex multiplier (50%). Token defaults are
planning estimates for one required-processing call and one consolidation
batch; live spend is the gateway ``llm_gateway_attempts`` ledger after a job run.

**`LUNA_SHORT_INPUT_USD_PER_MILLION`** = `0.1`

**`LUNA_SHORT_OUTPUT_USD_PER_MILLION`** = `0.6`

**`FLEX_MULTIPLIER`** = `0.5`

**`DEFAULT_L2_INPUT_TOKENS`** = `2500`

**`DEFAULT_L2_OUTPUT_TOKENS`** = `400`

**`DEFAULT_CONSOLIDATION_INPUT_TOKENS`** = `8000`

**`DEFAULT_CONSOLIDATION_OUTPUT_TOKENS`** = `1200`

**`CONSOLIDATION_BATCH_SIZE`** = `20`

**`MAX_CONSOLIDATION_BATCHES_PER_PASS`** = `25`


## class `MaintenancePassEstimate`

Decorators: `dataclass(frozen=True)`

- **`l2_calls`** = `int`
- **`consolidation_calls`** = `int`
- **`input_tokens`** = `int`
- **`output_tokens`** = `int`
- **`usd`** = `float`

## Functions

### `usd_for_tokens(input_tokens: int, output_tokens: int, *, flex: bool = True) -> float`

### `estimate_pass(*, pending_l2: int, pending_consolidation: int, flex: bool = True, l2_input_tokens: int = DEFAULT_L2_INPUT_TOKENS, l2_output_tokens: int = DEFAULT_L2_OUTPUT_TOKENS, consolidation_input_tokens: int = DEFAULT_CONSOLIDATION_INPUT_TOKENS, consolidation_output_tokens: int = DEFAULT_CONSOLIDATION_OUTPUT_TOKENS) -> MaintenancePassEstimate`

Estimate one dreamed-user maintenance pass.

The job no longer issues a standalone L2 call. Pending required
submissions share the consolidation batch with processed Short-term
rows, one cached 20-item Luna call at a time, up to 25 calls in a pass.
