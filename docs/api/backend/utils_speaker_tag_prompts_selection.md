# `utils.speaker_tag_prompts.selection`

<small>`utils/speaker_tag_prompts/selection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_tag_prompts/selection.py)</small>

Pure selection of a bounded daily set of speaker questions.

Owner checks use supplied pooled voice evidence nearest distance .50 and its
centroid representative, with one complete excerpt per conversation. Paid
person cards retain longest-run selection and the optional pinned prior.

**`PROMPT_WINDOW`** = `timedelta(hours=48)`

**`MIN_CLIP_SECONDS`** = `MIN_SECONDS`

**`MAX_CLIP_SECONDS`** = `MAX_SECONDS`

**`MAX_GAP_SECONDS`** = `1.5`

**`DEFAULT_LIMIT`** = `4`

**`MAX_PER_CONVERSATION`** = `2`

**`MAX_OWNER_CHECKS`** = `2`

**`MAX_SUGGESTED_PEOPLE`** = `5`

**`EXCERPT_CHARS`** = `160`


## class `_Run` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`speaker_id`** = `int`
- **`identity`** = `str`
- **`segment_ids`** = `Tuple[str, ...]`
- **`start`** = `float`
- **`end`** = `float`
- **`text`** = `str`

### `duration(self) -> float`

`@property`

## class `_Candidate` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`score`** = `float`
- **`prompt`** = `SpeakerTagPrompt`
- **`conversation`** = `Mapping[str, Any]`
- **`expected_text`** = `str`

## Functions

### `prompt_id(conversation_id: str, speaker_id: int, kind: SpeakerTagPromptKind) -> str`

### `speaker_id_of(segment: Mapping[str, Any]) -> int`

### `complete_owner_runs(conversation: Mapping[str, Any]) -> List[_Run]`

Partition eligible speech into complete, uncropped, source-consistent excerpts.

### `recent_person_ids(conversations: Iterable[Mapping[str, Any]]) -> List[str]`

### `run_voice_candidates(segments: Sequence[Mapping[str, Any]], segment_ids: Iterable[str]) -> Dict[str, dict]`

person_id -> best recorded voice candidate across a run's segments.

### `ranked_candidates(voice: Mapping[str, dict], recent: Sequence[str], *, people: Mapping[str, str], pinned: AbstractSet[str], exclude: AbstractSet[str]) -> List[SpeakerTagCandidate]`

By voice match when recorded (pinned first within a level), then the rest by recency.

### `select_prompts(conversations: Sequence[Mapping[str, Any]], *, now: datetime, owner_has_voice: bool, named_allowed: bool, answered: set, people: Mapping[str, str], recurring_uid: Optional[str] = None, recurring_profile_ids: Optional[AbstractSet[str]] = None, stored_people: Sequence[Mapping[str, Any]] = (), limit: int = DEFAULT_LIMIT, pinned: AbstractSet[str] = frozenset(), ignored: AbstractSet[str] = frozenset(), prior_enabled: bool = False, verify: Optional[Callable[[Mapping[str, Any], SpeakerTagPrompt, str], bool]] = None, max_verifications: int = 4, on_skip: Optional[Callable[[str], None]] = None, owner_evidence: Optional[Callable[[Mapping[str, Any], List[_Run]], Optional[Tuple[_Run, float]]]] = None) -> List[SpeakerTagPrompt]`

Return at most ``limit`` prompts, best first. ``people`` maps person id to name.

## Internal functions

### `_as_utc(value: Any) -> Optional[datetime]`

### `_identity(segment: Mapping[str, Any]) -> str`

### `_normalized_segments(conversation: Mapping[str, Any]) -> List[Dict[str, Any]]`

### `_manually_decided(conversation: Mapping[str, Any]) -> Tuple[set, set]`

### `_runs(segments: Sequence[Mapping[str, Any]], decided_segments: set, *, split_identity: bool = True) -> List[_Run]`

Maximal same-speaker, same-identity stretches with no other voice in between.

### `_clip_window(run: _Run) -> Tuple[float, float]`

### `_clip_overlaps_other_speaker(segments: Sequence[Mapping[str, Any]], run: _Run) -> bool`

### `_excerpt(text: str) -> str`

### `_eligible(conversation: Mapping[str, Any], now: datetime) -> Optional[datetime]`
