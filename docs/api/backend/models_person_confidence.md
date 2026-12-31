# `models.person_confidence`

<small>`models/person_confidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/person_confidence.py)</small>

How sure Omi is about a person's voice, from what the user actually did.

Pure: no IO, no imports beyond the standard library (``models`` must stay importable
where ``utils`` is stubbed). The person document keeps a small ``label_evidence``
tally; ``utils.person_evidence`` owns how one assignment changes it. This module owns
the tally's counter names and the single mapping from a tally to a confidence band
and its reasons. Automatic matches nobody confirmed never raise a band: only the
user's answers do.

**`MANUAL_LABELS`** = `'manual_labels'`

**`CARD_CONFIRMS`** = `'card_confirms'`

**`CARD_PICKS`** = `'card_picks'`

**`AUTO_CONFIRMED`** = `'auto_confirmed'`

**`AUTO_CORRECTED`** = `'auto_corrected'`

**`COUNTERS`** = `(MANUAL_LABELS, CARD_CONFIRMS, CARD_PICKS, AUTO_CONFIRMED, AUTO_CORRECTED)`

**`SOURCE_MANUAL`** = `'manual'`

**`SOURCE_CARD`** = `'card'`

**`WEIGHTS`** = `{MANUAL_LABELS: 3, CARD_CONFIRMS: 2, CARD_PICKS: 2, AUTO_CONFIRMED: 1, AUTO_CORRECTED: -2}`

**`VOICE_READY_POINTS`** = `1`

**`LIKELY_POINTS`** = `2`

**`CONFIRMED_POINTS`** = `6`

**`COUNTED_KEYS_LIMIT`** = `200`


## class `Band`

- **`unknown`** = `'unknown'`
- **`confirmed`** = `'confirmed'`
- **`likely`** = `'likely'`
- **`unverified`** = `'unverified'`

## class `Confidence`

Decorators: `dataclass(frozen=True)`

- **`band`** = `str`
- **`reasons`** = `List[Tuple[str, int]]`
- **`labels_to_confirm`** = `Optional[int]`
- **`needs_voice`** = `bool`

## Functions

### `evidence_count(evidence: Mapping[str, Any], key: str) -> int`

### `confidence_points(evidence: Mapping[str, Any], voice_ready: bool) -> int`

### `person_confidence(evidence: Optional[Mapping[str, Any]], *, voice_ready: bool, conversation_count: Optional[int] = None, auto_conversation_count: Optional[int] = None) -> Confidence`

The one band + reasons mapping. Stats (conversation counts) only add reasons, never move the band.
