# `database.firestore_query_types`

<small>`database/firestore_query_types.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_query_types.py)</small>

Value types shared by the Firestore query and index registry.

## class `FirestoreIndexField`

Decorators: `dataclass(frozen=True)`

- **`field_path`** = `str`
- **`order`** = `str | None`
- **`array_config`** = `str | None`

### `to_manifest(self) -> dict[str, str]`

## class `FirestoreIndexRequirement`

Decorators: `dataclass(frozen=True)`

- **`identifier`** = `str`
- **`collection_group`** = `str`
- **`query_scope`** = `str`
- **`fields`** = `tuple[FirestoreIndexField, ...]`

### `to_manifest(self) -> dict[str, Any]`

### `signature(self) -> tuple[str, str, tuple[tuple[str, str], ...]]`

`@property`

## class `FieldIndexRequirement`

One additive collection-group single-field index requirement.

``collection_group_modes`` are the COLLECTION_GROUP modes the field must
serve. The generated override also carries the COLLECTION ASCENDING,
DESCENDING, and CONTAINS defaults so a patch never narrows inherited
single-field indexing below the automatic defaults.

Decorators: `dataclass(frozen=True)`

- **`identifier`** = `str`
- **`collection_group`** = `str`
- **`field_path`** = `str`
- **`collection_group_modes`** = `tuple[str, ...]`

### `to_manifest(self) -> dict[str, Any]`

## class `FirestoreQueryFilter`

Decorators: `dataclass(frozen=True)`

- **`field_path`** = `str`
- **`operator`** = `str`
- **`value_name`** = `str`

## class `FirestoreQuerySpec`

A serving compound query and the index requirement derived from it.

Decorators: `dataclass(frozen=True)`

- **`identifier`** = `str`
- **`collection_group`** = `str`
- **`query_scope`** = `str`
- **`filters`** = `tuple[FirestoreQueryFilter, ...]`
- **`index_fields`** = `tuple[FirestoreIndexField, ...]`

### `index_requirement(self) -> FirestoreIndexRequirement`

`@property`

### `query_signature(self) -> tuple[str, str, tuple[tuple[str, str], ...]]`

`@property`

### `build(self, collection: Any, values: Mapping[str, Any], *, field_filter_factory: Callable[[str, str, Any], Any]) -> Any`

Build the actual Firestore query from declared filters and values.
