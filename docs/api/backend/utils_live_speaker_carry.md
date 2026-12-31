# `utils.live_speaker_carry`

<small>`utils/live_speaker_carry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/live_speaker_carry.py)</small>

Carry explicit manual speaker decisions across a same-stream conversation rollover.

A recording rotation mints a new conversation row while the provider stream —
and therefore its (scope, speaker label) voice identity — continues. This pure
helper projects the previous conversation's *winning* manual receipt decisions
onto the new row: only voices the caller actually labeled on the still-active
provider scope carry, never an automatic match or a mapped suggestion.

**`_IDENTITY_KEYS`** = `('person_id', 'is_user', 'use_for_speech_training', 'rejection')`


## Functions

### `voice_segments(conversation: Mapping[str, Any], active_scope: Optional[str]) -> Dict[str, list]`

The same conservative voice collection used by rollover and recording edits.

### `carried_receipt(conversation: Mapping[str, Any], active_scope: Optional[str]) -> Dict[str, Any]`

speaker_id -> carried decision for every labeled voice on ``active_scope``.

Voices are collected by (scope, canonical provider label), never by the
conversation-local integer alone. A voice carries only when the latest
winning decision across its segments is one unambiguous explicit decision;
conflicting same-generation identities skip the voice. The result is a
generation-1 receipt whose speaker entries keep the allocated speaker id,
mark ``source='carried'``, and name the stream-local provider label.

## Internal functions

### `_identity(decision: Mapping[str, Any]) -> tuple`

### `_active_entries(entries: Optional[Mapping[str, Any]], active_scope: str) -> Dict[str, Mapping[str, Any]]`

### `_winning(receipt: Mapping[str, Any], rejected: Mapping[int, Any], segment: Mapping[str, Any]) -> Optional[Mapping[str, Any]]`
