# `models.speaker_exclusion`

<small>`models/speaker_exclusion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/speaker_exclusion.py)</small>

Pure manual-receipt exclusion walker shared by writers and the wire projection.

``utils.manual_speaker_assignments`` owns the receipt writes; the
``Conversation`` wire model projects the still-winning exclusions for clients
(``excluded_speakers``). Both must agree on exactly which voices a receipt
still excludes, so the walker lives here — pure stdlib, importable from the
model layer without dragging ``database``/``config`` into it.

## Functions

### `receipt_rejected_speakers(receipt: Mapping) -> dict`

speaker_id -> its winning rejection decision, per the manual receipt.

Speaker entries carry the speaker id in their key; selected-segment
rejections carry the voice they were written against in ``speaker_id``.
A rejection only stands while no newer explicit positive decision
(an entry without ``rejection``) covers the same voice.

### `receipt_excluded_speakers(receipt: object) -> list`

Sorted speaker ids whose whole-voice ``not_a_person`` still wins.

Mirrors the ignored-marker rule: only a still-winning ``not_a_person``
rejection excludes a voice — newer ``not_me``/``not_person`` decisions and
every positive whole-voice decision (speaker entry or selected-segment
bulk assign) supersede it, while ``segment_only`` (range) entries never
unseat a whole-voice decision in either direction.

## Internal functions

### `_receipt_section(receipt: object, key: str) -> Mapping`

A stored receipt is user data: a wrong-typed section must not crash the reader.
