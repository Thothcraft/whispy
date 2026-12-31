# `utils.conversations.v3.outline`

<small>`utils/conversations/v3/outline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/outline.py)</small>

Recorded-clock line placement, de-duplication, stretch fingerprints and outlines.

Engine carried from d5798e416a6; no episode/daypart policy or persistence.

**`SYSTEM_PROMPT`** = `'You outline one stretch of a person\'s day. The person wears an audio recorder.\n\nThe transcript comes from a small mi`

**`SILENCE`** = `timedelta(minutes=5)`

**`GAP_MARK`** = `timedelta(minutes=2)`

**`HARD_BOUNDARY_RULE`** = `'{silence_boundary} of recorded silence is a hard boundary, even if the same people or topic return. Set resumes_previou`

**`SITDOWN_RULE`** = `'Find the sit-downs first: stretches where the wearer is with the same people in the same place. A pause marked "min wit`

**`DUPLICATE_OVERLAP_SLACK`** = `timedelta(seconds=2)`


## Functions

### `utc(value)`

### `playback_origin(audio_file, recording)`

### `sitdown(silence_gap)`

Sit-down cutting applies whenever the silence gap is longer than the five-minute default.

### `group_rids(group)`

### `stretches(members, now, *, silence_gap = SILENCE, lock_delay = SILENCE, settle_on_landing = False)`

### `wanted(groups, cache)`

### `preview_anchors(group, entries)`

Keep stable coordinates for each selected topic or section, without storing more speech.

### `matching_preview(group, previews)`

A revision may move the stretch start. Reuse only an unambiguous anchored preview.

### `reuse_preview(group, preview)`

Rebase the existing outline when revisions or late speech change line numbers.

### `messages(group, tz, *, cohesion = False, silence_gap = SILENCE)`

### `parse(content, group)`

### `fallback(group)`

Conservative bounded failure path: preserve speech and deterministic cuts.

## Internal functions

### `_line_anchors(lines)`

### `_section_line(section)`

### `_with_gap_marks(lines, rendered)`
