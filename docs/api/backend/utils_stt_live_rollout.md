# `utils.stt.live_rollout`

<small>`utils/stt/live_rollout.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_rollout.py)</small>

Dark-by-default controls for managed, single-channel live STT.

## class `WindowSelection(TypedDict)`

- **`window_uid`** = `str`

## Functions

### `configured_chain_enabled() -> bool`

### `window_language(requested: str | None, resolved: str) -> str`

### `window_language_supported(requested: str | None, resolved: str, uid: str | None = None) -> bool`

### `managed_chain_enabled(host: object) -> bool`

### `window_selection_kwargs(host: object, uid: str) -> WindowSelection`

Selector kwargs for managed sessions; empty keeps the legacy call shape while dark.
