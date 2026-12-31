# `thoth.context_uplink`

<small>`thoth/context_uplink.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/context_uplink.py)</small>

Context uplink — sensor descriptors, predictions and metadata to Brain
at a configurable rate and detail level.

Config (``~/.thoth/config.json`` → ``context``)::

    {"enabled": true, "rate_s": 60, "detail": "descriptors",
     "text": {"speech": true, "person": true, "face": true}}

* ``minimal``      — latest prediction per model + estimator states.
* ``descriptors``  — + per-sensor physical + textual descriptors
                     (default; ``scene`` = one line for the whole node).
* ``full``         — + radio scan emitters, room/metadata summary.

Textual cues come from :class:`whispy.textual.TextualDescriber` — rule
sentences for every sensor plus tiny on-device models where installed
(whisper-stt transcript, person count, face identity). Set a ``text``
flag to false to skip that model.

Each emission is one ``context.descriptors.v1`` observation on the
existing durable spool → ``observation_batch`` WS path, so delivery is
idempotent and survives reconnects. Brain's context builder consumes
these as evidence; raw frames never leave the node.

**`SCHEMA`** = `'context.descriptors.v1'`

**`GEO_SCHEMA`** = `'location.geo.v1'`

**`DETAIL_LEVELS`** = `('minimal', 'descriptors', 'full')`

**`MIN_RATE_S`** = `5.0`

**`MAX_RATE_S`** = `3600.0`


## class `ContextUplink`

Rate-limited builder of ``context.descriptors.v1`` observations.

### `__init__(self, get_config: Callable[[], Mapping[str, Any]], device_id: str, clock: Callable[[], float] = time.time, describer_factory: Optional[Callable[[Dict[str, Any]], Any]] = None)`

### `config(self) -> Dict[str, Any]`

`@property`

### `describer(self, text_cfg: Dict[str, Any]) -> Any`

Persistent describer (model caches + rate limits survive
ticks); rebuilt only when the text flags change.

### `due(self, now: Optional[float] = None) -> bool`

### `build(self, *, window: Any = None, predictions: Optional[List[Mapping[str, Any]]] = None, estimates: Optional[List[Mapping[str, Any]]] = None, room: Optional[Mapping[str, Any]] = None, geo: Optional[Mapping[str, Any]] = None, now: Optional[float] = None) -> Dict[str, Any]`

### `maybe_emit(self, emit: Callable[[Observation], Any], **kwargs: Any) -> Optional[Dict[str, Any]]`

### `status(self) -> Dict[str, Any]`

**Internal methods**

### `_geo_observation(self, value: Dict[str, Any], now: float) -> Optional[Observation]`

A location.geo.v1 evidence row mirroring the uplink's
location block — so it lands in Brain's descriptor aggregates
as well as the scene.

## Functions

### `normalize_config(raw: Optional[Mapping[str, Any]]) -> Dict[str, Any]`
