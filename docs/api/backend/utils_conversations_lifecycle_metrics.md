# `utils.conversations.lifecycle_metrics`

<small>`utils/conversations/lifecycle_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/lifecycle_metrics.py)</small>

Content-free shadow decisions for lane L4.

**`_NAME`** = `'omi_lifecycle_refactor_shadow_total'`

**`SHADOW`** = `getattr(REGISTRY, '_names_to_collectors', {}).get(_NAME) or Counter(_NAME, 'Lane L4 shadow decisions.', ['check', 'outco`


## Functions

### `observe(check: str, agrees: bool | None) -> None`
