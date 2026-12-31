# `utils.conversations.home_step`

<small>`utils/conversations/home_step.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/home_step.py)</small>

The Home row contract: what each listed conversation is to the Home screen.

David's ruling (2026-11-05): noise never shows on Home; anything still being
processed shows as Processing with its current step, and a run of them is one
row. The server knows which rows are which; this projection says so on the
list wire as ``home_step`` so clients stop inferring it from titles.

- ``ready``: finished; may show as its own row.
- ``transcribing`` / ``writing_notes``: still being processed, at that step.
- ``failed``: processing gave up or exceeded the Home wait; default Home hides it.
- ``noise``: finished with nothing worth a Home row: no speech, below floor,
  a stand-in title (first sentence / "Recording · time") that no summary will
  ever replace, or a terminal empty-output block (``empty_output_exhausted`` /
  ``empty_output_lifetime_exhausted``) with no overview or section body and no
  banked receipt or open debt. ``HOME_EMPTY_OUTPUT_NOISE=false`` restores the
  legacy stand-in-title-only rule.

Presentation only: nothing is stored, search and direct links are unaffected,
and a completed curated row (user title, star, folder, photos) is always ``ready``.
Processing rows, including curated ones, have a bounded presentation wait.
The step is independent of the viewer's day: clients show processing on Home
only on the current local day and place older work in Activity instead.

**`READY`** = `'ready'`

**`TRANSCRIBING`** = `'transcribing'`

**`WRITING_NOTES`** = `'writing_notes'`

**`FAILED`** = `'failed'`

**`NOISE`** = `'noise'`

**`LEGACY_TRANSCRIPTION_SECONDS`** = `2 * 60 * 60`

**`PROCESSING_AGE_TOTAL`** = `Counter('omi_home_processing_age_total', 'Home processing age decisions per classification, not unique conversations', [`


## class `HomeProcessingAgeReason(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`INVALID_CONFIG`** = `'invalid_config'`
- **`MISSING_TIMESTAMP`** = `'missing_timestamp'`
- **`EXPIRED`** = `'expired'`

## Functions

### `classify(row: Mapping[str, Any], *, show_held: bool = False) -> str | None`

The row's Home step, or None for live rows and when the projection is off.

Call on the stored read copy, before ``transcribing_hold.project`` rewrites
status and title for the wire. ``show_held`` is the legacy Home list's
opt-in for sync pieces held for notes (``held_for_notes``).

### `project(row: dict[str, Any], *, show_held: bool = False) -> dict[str, Any]`

Return a wire copy carrying ``home_step`` (unchanged when there is none).

## Internal functions

### `_value(value: Any) -> Any`

### `_older_than(moment: Any, seconds: float) -> bool`
