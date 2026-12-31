# `server.v1.context`

<small>`server/v1/context.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/context.py)</small>

Brain v1 context API — entities, relationships, evidence, state, events.

The context model (Architecture §30–§35): entities are canonical objects,
relationships are subject–predicate–object edges with validity windows,
evidence wraps observations/predictions with provenance (predictions are
evidence, never truth), states are derived statements with evidence links,
and events are the discrete transitions emitted when a state changes.

All rows are user-scoped — tenant isolation everywhere.

**`_CONFIRMED_SOURCES`** = `('user', 'confirmed', 'manual')`

**`_TRANSITION_TYPES`** = `{'entered', 'exited', 'changed'}`

**`EVIDENCE_SAMPLE_INTERVAL_S`** = `{'ble.rssi.v1': 60.0, 'radio.ble.v1': 60.0, 'radio.wifi.v1': 60.0, 'radio.csi.v1': 60.0, 'activity.motion.v1': 60.0, 'bl`

**`_EVIDENCE_CACHE_MAX`** = `100000`


## class `EntityIn(BaseModel)`

- **`id`** = `str`
- **`kind`** = `str`
- **`name`** = `Optional[str]`
- **`attributes`** = `Dict[str, Any]`

## class `RelationshipIn(BaseModel)`

- **`subject`** = `str`
- **`predicate`** = `str`
- **`object`** = `str`
- **`valid_from`** = `Optional[float]`
- **`valid_until`** = `Optional[float]`
- **`confidence`** = `float`
- **`source`** = `str`
- **`provenance`** = `Dict[str, Any]`
- **`allow_unresolved`** = `bool`

## class `EvidenceIn(BaseModel)`

- **`key`** = `str`
- **`value`** = `Any`
- **`timestamp`** = `Optional[float]`
- **`external_id`** = `Optional[str]`
- **`source_id`** = `str`
- **`device_id`** = `str`
- **`prediction_id`** = `str`
- **`observation_id`** = `str`
- **`model_id`** = `str`
- **`model_version`** = `str`
- **`confidence`** = `Optional[float]`
- **`execution_class`** = `str`
- **`provenance`** = `Dict[str, Any]`

## class `StateIn(BaseModel)`

Estimator output. The generic store knows value changed/unchanged;
semantic transition type (entered/exited) is supplied by the estimator
or a registered context schema — never guessed from value strings.

- **`key`** = `str`
- **`value`** = `Any`
- **`entity_id`** = `str`
- **`confidence`** = `float`
- **`since`** = `Optional[float]`
- **`valid_until`** = `Optional[float]`
- **`evidence_ids`** = `List[str]`
- **`estimator`** = `str`
- **`transition`** = `Optional[str]`

## Functions

### `is_confirmed_source(source: Optional[str]) -> bool`

True when ``source``/``estimator`` is a reserved confirmed marker
(``user``, ``confirmed``, ``manual`` — bare or ``<prefix>/…``/``:…``).

### `entity_is_confirmed(entity: Optional[ContextEntity]) -> bool`

### `rel_is_confirmed(rel: ContextRelationship) -> bool`

### `async list_entities(kind: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/entities')`

### `apply_entity(db: Session, user_id: int, body: EntityIn) -> ContextEntity`

Upsert one entity row — shared by the REST endpoint and the
context-form (LLM) submission path so both enforce identical
semantics.

### `async upsert_entity(body: EntityIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/entities', status_code=201)`

### `async delete_entity(entity_key: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/entities/{entity_key}')`

### `async list_relationships(subject: Optional[str] = None, predicate: Optional[str] = None, active_only: bool = False, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/relationships')`

### `apply_relationship(db: Session, user_id: int, body: RelationshipIn) -> ContextRelationship`

Create one relationship row — shared validation for REST and
context-form submissions.

### `async create_relationship(body: RelationshipIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/relationships', status_code=201)`

### `async end_relationship(rel_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/relationships/{rel_id}')`

End a relationship (sets valid_until) — history is preserved.

### `async ingest_evidence(body: Any = Body(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/evidence', status_code=201)`

Ingest one evidence item or a batch (``{"items": [...]}``).

### `evidence_sample_ok(user_id: int, key: str, device_id: str, timestamp: float, subject: str = '') -> bool`

Reserve one sample per event-time bucket; bounded process-local cache.

### `evidence_sample_release(user_id: int, key: str, device_id: str, timestamp: float, subject: str = '') -> None`

A rejected/rolled-back row must not reserve a bucket indefinitely.

### `apply_evidence_items(db: Session, user_id: int, items: List[Any]) -> List[ContextEvidence]`

Insert evidence rows with external_id idempotency — shared by
the REST endpoint and context-form submissions.

### `async list_evidence(key: Optional[str] = None, source_id: Optional[str] = None, since: Optional[float] = None, limit: int = Query(default=200, le=1000), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/evidence')`

### `async get_state(key: Optional[str] = None, entity_id: Optional[str] = None, active_only: bool = False, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/state')`

### `async upsert_state(body: StateIn, current_user: User = Depends(get_scoped_principal('context:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/state')`

Upsert an estimator's derived state; emits a ContextEvent on change.

``since`` resets on every actual value transition and is preserved when
the value is unchanged. Transition semantics are generic — the store
knows changed/unchanged; estimators may supply ``transition``
(entered|exited|changed) for schema-aware event typing.

### `apply_state(db: Session, user_id: int, body: StateIn) -> ContextState`

State upsert + transition event + automation evaluation — the
same path the REST endpoint uses, callable by the context-form
submission pipeline.

### `async list_events(key: Optional[str] = None, since: Optional[float] = None, limit: int = Query(default=200, le=1000), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/events')`

### `async context_snapshot(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/snapshot')`

Current context: live entities + relationships valid now +
non-expired states. History is available via the list endpoints.

## Internal functions

### `_confirmed_conflict(detail: str, **extra: Any) -> HTTPException`

### `_evidence_bucket(user_id: int, key: str, device_id: str, timestamp: float, subject: str = '')`
