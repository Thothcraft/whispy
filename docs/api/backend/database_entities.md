# `database.entities`

<small>`database/entities.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/entities.py)</small>

**`USER_ENTITY_ID`** = `'user'`


## Functions

### `person_entity_id(person_id: str) -> str`

### `stable_entity_id(label: str, entity_type: str = 'concept') -> str`

### `resolve_entity_id(uid: str, *, person_id: Optional[str] = None, label: Optional[str] = None, entity_type: str = 'person') -> Optional[str]`

### `apply_entity_mutations(entities: Dict[str, Dict[str, Any]], mutations: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]`

### `merge_entities(uid: str, entity_a: str, entity_b: str, *, evidence: Optional[Dict[str, Any]] = None, confidence: float = 0.5)`

### `split_entity(uid: str, entity_id: str, into: List[Dict[str, Any]], *, reason: str = '')`

### `reassign_fact_subject(uid: str, fact_id: str, old: Optional[str], new: Optional[str])`

## Internal functions

### `_apply_merge(state: Dict[str, Dict[str, Any]], item: Dict[str, Any])`

### `_apply_split(state: Dict[str, Dict[str, Any]], item: Dict[str, Any])`
