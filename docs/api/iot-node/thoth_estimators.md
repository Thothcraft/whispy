# `thoth.estimators`

<small>`thoth/estimators.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/estimators.py)</small>

Node-side context estimators — observations → versioned state keys
(contract §4/§8).

``EstimatorHub`` consumes the observation stream the daemon already
fans out (``emit_observation``), runs small deterministic estimators,
and yields ``context.state.v1`` entries: canonical keys with
``estimator``, ``confidence``, ``evidence_ids`` back-references and a
monotonic ``version`` per key so consumers can detect stale state.

Phase 7 scope:

- ``presence.radio.v1`` — BLE subjects heard recently (radio presence
  only — a device on air is not a person in the room)
- ``occupancy.v1``    — enrolled-subject presence → occupied|empty|unknown
- ``activity.motion.v1`` — ``imu.window.v1`` variance → still|moving
- ``location.zone.v1`` — probabilistic RSSI fingerprinting: each zone
  keeps a per-anchor Gaussian (mean/std/count) learned over a
  calibration window and merged across repeated calibrations; a window
  is scored by per-anchor log-likelihood, zones compared via a softmax
  posterior, and the estimate abstains (``zone=None``) when every zone
  is implausible or the posterior is ambiguous — RADAR-style
  fingerprinting rather than single-snapshot nearest-match.

**`_SCHEMA_STATE`** = `'context.state.v1'`


## class `_State` *(internal)*

One versioned context-state entry (key + evidence links).

### `__init__(self, key: str, entity_id: str, estimator: str)`

### `apply(self, value: Any, confidence: float, evidence: List[str], ts: float) -> bool`

Bump the version only on real transitions — consumers use it
to detect change, so heartbeats must not churn it.

### `to_dict(self) -> Dict[str, Any]`

## class `EstimatorHub`

Feeds observations to estimators; states() is the current view.

Thread-safe: consume() is called from ``emit_observation`` (any
producer thread), tick() from the SMA loop, states() from the API.

- **`_OCC_WINDOW_S`** = `120.0`
- **`_ZONE_TTL_S`** = `120.0`
- **`_CAL_WINDOW_S`** = `120.0`
- **`_MIN_STD_DB`** = `2.0`
- **`_MISS_PENALTY`** = `2.0`
- **`_MIN_SCORE`** = `-8.0`
- **`_MIN_POSTERIOR`** = `0.4`
- **`_ANON_PREFIX`** = `'device:ble:'`

### `__init__(self, device_id: str, fingerprints_path: Optional[Path] = None)`

### `consume(self, obs: Dict[str, Any]) -> List[Dict[str, Any]]`

Every emitted observation flows through here. Returns the
context states whose version bumped — the daemon uplinks them
as ``context.state.v1`` observations.

### `tick(self, now: Optional[float] = None) -> List[Dict[str, Any]]`

Periodic re-eval — sources going silent produce no new
observations, so decay (empty space, stale zone) only shows up
here. Called from the SMA loop.

### `calibrate_zone(self, zone: str) -> Optional[Dict[str, Any]]`

Fold the recent per-subject RSSI samples into ``zone``'s
fingerprint — per anchor a Gaussian {mean, std, count} merged
across repeated calibrations (Chan's parallel variance), so
recalibrating a zone refines rather than replaces its
distribution.

### `fingerprints(self) -> Dict[str, Dict[str, Any]]`

### `states(self) -> List[Dict[str, Any]]`

### `state_for(self, key: str, subject: Optional[str] = None) -> Optional[Dict[str, Any]]`

Latest state for ``key`` — per-subject motion keys resolve by
``subject`` (or return the freshest when omitted/ambiguous).

**Internal methods**

### `_load_fp(self) -> Dict[str, Dict[str, float]]`

### `_save_fp(self) -> None`

### `_fp_stats(v: Any) -> Dict[str, float]`

`@staticmethod`

Normalize a fingerprint entry — legacy scalar means or the
current ``{mean,std,count}`` distribution form.

### `_eval_occupancy(self, now: float, changed: Optional[List[Dict[str, Any]]] = None) -> None`

occupied ⟸ ≥1 *enrolled* subject seen recently.

### `_eval_motion(self, subject: str, now: float, changed: Optional[List[Dict[str, Any]]] = None) -> None`

imu.window.v1 → stationary|moving from per-axis variance,
partitioned per subject — never mix windows across people.

### `_eval_zone(self, now: float, changed: Optional[List[Dict[str, Any]]] = None) -> None`

Zone posterior by Gaussian RSSI fingerprinting — the mean
fresh RSSI per anchor is scored against each zone's calibrated
per-anchor Gaussian (log-likelihood, mean over observed
anchors, penalized for anchors that went silent), softmaxed
into a posterior. The estimate abstains when the best zone is
implausible (score below _MIN_SCORE) or ambiguous (posterior
below _MIN_POSTERIOR).
