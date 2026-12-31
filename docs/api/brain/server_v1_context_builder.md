# `server.v1.context_builder`

<small>`server/v1/context_builder.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/context_builder.py)</small>

Brain v1 context builder — a stable semantic map from heterogeneous
physical descriptors.

The builder follows the E2 ``jev`` pattern: raw sensor data never reaches
the LLM. Each build summarises the user's recent evidence into compact,
rounded descriptor aggregates per (evidence key, device), adds the current
map snapshot, and asks the model to *update* the map through one forced
tool call (``update_context_map``).

The model proposes; the stabilizer decides. Stability guarantees:

* **Alias resolution** — every proposed id is resolved through the
  aliases recorded on existing entities, so renames don't fork nodes.
* **Hysteresis** — changing an exclusive relationship (``located_in``,
  ``doing``) or a state's value needs ``CONFIRM_BUILDS`` consecutive
  proposals, or one proposal at ``STRONG_CONFIDENCE``.
* **Confidence floor** — proposals under ``MIN_CONFIDENCE`` are ignored.
* **Decay** — builder-owned relationships unconfirmed for ``REL_TTL_S``
  end; persons/activities/objects unseen for their TTL retire. Devices
  are seeded deterministically from the device registry, never by the
  LLM, and never decay.
* **Merges** require both entities to exist with the same kind.
* **Confirmed-fact precedence** — entities/relationships/states the user
  confirmed (see ``context.py``) are never mutated, contradicted, ended
  or retired by a proposal; they appear in the receipt as skipped
  ``confirmed_fact`` entries. A confirmed write supersedes through the
  normal context API, not the builder.

Builder memory (pending candidates, last summary) lives on a single
``system`` entity ``map:builder`` so it survives restarts and is
auditable through the normal context tables.

**`ESTIMATOR`** = `'context-builder/1'`

**`SOURCE`** = `'context-builder'`

**`BUILDER_ENTITY`** = `'map:builder'`

**`KINDS`** = `('person', 'place', 'device', 'activity', 'object')`

**`EXCLUSIVE_PREDICATES`** = `{'located_in', 'doing'}`

**`ENTITY_TTL_S`** = `{'person': 7 * 86400.0, 'activity': 86400.0, 'object': 7 * 86400.0, 'place': 30 * 86400.0}`

**`MIN_CONFIDENCE`** = `0.5`

**`STRONG_CONFIDENCE`** = `0.85`

**`CONFIRM_BUILDS`** = `2`

**`REL_TTL_S`** = `1800.0`

**`STATE_TTL_S`** = `1800.0`

**`DEFAULT_WINDOW_S`** = `900.0`

**`MAX_EVIDENCE_ROWS`** = `3000`

**`MAX_AGGREGATES`** = `80`

**`MAX_FIELDS`** = `12`

**`_DEFAULT_MODEL`** = `'gpt-4o-mini'`

**`INPUT_KEEP`** = `12000`

**`PROPOSAL_KEEP`** = `8000`

**`_MAC_RE`** = `re.compile('(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}', re.I)`

**`_UUID_RE`** = `re.compile('[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', re.I)`

**`_FP_ATTR_KEYS`** = `('mac', 'mac_address', 'bluetooth_address', 'bt_mac', 'wifi_mac', 'bssid', 'uuid', 'serial', 'hostname')`

**`DESCRIPTOR_KEY`** = `'context.descriptors.v1'`

**`MAX_SCENES`** = `12`

**`_SENSOR_HINTS`** = `(('radar', 'radar'), ('csi', 'csi'), ('wifi', 'wifi'), ('ble', 'ble'), ('imu', 'imu'), ('motion', 'motion'), ('activity'`

**`_TASK_SENSORS`** = `({'task': 'occupancy', 'need': 'any', 'sensors': ['radar', 'csi', 'motion'], 'detail': 'room/place occupied — radar/CSI `

**`_SYSTEM_PROMPT`** = `'You are the MAP BUILDER model in a Thoth deployment. The system: edge\nnodes (the user\'s registered devices) sample ra`


## class `_Memory` *(internal)*

Builder memory persisted on the ``map:builder`` system entity.

### `__init__(self, db: Session, user_id: int)`

### `confirm(self, slot: str, candidate: Any, confidence: float) -> bool`

True when ``candidate`` may replace the current value of
``slot`` (strong proposal or confirmed across builds).

### `clear(self, slot: str) -> None`

### `save(self, summary: str, now: float, *, bundle: Optional[Dict[str, Any]] = None, proposal: Optional[Dict[str, Any]] = None) -> None`

## class `RebuildRequest(BaseModel)`

- **`window_s`** = `float`
- **`dry_run`** = `bool`

## Functions

### `map_snapshot(db: Session, user_id: int, now: Optional[float] = None) -> Dict[str, Any]`

### `seed_devices(db: Session, user_id: int, now: float, *, with_edges: bool = True) -> List[str]`

Devices come from the registry, not the LLM — stable anchors.

MAC and hostname join the alias set so a fingerprint (``aa:bb:…``,
``rpi-e1``) proposed by either model resolves onto the registered
``device:<uuid>`` anchor instead of forking a second entity.
``with_edges`` also seeds ownership/placement edges — skipped on
dry-run builds so a preview writes no relationship rows.

### `build_bundle(db: Session, user_id: int, now: float, window_s: float = DEFAULT_WINDOW_S) -> Dict[str, Any]`

### `apply_map_update(db: Session, user_id: int, update: Dict[str, Any], now: Optional[float] = None, *, bundle: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Apply a proposed update with alias resolution, hysteresis and
decay. Returns a receipt of what changed and what is pending.
``bundle`` is retained on the builder entity alongside the proposal
so both sides of the last build stay auditable.

### `decay(db: Session, user_id: int, now: float) -> Dict[str, List[Any]]`

### `local_update(bundle)`

### `run_build(db: Session, user_id: int, *, now: Optional[float] = None, window_s: float = DEFAULT_WINDOW_S, dry_run: bool = False, llm: Optional[LLMFn] = None) -> Dict[str, Any]`

### `grouped_map(db: Session, user_id: int, now: Optional[float] = None) -> Dict[str, Any]`

### `async get_context_map(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/map')`

The stable semantic map: persons, places, devices, activities,
objects + active relationships/states + builder status.

### `async rebuild_context_map(body: RebuildRequest = RebuildRequest(), current_user: User = Depends(get_scoped_principal('context:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/rebuild')`

Run one builder pass now over the last ``window_s`` of evidence.

### `build_due_users(session_factory, now: Optional[float] = None) -> List[int]`

One scheduler tick: build for every user with fresh evidence.

### `async context_builder_loop(session_factory) -> None`

## Internal functions

### `_round(v: Any) -> Any`

### `_numeric_leaves(value: Any, prefix: str = '') -> Iterable[Tuple[str, float]]`

### `_aggregate(rows: List[ContextEvidence]) -> List[Dict[str, Any]]`

### `_entity_attrs(entity: ContextEntity) -> Dict[str, Any]`

### `_live_entities(db: Session, user_id: int) -> List[ContextEntity]`

### `_active_relationships(db: Session, user_id: int, now: float) -> List[ContextRelationship]`

### `_active_states(db: Session, user_id: int, now: float) -> List[ContextState]`

### `_norm_mac(value: Any) -> Optional[str]`

Canonical MAC (lowercase, ``:`` separators) or None.

### `_fingerprints(*values: Any) -> List[str]`

Fingerprint keys for a ref/attr value: mac:/uuid:/name:/id:.

### `_device_fp_index(db: Session, user_id: int) -> Dict[str, str]`

fingerprint -> canonical entity_key, from the live map (device
kind only — persons/places sharing a hostname is not a match) plus
the registry (so unseeded ``device:<uuid>`` anchors still resolve).

### `_resolve_device(fp_idx: Dict[str, str], *refs: Any) -> Optional[str]`

Best-effort map of a device ref (id, uuid, MAC, hostname, beacon
id, name) onto the canonical entity_key — None when nothing matches.

### `_devices(db: Session, user_id: int) -> List[Dict[str, Any]]`

The device registry, keyed by the map entity id each scene's
`device` uuid joins to — so the model always knows which physical
machine a uuid is (name, type, MAC, hardware) and can tell a
registered node from an unknown emitter seen only in scans.

### `_norm_name(v: Any) -> str`

### `_spaces(db: Session, user_id: int) -> List[Dict[str, Any]]`

The user-drawn spatial layer (spaces/zones/placements) —
`place:` entities carry inferred layout; THIS is the authoritative
UI-edited layout. Placements reference devices by entity id so the
model can join them to the registry and scan anchors.

### `_anchor_emitters(scenes: List[Dict[str, Any]], devices: List[Dict[str, Any]]) -> None`

Tag scan emitters that match the device registry — a `thoth-*`
beacon name, a matching MAC/BSSID, or a matching hostname aliases
the emitter onto its `device:<uuid>` entity (known:true, ref) so
'devices in the room' separates account hardware from strangers.
Mutates scenes in place.

### `_scenes(rows: List[ContextEvidence], now: float) -> List[Dict[str, Any]]`

Latest node uplink per device → textual cues (scene line, per-
sensor sentences + cues, predictions) PLUS the physical descriptors
(fields mean/min/max, emitter scans) — the numeric evidence the
model needs for judgements like "radar flat → room empty".

### `_sensor_class(name: Any) -> Optional[str]`

### `_sensor_inventory(rows: List[ContextEvidence], scenes: List[Dict[str, Any]], now: float) -> List[Dict[str, Any]]`

Sensor classes actually producing data in the window, per device —
evidence keys AND the node's self-reported scene sensor entries.
Value = freshest age in seconds.

### `_capabilities(sensors: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

For each task: is at least one acceptable sensor class live in the
window — and if not, what would enable it.

### `_reference(db: Session, user_id: int) -> Dict[str, Any]`

Built-in dataset priors + the user's own labeled descriptor
baselines (node-uploaded ``calibration/v1`` docs — ``sleep``,
``empty_room``, …). Agents compare a live window's per-field stats
against a matching label the same way they use the priors.

### `_map_tool_schema() -> Dict[str, Any]`

### `_llm_update(bundle: Dict[str, Any], *, usage_out: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Forced tool call — returns the parsed proposal.

``usage_out``, when supplied, is filled with metering fields for the
inference ledger.

### `_alias_index(entities: List[ContextEntity]) -> Dict[str, str]`

### `_resolve(idx: Dict[str, str], key: Optional[str]) -> Optional[str]`

### `_upsert_entity(db: Session, user_id: int, raw: Dict[str, Any], now: float) -> Optional[ContextEntity]`

### `_touch(db: Session, user_id: int, keys: Iterable[str], now: float) -> None`

### `_new_rel(db: Session, user_id: int, s: str, p: str, o: str, conf: float, now: float) -> ContextRelationship`

### `_interval_s() -> float`
