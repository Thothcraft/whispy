# `utils.memory.non_active_route_audit`

<small>`utils/memory/non_active_route_audit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/non_active_route_audit.py)</small>

## class `NonActiveRouteAuditEvidence(BaseModel)`

- **`model_config`** = `ConfigDict(validate_assignment=True)`
- **`uid`** = `str`
- **`outcome_id`** = `str`
- **`route`** = `NonActiveRoute`
- **`source_ids`** = `List[str]`
- **`terminal_outcome`** = `str`
- **`run_id`** = `str`
- **`patch_id`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`remediation_state`** = `str`
- **`preserved`** = `bool`
- **`observable_loss`** = `bool`
- **`accounted`** = `bool`
- **`default_long_term_visible`** = `bool`

## class `NonActiveRouteAuditReport(BaseModel)`

- **`model_config`** = `ConfigDict(validate_assignment=True)`
- **`uid`** = `str`
- **`status`** = `str`
- **`total_accounted_outcomes`** = `int`
- **`counts_by_route`** = `Dict[str, int]`
- **`evidence`** = `List[NonActiveRouteAuditEvidence]`
- **`missing_source_ids`** = `List[str]`
- **`red_reasons`** = `List[str]`

## Functions

### `build_non_active_route_audit_report(uid: str, route_docs: Iterable[PersistedNonActiveRouteOutcome | Dict[str, Any]], *, expected_source_ids: Optional[Iterable[str]] = None) -> NonActiveRouteAuditReport`

Summarize non-active route-store docs for no-silent-data-loss/benchmark audits.

This helper intentionally consumes already-fetched route-store documents rather than
querying Firestore directly, so it can be reused by admin reports, offline benchmark
harnesses, and unit tests without changing the default Long-term read path.

### `fetch_non_active_route_audit_report(uid: str, *, run_id: Optional[str] = None, expected_source_ids: Optional[Iterable[str]] = None, db_client: Any = db) -> NonActiveRouteAuditReport`

Fetch route-store docs and build the memory non-active no-silent-loss audit report.

## Internal functions

### `_empty_audit_evidence() -> List['NonActiveRouteAuditEvidence']`

### `_coerce_route_doc(raw_doc: PersistedNonActiveRouteOutcome | Dict[str, Any]) -> PersistedNonActiveRouteOutcome`

### `_remediation_state(outcome: PersistedNonActiveRouteOutcome) -> str`

### `_preserved(outcome: PersistedNonActiveRouteOutcome) -> bool`

### `_observable_loss(outcome: PersistedNonActiveRouteOutcome) -> bool`

### `_fetch_non_active_route_docs(uid: str, *, run_id: Optional[str], db_client: Any) -> List[Dict[str, Any]]`
