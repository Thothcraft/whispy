# `utils.speaker_tag_prompts.service`

<small>`utils/speaker_tag_prompts/service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_tag_prompts/service.py)</small>

Speaker tag prompts: a bounded daily set and atomic manual answers.

Owner checks bind one complete played excerpt, consume a durable conversation
quota and never grant enrollment consent. Paid naming cards retain the existing
manual tagging and quality-gated, preference-controlled teaching behavior.

**`SHOW_COOLDOWN`** = `timedelta(hours=20)`

**`DISMISSED_COOLDOWN`** = `timedelta(days=7)`

**`DISMISSALS_BEFORE_BACKOFF`** = `3`

**`EMPTY_RECHECK`** = `timedelta(hours=2)`

**`RECENT_CONVERSATION_LIMIT`** = `30`

**`VERIFY_CACHE_SECONDS`** = `12 * 60 * 60`

**`VERIFY_ERROR_CACHE_SECONDS`** = `5 * 60`

**`LIST_VERIFY_BUDGET_SECONDS`** = `8.0`

**`MIN_EXPECTED_CONTAINMENT`** = `0.7`

**`_ALLOWED_ANSWERS`** = `{SpeakerTagPromptKind.owner_check: {SpeakerTagPromptAnswer.me, SpeakerTagPromptAnswer.not_me, SpeakerTagPromptAnswer.ski`

**`_NAMED_ANSWERS`** = `{SpeakerTagPromptAnswer.person, SpeakerTagPromptAnswer.new_person}`

**`IGNORED_VOICES_LIST_LIMIT`** = `50`


## class `TagPromptInvalid(Exception)`

The answer does not fit the prompt.

## Functions

### `clip_expected_text(conversation: Mapping[str, Any], start: float, end: float) -> str`

The overlapping single-speaker transcript used to check a requested clip.

### `verified_clip_pcm(uid: str, conversation: Mapping[str, Any], start: float, end: float, expected_text: str, pcm: Optional[bytes] = None, verification_deadline: Optional[float] = None) -> Optional[bytes]`

Return playable PCM only after a matching transcription or cached verdict.

### `get_prompts(uid: str, now: Optional[datetime] = None, *, owner_excerpt: bool = False) -> SpeakerTagPromptsResponse`

### `mark_shown(uid: str, prompt_ids: List[str], now: Optional[datetime] = None, *, set_shown: bool = True) -> bool`

### `mark_dismissed(uid: str, now: Optional[datetime] = None) -> int`

### `update_settings(uid: str, updates: Dict[str, bool], source: Optional[str]) -> Dict[str, bool]`

### `effective_answer(request: SpeakerTagPromptAnswerRequest) -> SpeakerTagPromptAnswer`

"Someone else" that names who it is behaves like picking that person (the correction path).

### `quality_outcome(origin: SpeakerTagPromptOrigin, answer: SpeakerTagPromptAnswer, *, person_id: Optional[str], suggested_person_id: Optional[str], person_enrolled: bool) -> SpeakerTagPromptQualityOutcome`

Map one answer to a bounded quality observation (see models).

### `apply_answer(uid: str, request: SpeakerTagPromptAnswerRequest, schedule: Optional[ScheduleTask] = None, now: Optional[datetime] = None) -> SpeakerTagPromptAnswerResponse`

Apply one answer. ``schedule(fn, **kwargs)`` runs slow voice work after the response.

### `list_ignored_voices(uid: str) -> IgnoredVoicesResponse`

### `restore_ignored_voice(uid: str, conversation_id: str, speaker_id: int) -> bool`

Undo "Not a Person"; Omi may ask about this voice again.

### `owner_clip_window(conversation: Dict[str, Any], segment_ids: List[str], *, return_key: bool = False, consented: Optional[Set[str]] = None) -> Optional[Union[Tuple[float, float, str], Tuple[float, float, str, Tuple[Any, int]]]]`

The confirmed stretch, if it is still the owner's and long enough: (start, end, text).

A whole-speaker label may resolve to several captures; choose the longest
contiguous owner run (same capture scope + speaker id, gaps at most
MAX_GAP_SECONDS) whose distinct speech reaches MIN_CLIP_SECONDS, then
center-crop to MAX_CLIP_SECONDS. Cross-scope duplicates are ignored; a
non-owner or a different speaker overlapping the window in the same scope
rejects that run. With ``consented`` (every segment id the owner currently
allows teaching from), an overlapping owner segment outside it rejects the
run too: its speech would ride inside the clip without consent.

### `async store_owner_voice_sample(uid: str, conversation_id: str, segment_ids: List[str], *, card_generation: Optional[int] = None) -> str`

Verify a "That's me" clip and pool it into the owner's voiceprint. Returns the outcome label.

The outcome is attributable: beyond the Prometheus counter, one log line
names the outcome with the conversation id (never the uid). The
2026-09-25 incident left a client-side "succeeded=true" answer with no
owner_voice_confirmation and no trace beyond an unlabeled counter; the
recording session id is not on this path (prompts are answered after the
socket closed), so the conversation id is the join key.

## Internal functions

### `_cooldown_until(state: Dict[str, Any]) -> Optional[datetime]`

### `_verification_cache_key(uid: str, conversation: Mapping[str, Any], start: float, end: float, text: str) -> str`

### `_submit_list_verification(uid: str, conversation: Mapping[str, Any], start: float, end: float, expected_text: str, deadline: float) -> Future[Optional[bytes]]`

Share identical checks and reject distinct work when the small pool is full.

### `_owner_group_evidence(uid: str, conversation: Mapping[str, Any], runs: list, owner: list, deadline: float) -> Optional[Tuple[Any, float, str]]`

Pool complete constituent clips, then select ambiguity and centroid representative.

No competing person print is loaded. A bounded roster that cannot be fully
evidenced is withheld rather than ranked by labels or a partial pool.

### `_resolve_person(uid: str, request: SpeakerTagPromptAnswerRequest, answer: SpeakerTagPromptAnswer) -> Tuple[str, Dict[str, Any]]`

### `_apply_owner_answer(uid: str, request: SpeakerTagPromptAnswerRequest, now: datetime) -> SpeakerTagPromptAnswerResponse`

### `_assign(uid: str, request: SpeakerTagPromptAnswerRequest, *, is_user: bool, person_id: Optional[str], train: bool, rejection: Optional[Dict[str, Any]] = None, owner_segment_ids: Optional[List[str]] = None) -> Tuple[Dict[str, Any], List[str]]`

Label the whole diarized speaker in that conversation, like "apply to all" in the tag sheet.

### `_pool(vectors: List[List[float]]) -> List[float]`
