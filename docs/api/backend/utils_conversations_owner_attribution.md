# `utils.conversations.owner_attribution`

<small>`utils/conversations/owner_attribution.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/owner_attribution.py)</small>

Source-cluster evidence is the authority for owner-attributed memory writes.

**`OWNER_MATCH_SOURCES`** = `frozenset(('conversation_voice', 'speaker_evidence_v2'))`

**`UNKNOWN_ROLE`** = `SpeakerRole()`

**`OWNER_ROLE`** = `SpeakerRole('primary_user')`


## class `OwnerAttributionEvidence`

Decorators: `dataclass(frozen=True)`

- **`distinct_speaker_ids`** = `int`
- **`owner_speaker_ids`** = `int`
- **`owner_cluster_id`** = `Optional[ClusterKey]`
- **`trust`** = `OwnerTrust`

### `from_segments(cls, segments: Sequence[Any]) -> 'OwnerAttributionEvidence'`

`@classmethod`

## class `SpeakerRole`

Decorators: `dataclass(frozen=True)`

- **`role`** = `Literal['primary_user', 'other', 'unknown']`
- **`person_id`** = `Optional[str]`
- **`display_name`** = `Optional[str]`

### `name(self, owner_name: str, names: Mapping[str, str]) -> Optional[str]`

## class `SpeakerRoleMap`

Prompt-only identities; a manual excerpt never labels its unconfirmed siblings.

Decorators: `dataclass(frozen=True)`

- **`rows`** = `tuple[Any, ...]`
- **`roles`** = `tuple[SpeakerRole, ...]`
- **`clusters`** = `Mapping[ClusterKey, SpeakerRole]`
- **`_by_identity`** = `Mapping[int, SpeakerRole]`

### `__post_init__(self) -> None`

### `for_segment(self, segment: Any) -> SpeakerRole`

## Functions

### `speaker_cluster_key(segment: Any) -> Optional[ClusterKey]`

Return the scope-qualified cluster identity, or None when it is not evidence.

Numeric ``speaker_id`` values are conversation-local and can repeat across
``speaker_id_scope`` values after a merge. A TranscriptSegment that only
materialized ``speaker_id`` from the SPEAKER_00 default is not a cluster.

### `count_speaker_ids(segments: Any) -> tuple[int, int]`

Return distinct cluster counts and clusters flagged as the account owner.

### `may_attribute_to_owner(evidence: OwnerAttributionEvidence, *, segment: Any = None) -> bool`

Admit a user fact, or bind a quote only to the uniquely identified owner cluster.

Legacy transcripts without cluster evidence fail closed. Segment labels alone
cannot override the conversation's evidence, including for quote promotion.

### `confident_owner_segments(segments: Sequence[Any]) -> list[Any]`

Memory input requires a positive identity decision, never a legacy boolean.

Keep the full transcript for notes/playback. Only this derived input is
narrowed. Ambiguous multi-owner clusters and a carried ``is_user`` without
a current user decision do not authorize memory formation. An explicit
manual label is a positive owner decision too.

### `speaker_role_map(segments: Sequence[Any], *, evidence: Any = None, resolution_available: bool = True) -> SpeakerRoleMap`

Resolve scoped owner/contact roles without IO, environment reads or mutation.

A positive owner decision needs a real scoped cluster and no second positive
owner cluster. Contradictory labels make the cluster unbound. Explicit manual
authority applies only to that row; it does not turn the rest of a voice into
the owner. Legacy/carried booleans are never positive owner evidence.

### `speaker_role_projection(segments: Sequence[Any], *, evidence: Any = None, resolution_available: bool = True) -> Optional[SpeakerRoleMap]`

The single default-on rollback boundary for derived role consumers.

### `normalized_evidence_quote(value: str) -> str`

### `grounded_quote_segments(quotes: Sequence[str], segments: Sequence[Any]) -> Optional[list[Any]]`

Every quote must have exactly one source row, including repeated text.

### `owner_spoken_for_quotes(quotes: Sequence[str], segments: Sequence[Any]) -> bool`

### `quote_source_attribution(quotes: Sequence[str], segments: Sequence[Any]) -> Literal['user_spoken', 'third_party', 'unknown']`

Resolve utterance authorship independently of the extracted subject.

### `explicitly_self_referential(quotes: Sequence[str], segments: Sequence[Any]) -> bool`

A conservative sufficient signal, never a language-based rejection rule.

Other languages stay retained with unknown aboutness unless a later semantic
authority resolves them. A speaker identity alone cannot establish a subject.

## Internal functions

### `_field(row: Any, key: str, default: Any = None) -> Any`

### `_positive_owner(row: Any) -> bool`
