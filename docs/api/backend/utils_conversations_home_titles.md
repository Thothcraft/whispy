# `utils.conversations.home_titles`

<small>`utils/conversations/home_titles.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/home_titles.py)</small>

Presentation-only replacement of transcript-echo minimum titles.

**`SUMMARY_DEBT_FIELDS`** = `('summary_due_at', 'summary_completed_at', 'summary_output_present', 'summary_title_provenance')`

**`_FALLBACK_TITLE`** = `re.compile('^discussion (?:notes|\\d+)$', re.I)`

**`PENDING_TITLE_STAND_IN`** = `'Pending capture'`


## Functions

### `apply_user_title(row: dict[str, Any], user_title: str | None) -> None`

Apply the repository-resolved durable user override to its read copy.

### `summary_owed(row: Mapping[str, Any]) -> bool`

The pipeline still owes this row a summary, so its stored title is provisional.

### `is_fallback_title(value: Any) -> bool`

Exactly the deterministic fallback labels, never another placeholder.

### `notes_pending(structured: Any) -> bool`

True when no notes exist yet: no usable title, note body, task or event.

A capture stub and a raw-capture completion carry an empty structure. The
deterministic fallback title belongs to generated notes whose headline is
unusable; on a row with no notes it reads as a finished conversation, so
Home stops presenting the wait and the batch projection stops registering
the first-summary obligation (2026-11-16 incident).

### `untitled_pending(structured: Any) -> bool`

No title, or only a placeholder on a row with no notes.

A placeholder beside real note content is generated notes with an unusable
headline: that row is finished and must keep its notes visible.

### `display_title(title: Any, preview: Any, *, label_recording: bool = False) -> Any`

Replace a bare fallback with a neutral label only for eligible Home cards.

### `placeholder_title_wire(row: dict[str, Any], *, label_recording: bool = False) -> dict[str, Any]`

Hide a bare fallback label and keep ready recordings identifiable.

The legacy Home list first applies home_step.project. Other readers
that do not project a step still serve a bare fallback as untitled.

### `is_deferred_preview_title(row: Any) -> bool`

Recognize legacy, unmarked first-eight-word placeholders without a read/write.

### `title_for_stability(row: Any) -> str`

A deterministic/preview title is provisional until real enrichment lands.

### `neutralize_minimum_title(row: dict[str, Any], *, tz_name_provider: Optional[Callable[[], Optional[str]]] = None) -> dict[str, Any]`

Replace transcript-echo titles that are not the row's real title yet.

Short, below-floor and summary-owed rows keep a neutral ``Recording · time``
title until a real one lands. ``tz_name_provider`` is called only when a
title is replaced; without a zone the time renders in UTC.

### `user_zone_provider(uid: str) -> Callable[[], Optional[str]]`

Lazy, process-cached lookup of the user's stored zone for neutral titles.

### `project_home(uid: str, row: dict[str, Any], *, firestore_client = None, read_budget = None)`

Neutral Home titles precede the shared transcript-capability projection.

## Internal functions

### `_zone(provider: Optional[Callable[[], Optional[str]]]) -> Optional[str]`
