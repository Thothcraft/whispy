# `database.projection_repair`

<small>`database/projection_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/projection_repair.py)</small>

**`PROJECTION_VERSION`** = `1`


## Functions

### `projection_metadata_for_fact(fact: Dict[str, Any], source_commit_id: Optional[str] = None) -> Dict[str, Any]`

### `projection_action_for_fact(fact: Dict[str, Any]) -> str`

### `reconcile_memory_projection(uid: str, facts: List[Dict[str, Any]], vector_fact_ids: List[str]) -> Dict[str, Any]`

## Internal functions

### `_qualifiers(fact: Dict[str, Any]) -> Dict[str, Any]`

Narrow the optional qualifiers dict on a fact document.

### `_entity_ids(fact: Dict[str, Any]) -> List[str]`
