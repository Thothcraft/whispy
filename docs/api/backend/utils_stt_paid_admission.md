# `utils.stt.paid_admission`

<small>`utils/stt/paid_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/paid_admission.py)</small>

Fleet budget for router-promoted paid dials after Parakeet capacity refusal.

Denial (including unavailable Redis) restores configured selection. This bounds
router-induced spillover, not paid dials already required by the static chain.
Redis TIME owns the minute boundary; all endpoints/accounts share a provider budget.

**`ADMIT`** = `"\nlocal minute = math.floor(tonumber(redis.call('TIME')[1]) / 60)\nlocal old = tonumber(redis.call('HGET', KEYS[1], 'mi`


## Functions

### `enabled() -> bool`

### `limit(provider: str) -> int`

### `async admit(provider: str) -> bool`
