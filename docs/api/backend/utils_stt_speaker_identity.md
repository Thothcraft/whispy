# `utils.stt.speaker_identity`

<small>`utils/stt/speaker_identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/speaker_identity.py)</small>

Connection/provider-scoped speaker identity for live transcript segments.

**`OMI_SPEAKER_ID_SENTINEL`** = `99`

**`_SPEAKER_NUMBER`** = `re.compile('^SPEAKER_(\\d+)$')`


## class `SpeakerProviderEpoch`

Stamp provider numbering with a new epoch on every provider transition.

### `__init__(self, connection_scope: Optional[str] = None) -> None`

### `stamp(self, segments: Iterable[MutableMapping[str, Any]], provider: Optional[str]) -> None`

Scope each segment by the provider that actually served it.

A socket that knows its serving peer stamps ``stt_provider`` on the segment
itself, and that value is authoritative: the caller-supplied name is the
host's configured selection, which stays the same across a fallback to a
different peer. Overwriting it would erase the very transition the epoch
exists to separate. The epoch therefore advances per segment, so a provider
change inside one batch opens a new scope rather than being flattened.

### `current_scope(self) -> Optional[str]`

`@property`

The scope a freshly stamped segment carries, or None before any provider segment.

## class `ConversationSpeakerIdAllocator`

Allocate small conversation-local integer IDs for scoped provider labels.

### `__init__(self) -> None`

### `hydrate(self, segments: Iterable[Any]) -> None`

Learn persisted assignments before allocating IDs after a reconnect.

### `hydrate_receipt(self, receipt: Any) -> None`

Reserve ids a carried/manual receipt already owns, binding no (scope, label) key.

### `assign(self, segment: MutableMapping[str, Any]) -> None`

Replace a provider-local number with its conversation-local integer.

**Internal methods**

### `_remember_identity(self, segment: Any, speaker_id: int) -> None`

### `_allocate(self) -> int`

## Functions

### `canonical_speaker_label(label: str) -> str`

Fold ``SPEAKER_02`` and ``SPEAKER_2`` into one allocator key.

Providers disagree on zero padding (Deepgram/Modulate emit ``SPEAKER_02``,
Parakeet paths emit ``SPEAKER_2``), and a custom-STT client may send a bare
``speaker_id`` with no label at all. hydrate() and assign() must agree on
one spelling or the same (scope, speaker) pair splits into two identities.

## Internal functions

### `_read(record: Any, field: str) -> Any`
