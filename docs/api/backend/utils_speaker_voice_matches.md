# `utils.speaker_voice_matches`

<small>`utils/speaker_voice_matches.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_voice_matches.py)</small>

Read-only, deadline-bounded historical matches using cached voice evidence.

**`LOOKBACK`** = `timedelta(days=30)`

**`MAX_CONVERSATIONS`** = `25`

**`MAX_MATCHES`** = `5`

**`SCAN_SECONDS`** = `3.0`

**`T`** = `TypeVar('T')`


## Functions

### `async find_person_voice_matches(uid: str, person_id: str) -> VoiceMatchesResponse`

## Internal functions

### `async _read(executor: ThreadPoolExecutor, call: Callable[[], T], deadline: float) -> T`

### `_started_at(conversation: dict) -> datetime | None`

### `_ignored_voices(uid: str) -> set`

### `_recent_conversations(uid: str, now: datetime) -> list[dict]`

### `_conversation_matches(uid: str, conversation: dict, person_id: str, voiceprint: np.ndarray, ignored: set, deadline: float, limit: int, competitors: dict[str, np.ndarray]) -> list[VoiceMatch]`

One storage worker; never compute embeddings, download audio, or write.

### `_competing_voiceprints(uid: str) -> dict[str, np.ndarray]`

Called only after the request entitlement; include owner and usable people.
