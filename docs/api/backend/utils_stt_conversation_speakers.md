# `utils.stt.conversation_speakers`

<small>`utils/stt/conversation_speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/conversation_speakers.py)</small>

Conversation-wide speaker resolution: one diarization over the whole conversation.

Capture diarizes piecewise. Live labels restart on every reconnect or provider
failover, and sync labels restart on every uploaded VAD chunk (<=300s), so the
allocator in speaker_identity.py hands one person a new ``speaker_id`` per piece.
A 3.6h pendant dinner measured 1874 speaker_ids for about five voices.

This module re-diarizes the finished conversation from per-segment voice
embeddings, so ``speaker_id`` means one voice for the whole conversation. It is
pure: no network, storage, or Firestore. The caller supplies the segments, the
embeddings it could compute, the manual receipt keys, and enrolled voiceprints.

Operating points were measured on real pendant audio (far-field, noisy
restaurants) embedded with the production wespeaker-resnet34 model, clips cut
from the stored chunks exactly as speaker_resolution.py cuts them (transcription
of the clips confirmed the alignment). Owner purity was scored with the owner's
enrolled voiceprint: across AHC 0.65-0.75 and absorb 0.50-0.65, no confident
owner clip left the owner's voice and at most 5 of about 1000 confident
non-owner clips joined it; at 0.80 the owner absorbed 106. At 0.70/0.60 the
1874-id dinner resolved to six participants and a two-person call with desktop
mic/system ground truth to exactly two. The Parakeet server's per-chunk 0.55 cut
(tuned on VoxConverse broadcast audio) is not what fragments these transcripts;
chunk-local numbering is.

**`RESOLUTION_VERSION`** = `2`

**`AHC_THRESHOLD`** = `CONVERSATION_CLUSTER.distance`

**`ANCHOR_SECONDS`** = `float(os.getenv('CONVERSATION_SPEAKER_ANCHOR_SECONDS', '30'))`

**`ABSORB_DISTANCE`** = `ABSORB.distance`

**`SIGNIFICANT_SECONDS`** = `float(os.getenv('CONVERSATION_SPEAKER_SIGNIFICANT_SECONDS', '10'))`

**`MIN_EMBED_SECONDS`** = `1.0`

**`VOICE_MATCH_THRESHOLD`** = `FINALIZE.distance`

**`OWNER_IDENTITY`** = `'user'`


## class `Identity`

Who a voice is: owner, person, or (anonymous_key) an unlabeled distinct voice.

Decorators: `dataclass(frozen=True)`

- **`is_user`** = `bool`
- **`person_id`** = `Optional[str]`
- **`anonymous_key`** = `Optional[int]`

### `token(self) -> str`

`@property`

## class `SpeakerResolution`

Decorators: `dataclass`

- **`speaker_ids`** = `Dict[str, int]`
- **`significant_speaker_ids`** = `List[int]`
- **`voice_identities`** = `Dict[int, Identity]`
- **`embedded_segments`** = `int`
- **`input_speaker_ids`** = `int`
- **`coverage`** = `float`
- **`stats`** = `Dict[str, Any]`
- **`contradicted_segment_ids`** = `Set[str]`
- **`match_scores`** = `List[dict]`
- **`voice_identity_statuses`** = `Dict[int, str]`
- **`voice_distances`** = `Dict[int, Dict[str, float]]`
- **`voice_centroids`** = `Dict[int, Any]`
- **`owner_voiceprint_available`** = `bool`

## class `_Cluster` *(internal)*

### `__init__(self, members: List[int])`

### `extend(self, other: '_Cluster') -> None`

## Functions

### `resolve_conversation_speakers(segments: Sequence[Any], embeddings: Mapping[str, Any], *, manual_speakers: Optional[Mapping[int, Identity]] = None, voiceprints: Optional[Mapping[str, Any]] = None, abstained_segment_ids: Optional[Set[str]] = None, embedding_seconds: Optional[Mapping[str, float]] = None, grouping: str = 'incumbent', provider_keys: Optional[Mapping[str, Tuple[str, int]]] = None, cross_scope_threshold: float = CROSS_SCOPE_CLUSTER.distance, grouping_deadline: float = float('inf')) -> Optional[SpeakerResolution]`

Resolve one speaker_id per voice across the whole conversation.

``embeddings`` maps segment id -> voice embedding for the segments the caller
could embed. ``manual_speakers`` is the receipt: speaker ids a person labeled.
Those ids survive as the ids of their voices (the commit re-applies the
receipt by id), segments sharing a labeled identity are one voice, and two
different labeled identities are never merged. ``voiceprints`` maps
``'user'`` or a person id to an enrolled embedding.

Returns None when no segment could be embedded: there is no voice evidence
to resolve with, and the caller keeps capture's ids.

### `significant_capture_speaker_ids(segments: Sequence[Any]) -> List[int]`

Participant ids when capture's own labels are trusted (one diarization scope).

## Internal functions

### `_seg(segment: Any, name: str, default: Any = None) -> Any`

### `_duration(segment: Any) -> float`

### `_unit_vector(vector: Any) -> Optional[np.ndarray]`

### `_cosine(a: np.ndarray, b: np.ndarray) -> float`

### `_constrained_clusters(indices: List[int], vectors: Mapping[int, np.ndarray], compatible: Callable[[_Cluster, _Cluster], bool], threshold: Callable[[_Cluster, _Cluster], float], deadline: float) -> List[_Cluster]`

Average linkage with transitive constraints; capped by the caller before entry.

Lance-Williams updates keep pair work quadratic. Forbidden pairs never enter
the heap; a new cluster is compatible only if every original constraint holds.

### `_coverage(eligible: Sequence[Any], vectors: Mapping[str, Any], manual_speakers: Mapping[int, Identity], abstained: Set[str]) -> float`
