# `utils.speaker_identification`

<small>`utils/speaker_identification.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_identification.py)</small>

**`_LATIN_UPPERCASE`** = `''.join((char for char in map(chr, [*range(65, 592), *range(7680, 7936)]) if char.isupper()))`

**`_LATIN_NAME`** = `f'[{_LATIN_UPPERCASE}][^\\W\\d_]*'`

**`SPEAKER_IDENTIFICATION_PATTERNS`** = `{'bg': ['\\b(Аз съм|аз съм|Казвам се|казвам се|Името ми е|името ми е)\\s+([А-Я][а-я]*)\\b'], 'ca': [f'\\b(Sóc|sóc|Em dic`

**`COPULAR_SELF_REFERENCE_LEAD_INS`** = `frozenset({'аз съм', 'sóc', '我是', 'jsem', 'jeg er', 'ich bin', 'είμαι', 'i am', "i'm", 'soy', 'ma olen', 'olen', 'je sui`

**`_NAME_FIRST_COPULAR_PATTERNS`** = `frozenset({f'\\b({_LATIN_NAME})\\s+vagyok\\b'})`

**`JA_NAME_STOPWORDS`** = `frozenset({'そう', 'これ', 'それ', 'あれ', 'どれ', 'ここ', 'そこ', 'あそこ', 'どこ', '私', 'わたし', 'わたくし', '僕', 'ぼく', '俺', 'おれ', '自分', 'じぶん',`

**`JA_PARTICLES_AND_VERB_ENDINGS`** = `('が', 'を', 'に', 'へ', 'で', 'から', 'より', 'まで', 'ます', 'ました', 'ません', 'でした', 'たい', 'たく', 'ている', 'てます', 'てる', 'すいた', 'すいて', '思う`

**`ZH_NAME_STOPWORDS`** = `frozenset({'这个', '那个', '这些', '那些', '这里', '那里', '我们', '你们', '他们', '她们', '它们', '大家', '自己', '别人', '什么', '谁', '哪', '哪个', '哪里`

**`ZH_INVALID_CHARS`** = `frozenset('的了着得地')`

**`KO_NAME_STOPWORDS`** = `frozenset({'학생', '선생님', '한국인', '외국인', '친구', '사람', '사람들', '이것', '그것', '저것', '여기', '거기', '저기', '우리', '저희', '누구', '무엇', '생각`

**`KO_VERB_ENDINGS`** = `('합니다', '입니다', '갑니다', '옵니다', '습니다', 'ㅂ니다', '있습니다', '없습니다', '해요', '가요', '와요')`

**`SPEAKER_NAME_STOPWORDS`** = `frozenset({'it', 'you', 'they', 'them', 'he', 'she', 'we', 'us', 'me', 'him', 'her', 'his', 'hers', 'its', 'my', 'mine',`

**`_VERIFY_OUTCOMES`** = `frozenset({'transcription_failed', 'insufficient_words', 'multi_speaker', 'text_mismatch'})`


## class `SpeakerNameDetection`

A name read out of transcript text, and how much authority the phrasing carries.

``explicit`` is true only for a self-introduction ("My name is Ada", 私の名前は…).
A bare copula ("I'm Ada") sets it false: the same phrasing produces "I'm Chinese"
and "I'm Googling it", so the name may be reused to resolve a person the user
already has, but must not create one (#15247 fallout — auto-created people).

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`explicit`** = `bool`

## Functions

### `detect_speaker_from_text(text: str, language: Optional[str] = None) -> Optional[str]`

Back-compatible name-only view of :func:`detect_speaker_introduction`.

Callers that only *resolve* an existing person keep using this; anything that
can create a person must read ``explicit`` from the detection instead.

### `detect_speaker_introduction(text: str, language: Optional[str] = None) -> Optional[SpeakerNameDetection]`

### `async extract_speaker_samples(uid: str, person_id: str, conversation_id: str, segment_ids: List[str], sample_rate: int = 16000, *, require_owner_exclusion: bool = False) -> str`

Extract a pooled speech sample for ``person_id`` and store it as their voice profile.

Candidate segments come from the winning manual receipt decision when a
receipt exists (pooled across the requested anchors' voice groups, resolving
stale ids to the current receipt), or are restricted to the explicitly
passed ids when it does not. Exactly one bounded outcome is recorded per
invocation via ``omi_person_voice_learning_total`` plus the C2 fields.

## Internal functions

### `_pcm_to_wav_bytes(pcm_data: bytes, sample_rate: int) -> bytes`

Convert PCM16 mono audio to WAV format bytes.

Args:
    pcm_data: Raw PCM16 mono audio bytes
    sample_rate: Audio sample rate in Hz

Returns:
    WAV format bytes

### `_trim_pcm_audio(pcm_data: bytes, sample_rate: int, start_sec: float, end_sec: float) -> bytes`

Trim PCM16 mono audio using av for sample-accurate cutting.

Args:
    pcm_data: Raw PCM16 mono audio bytes
    sample_rate: Audio sample rate in Hz
    start_sec: Start time in seconds (relative to pcm_data start)
    end_sec: End time in seconds (relative to pcm_data start)

Returns:
    Trimmed PCM16 mono audio bytes

### `_is_valid_cjk_speaker_name(name: str, pattern_lang: Optional[str] = None) -> bool`

Validate that candidate CJK name is plausible and not a full sentence or clause.

### `_is_explicit_introduction(pattern: str, match: 're.Match[str]') -> bool`

### `_verify_outcome(reason: str) -> str`

### `async _audio_enrollment_guard(uid: str, required: bool) -> Tuple[Optional[Dict[str, Any]], Optional[str]]`

### `_audio_enrollment_allows(guard: Optional[Dict[str, Any]], embedding: List[float]) -> bool`

### `_audio_enrollment_kwargs(guard: Optional[Dict[str, Any]]) -> Dict[str, Any]`

### `_audio_source_outcome(required: bool, conversation: Dict[str, Any], person_id: str) -> Optional[str]`

### `_audio_teaching_segments(conversation: Dict[str, Any], person_id: str, required: bool) -> Any`

### `async _person_sample_embedding(wav_bytes: bytes, guard: Optional[Dict[str, Any]]) -> Tuple[Optional[List[float]], str]`
