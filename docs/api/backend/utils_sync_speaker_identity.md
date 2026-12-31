# `utils.sync.speaker_identity`

<small>`utils/sync/speaker_identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/speaker_identity.py)</small>

Speaker identity for sync and the pusher's transcription shadow pass.

Keep this module independent of the sync pipeline's local VAD dependency.

**`_DEFAULT_DEPS`** = `SpeakerIdentityDependencies()`

**`USER_SELF_PERSON_ID`** = `'user'`


## class `SpeakerIdentityDependencies`

Allow the sync pipeline's existing test seams to reach shared logic.

Decorators: `dataclass(frozen=True)`

- **`users_db`** = `Any`
- **`get_user_name`** = `Any`
- **`usable_person_voiceprint`** = `Any`
- **`speaker_embedding_configured`** = `Any`
- **`collect_speaker_audio`** = `Any`
- **`extract_embedding_from_bytes`** = `Any`
- **`mean_embedding`** = `Any`
- **`compare_embeddings`** = `Any`
- **`select_speaker_match`** = `Any`
- **`detect_speaker_from_text`** = `Any`
- **`process_speaker_assigned_segments`** = `Any`
- **`speaker_decisions`** = `Any`
- **`logger`** = `Any`

## class `PersonEmbeddingsCache(dict)`

Batch-scoped candidate snapshot, including permission for text introductions.

### `__init__(self, named_allowed: bool)`

## Functions

### `build_person_embeddings_cache(uid: str, *, dependencies: SpeakerIdentityDependencies = _DEFAULT_DEPS) -> Dict[str, dict]`

Build a cache of person embeddings for speaker identification.

Loads the user's own speaker embedding and all people with stored embeddings.
Returns dict mapping person_id -> {embedding: np.ndarray, name: str}.

### `identify_speakers_for_segments(transcript_segments: List['TranscriptSegment'], audio_bytes: Optional[bytes], person_embeddings_cache: Dict[str, dict], uid: str, language: Optional[str] = None, *, owner_reserved: bool = False, dependencies: SpeakerIdentityDependencies = _DEFAULT_DEPS) -> None`

Identify speakers in transcript segments using voice embeddings and text detection.

Modifies segments in-place by assigning person_id and is_user fields.

Steps:
1. Voice embedding matching (requires audio_bytes, a non-empty cache, and
   HOSTED_SPEAKER_EMBEDDING_API_URL):
   For each speaker, pool distinct audio into bounded clips, average their
   embeddings, and match against person_embeddings_cache.
2. Text-based detection ("I am X") runs independently for all unmatched speakers.
3. Apply assignments via process_speaker_assigned_segments.
