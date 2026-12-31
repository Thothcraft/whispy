# `models.knowledge_ledger_search`

<small>`models/knowledge_ledger_search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/knowledge_ledger_search.py)</small>

Fail-closed search contract for ``knowledge_ledger.v1`` rows.

The ledger has two deliberately different retrieval surfaces:

* ``current`` searches open, intent-backed rows only.  Unslotted facts are
  searchable, but they are not profile inputs; documents expose their compact
  handle and triggers expose their description, never their private payload.
* ``history`` is an explicit, fact-only surface for closed rows and preserved
  generated legacy data.  Rejected rows are audit-only and must be requested
  explicitly.

This module is pure so the canonical reader, keyword projection, and vector
projection can share the same lifecycle and privacy gates.  Provider hits are
always candidates: callers still hydrate the authoritative row before
returning content.

**`LEDGER_INDEX_VERSION`** = `1`


## class `LedgerSearchSurface(str, Enum)`

- **`current`** = `'current'`
- **`history`** = `'history'`

## class `LedgerRowIndexState(str, Enum)`

- **`not_ledger`** = `'not_ledger'`
- **`open`** = `'open'`
- **`closed`** = `'closed'`

## Functions

### `ledger_kind_value(row: Any) -> str`

### `ledger_schema_is_current(row: Any) -> bool`

### `ledger_row_is_locked(row: Any) -> bool`

### `ledger_row_is_rejected(row: Any) -> bool`

### `ledger_row_has_restricted_sensitivity(row: Any) -> bool`

### `ledger_row_source_is_readable(row: Any) -> bool`

### `is_ledger_row_admissible(row: Any, *, uid: Optional[str], surface: LedgerSearchSurface, kinds: Collection[str] = LEDGER_SEARCH_KINDS, include_rejected: bool = False) -> bool`

Return whether one authoritative row may enter a ledger search.

The owner check is intentionally mandatory.  A missing owner, unknown
schema/kind, malformed lifecycle, locked/restricted source, or rejected
row on the default surface fails closed rather than being treated as a
permissive compatibility case.

### `ledger_row_index_state(row: Any) -> LedgerRowIndexState`

Classify metadata written to keyword/vector projections.

### `build_ledger_index_metadata(row: Any) -> dict[str, Any]`

Return non-content metadata shared by keyword and vector projections.

### `validate_ledger_kinds(kinds: Collection[str]) -> FrozenSet[str]`

## Internal functions

### `_value(row: Any, name: str, default: Any = None) -> Any`

### `_is_active_status(row: Any) -> bool`

### `_is_closed_status(row: Any) -> bool`

### `_is_processed(row: Any) -> bool`

### `_is_hidden_or_tombstoned(row: Any) -> bool`

### `_is_legacy_migrated(row: Any) -> bool`
