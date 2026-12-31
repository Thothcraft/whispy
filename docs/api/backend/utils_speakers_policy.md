# `utils.speakers.policy`

<small>`utils/speakers/policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/policy.py)</small>

One versioned speaker policy; distances are cosine distances, never similarities.

The table is an operating-point calibration, not an empirical posterior fit. Its
anchors preserve existing accept boundaries. Retuning requires a new version and
held-out calibration data; callers must not turn a roster prior into a voice label.

**`POLICY_VERSION`** = `'wespeaker-operating-points-v2'`

**`LIVE`** = `OperatingPoint(0.65)`

**`FINALIZE`** = `OperatingPoint(float(os.getenv('CONVERSATION_SPEAKER_VOICE_MATCH_THRESHOLD', '0.50')))`

**`CONTINUITY`** = `OperatingPoint(0.35)`

**`CROSS_SCOPE_CLUSTER`** = `OperatingPoint(0.6)`

**`CROSS_EPOCH`** = `FINALIZE`

**`ONLINE_CLUSTER`** = `OperatingPoint(float(os.getenv('SPEAKER_CLUSTERING_THRESHOLD', '0.60')))`

**`PARAKEET_CLUSTER`** = `OperatingPoint(float(os.getenv('PARAKEET_SPEAKER_CLUSTERING_THRESHOLD', '0.60')))`

**`BATCH_CLUSTER`** = `OperatingPoint(float(os.getenv('PARAKEET_SPEAKER_AHC_THRESHOLD', '0.55')), inclusive=True)`

**`CONVERSATION_CLUSTER`** = `OperatingPoint(float(os.getenv('CONVERSATION_SPEAKER_AHC_THRESHOLD', '0.70')), inclusive=True)`

**`ABSORB`** = `OperatingPoint(float(os.getenv('CONVERSATION_SPEAKER_ABSORB_DISTANCE', '0.60')))`

**`OWNER_NEAR_MISS_DISTANCE`** = `0.7`

**`MATCH_MARGIN`** = `0.1`

**`MIN_EVIDENCE_SECONDS`** = `5.0`

**`MAX_CLIPS`** = `3`

**`SIMILARITY_FLOOR`** = `0.3`

**`ROSTER_PRIOR`** = `0.1`

**`ENROLLED_PERSON`** = `LIVE`

**`SURPLUS_MERGE`** = `CROSS_SCOPE_CLUSTER`

**`SURPLUS_RATIO`** = `2`

**`NEAR_FIELD_GAP_DB`** = `10.0`

**`NEAR_FIELD_MIN_CLIPS`** = `3`

**`NEAR_FIELD_MIN_DBFS`** = `-40.0`

**`CALIBRATION`** = `((0.0, 1.0), (0.35, 0.98), (0.4, 0.95), (0.5, 0.9), (0.55, 0.85), (0.6, 0.8), (0.65, 0.75), (0.7, 0.65), (0.85, 0.3), (1`


## class `OperatingPoint`

Decorators: `dataclass(frozen=True)`

- **`distance`** = `float`
- **`inclusive`** = `bool`

### `accepts(self, distance: float) -> bool`

## Functions

### `probability(distance: float) -> float`

### `band(value: float) -> Literal['confident', 'likely', 'unknown']`
