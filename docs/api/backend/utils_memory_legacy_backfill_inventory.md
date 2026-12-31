# `utils.memory.legacy_backfill_inventory`

<small>`utils/memory/legacy_backfill_inventory.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/legacy_backfill_inventory.py)</small>

Read-only, content-free inventory for bulk legacy-memory planning.

LIFECYCLE: permanent

## Functions

### `inventory_legacy_user(uid: str, *, db_client: Any = None, get_non_filtered_memories_fn: LegacyReader = get_non_filtered_memories) -> LegacyBackfillInventoryReport`

Return counts and token proxies without logging or returning memory content.
