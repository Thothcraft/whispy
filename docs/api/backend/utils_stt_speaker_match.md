# `utils.stt.speaker_match`

<small>`utils/stt/speaker_match.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/speaker_match.py)</small>

Decision policy for matching a voice clip against enrolled voiceprints.

Kept free of network and scipy imports so the listen socket, the sync pipeline and
their tests can share one implementation of "is this the enrolled speaker?" without
pulling in the embedding client. Distances are cosine distances as produced by
`utils.stt.speaker_embedding.compare_embeddings`.

**`SPEAKER_MATCH_THRESHOLD`** = `LIVE.distance`

**`SPEAKER_MATCH_MARGIN`** = `MATCH_MARGIN`

**`SPEAKER_MATCH_MIN_EVIDENCE_SECONDS`** = `MIN_EVIDENCE_SECONDS`

**`SPEAKER_MATCH_MAX_CLIPS`** = `MAX_CLIPS`

**`OWNER_NEAR_MISS_THRESHOLD`** = `OWNER_NEAR_MISS_DISTANCE`

**`PINNED_NEAR_MISS_DISTANCE_BAND`** = `0.05`

**`PINNED_NEAR_MISS_MARGIN_BAND`** = `0.04`

**`MATCH_LEVEL_STEP`** = `0.1`

**`VOICE_CANDIDATE_LIMIT`** = `3`


## class `SpeakerMatchDecision`

Outcome of comparing one query voiceprint against enrolled candidates.

`person_id` is set only on an accept. `best_id` and both distances are populated
whenever at least one candidate existed, so callers can log the near-misses that
a bare boolean would hide.

Decorators: `dataclass(frozen=True)`

- **`person_id`** = `Optional[str]`
- **`best_id`** = `Optional[str]`
- **`best_distance`** = `float`
- **`runner_up_distance`** = `float`
- **`owner_contended`** = `bool`

### `accepted(self) -> bool`

`@property`

## Functions

### `select_speaker_match(distances: Mapping[str, float], *, threshold: float = SPEAKER_MATCH_THRESHOLD, margin: float = SPEAKER_MATCH_MARGIN) -> SpeakerMatchDecision`

Pick the enrolled speaker a query belongs to, or nobody.

Accepts the nearest candidate when its distance is strictly below `threshold`
and, if there is a runner-up, the runner-up is at least `margin` farther away.
NaN distances (zero-norm embeddings) never match. Ties keep insertion order.

### `group_epoch_voices(centroids: Mapping[int, Any], scopes: Mapping[int, str], evidence_seconds: Mapping[int, float], *, distance: Callable[[Any, Any], float]) -> dict[int, int]`

Group live owner competitors, never storage IDs or unnamed display labels.

Require five extracted seconds on both sides, a clear shared-policy margin,
and agreement with every peer. Epoch identity itself supplies no evidence;
short owner-continuity accepts cannot merge acoustic competition.

### `owner_near_miss(decision: SpeakerMatchDecision) -> bool`

A clear owner runner-up gap with insufficient distance evidence to accept.

Live callers keep this voice pending for fresh audio or finished-conversation
resolution. No identity is assigned, and existing evidence/model budgets stay
in force. Contention and ordinary margin rejections remain separate abstentions.

### `arbitrate_owner_matches(distances: Mapping[SpeakerKey, Mapping[str, float]], decisions: Mapping[SpeakerKey, SpeakerMatchDecision], *, margin: float = SPEAKER_MATCH_MARGIN, owner_reserved: bool = False, voice_groups: Optional[Mapping[SpeakerKey, SpeakerKey]] = None, voice_scopes: Optional[Mapping[SpeakerKey, str]] = None, evidence_seconds: Optional[Mapping[SpeakerKey, float]] = None) -> dict[SpeakerKey, SpeakerMatchDecision]`

Require an owner claim to beat the other *voices*, not just other prints.

The single-print cold start has no enrolled runner-up. Distinct voices measured
at 0.631/0.645 both passed 0.65 in production. Compare all evidenced voices,
including ones just outside the acceptance threshold, before publishing any
owner decision. A lone/uncontested owner retains the calibrated operating
point; a tie accepts neither. A manual owner reserves the identity outright.

Callers supply one row per diarized voice with sufficient audio, retain those
rows for live re-arbitration, and project withdrawn accepts onto old segments.
Short continuity voices with known scopes defer cross-scope competition until
both reach the grouping evidence floor; same-scope competition remains active.
This never promotes a failed voiceprint decision or guesses a second identity.

### `mean_embedding(embeddings: Sequence[np.ndarray[Any, Any]]) -> np.ndarray[Any, Any]`

Length-normalised centroid of (1, D) embeddings, returned as (1, D).

Averaging a few short clips of one diarized speaker before comparing beat both
single-clip and majority-vote decisions in the offline bench; the mean is
renormalised so cosine distance to it behaves like distance to one clip.

### `match_level(distance: float, *, threshold: float = SPEAKER_MATCH_THRESHOLD) -> Optional[int]`

### `pinned_near_miss(decision: SpeakerMatchDecision, pinned: Any, *, threshold: float = SPEAKER_MATCH_THRESHOLD, margin: float = SPEAKER_MATCH_MARGIN) -> Optional[str]`

The pinned person a rejected decision nearly accepted, else None. Accepts never change.

### `voice_candidates(distances: Mapping[str, float], decision: SpeakerMatchDecision, pinned: Any, *, exclude: Sequence[str] = ()) -> list[dict]`

Up to three people this voice resembles, closest first and pinned first within a level.

The pinned near-miss, if any, carries ``suggest: True``. Persisted on unlabeled
segments for the suggestion card; never an identity decision.
