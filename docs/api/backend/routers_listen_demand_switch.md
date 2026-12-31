# `routers.listen.demand_switch`

<small>`routers/listen/demand_switch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/demand_switch.py)</small>

Healthy demand handovers use the ordinary capture-ring replay/adoption pump.

Dial and admission happen while the old leg serves. After the capture fence,
all new audio enters the existing ordered tail; failures use normal recovery.
Policy handovers do not consume transport-failure episode allowances.

## Functions

### `fallback(receiver, cause: str, *, target: str | None = None) -> None`

### `async switch_live_demand(receiver, lane: str) -> bool`
