# `utils.conversations.transcript_for_llm`

<small>`utils/conversations/transcript_for_llm.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/transcript_for_llm.py)</small>

Render conversation transcripts for LLM prompts with the configured user name.

#5319: ``TranscriptSegment.segments_as_string`` defaults missing ``user_name`` to
``"You"``. Callers that feed transcripts into summary / summarization-app LLMs
must pass the profile name from ``get_user_name`` so the model never sees the
generic label when the user has configured one.

SCA-454: action-item transcripts use the compact cluster-key render. Turns are
``[<segment-id> <cluster>] text`` (run-length: the key is omitted on consecutive
same-cluster turns) and speaker identity is paid for once as ``spk`` map lines in
the shared prompt prefix metadata — never as ``Speaker N:`` dialogue labels, which
summarizer LLMs copy verbatim into titles and overviews.

**`_UNSET`** = `object()`


## class `_TranscriptSource(Protocol)` *(internal)*

### `get_transcript(self, include_timestamps: bool, people: Optional[List[Person]] = None, user_name: Optional[str] = None) -> str`

## class `SpeakerCluster`

Hard identity evidence for one ``(speaker_id_scope, speaker_id)`` cluster (#3602).

``speaker_id`` is storage-only evidence, never the rendered prompt key; ``scope`` is the
segment's ``speaker_id_scope``. Merged and multi-source transcripts reuse
ids across scopes, so evidence is tallied per scope and never pooled.
``owner`` is set when a segment is ``is_user``; ``names`` are the stripped,
distinct names of the people its segments are tagged with, first seen first.
``speech_seconds`` sums each segment's ``max(0, end - start)`` (talk share in
any script); ``words`` counts whitespace words for transcripts without timing.

Decorators: `dataclass(frozen=True)`

- **`speaker_id`** = `int`
- **`scope`** = `Optional[str]`
- **`owner`** = `bool`
- **`names`** = `tuple[str, ...]`
- **`speech_seconds`** = `float`
- **`words`** = `int`
- **`prompt_key`** = `Optional[str]`

## class `SpeakerMap(dict[str, Optional[str]])`

``cluster -> bound name`` mapping that also carries owner-aware identity evidence.

It is the plain mapping every caller already reads, and the rendered ``spk``
lines are unchanged. ``owner_name`` is the account owner's real profile name
(``None`` when only the ``'You'`` fallback is known) and ``clusters`` the
per-scope ``SpeakerCluster`` evidence in first-appearance order, so title
naming (#3602) uses only voice/tag bindings and can tell the account owner
from the people worth naming.

### `__init__(self, *args: Any, owner_name: Optional[str] = None, clusters: Iterable[SpeakerCluster] = (), **kwargs: Any) -> None`

## Functions

### `conversation_action_item_speaker_labels(uid: str, conversation: Any, people: Optional[List[Person]] = None) -> list[dict[str, str]]`

Return the same stable labels rendered into the action-item transcript.

### `memory_transcript_from_segments(segments: List[TranscriptSegment], *, user_name: Optional[str] = None, people: Optional[List[Person]] = None) -> str`

Render memory evidence without turning ambiguous diarization into identity.

Copies are local to this render; summaries and action items retain their
existing presentation and the original transcript segments are untouched.

### `owner_safe_transcript_segments(segments: Sequence[Any], *, evidence_segments: Optional[Sequence[Any]] = None) -> tuple[list[Any], str]`

Strip weak owner labels using the same speaker-cluster rule as memory transcripts.

``evidence_segments`` lets a transcript excerpt use the complete conversation as its owner
evidence. The returned header is empty when the owner has a unique supported cluster.

### `conversation_transcript_for_llm(uid: str, conversation: _TranscriptSource, people: Optional[List[Person]] = None, *, include_timestamps: bool = False) -> str`

Build a transcript string for LLM prompts using the user's configured name.

### `conversation_transcript_and_speaker_map(uid: str, conversation: Any, people: Optional[List[Person]] = None, *, mark_wake_words: bool = False) -> tuple[str, dict[str, Optional[str]]]`

Render the compact cluster-key transcript plus its ``spk`` map (SCA-454).

Turns are ``[<segment-id> <cluster>] text``; consecutive turns by the same
cluster omit the key (``[<segment-id>] text``). There are no timestamps and no
``Name:`` labels — citations key on the segment id, and speaker identity is
delivered once through the map (``spk <cluster> <name|?>`` metadata lines in
the shared prompt prefix), so the summarizer never sees a copyable
``Speaker N:`` dialogue label. Bound names still appear in the map and may be
used in prose.

### `conversation_transcript_for_action_items(uid: str, conversation: Any, people: Optional[List[Person]] = None, *, mark_wake_words: bool = False) -> str`

Render stable segment IDs so extracted tasks can retain exact transcript provenance.

### `conversation_transcripts_for_llm(uid: str, conversation: Any, people: Optional[List[Person]] = None) -> tuple[str, str, dict[str, Optional[str]]]`

Return the normal transcript, the compact task transcript, and its speaker map.

### `render_cluster_transcript(segments: Sequence[Any], *, names: Mapping[str, str], owner_name: Optional[str] = None, evidence: Any = None, mark_wake_words: bool = False, resolution_available: bool = True) -> tuple[str, SpeakerMap]`

The notes/moments renderer: scoped voice keys, one owner gate and evidence bands.

Copies are prompt-only. It never rewrites stored segment labels or infers an
identity from calendar, contacts, story content or a numeric speaker key.

## Internal functions

### `_speech_seconds(segment: Any) -> float`

### `_speaker_map(segments: List[Any], user_name: str, people_map: dict[str, str], *, owner_name: Optional[str] = None, display: DisplayParticipants | None = None, roles: Optional[SpeakerRoleMap] = None) -> SpeakerMap`

Cluster -> bound display name (None = unresolved), ordered by first appearance.

A cluster is bound only through hard evidence: ``is_user`` (profile name) or a
matched ``person_id`` (person name). Names are never invented.

### `_owner_evidence_view(segment: Any) -> Any`

Adapt mapping rows to the attribute shape consumed by the shared owner gate.

### `_clear_owner_claim(segment: Any) -> Any`

Copy a segment before removing an untrusted owner attribution.

### `_with_role(segment: Any, role: Any) -> Any`
