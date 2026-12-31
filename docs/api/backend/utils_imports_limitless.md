# `utils.imports.limitless`

<small>`utils/imports/limitless.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/imports/limitless.py)</small>

Limitless data import utilities.

Parses Limitless lifelog exports and creates Omi conversations.
Uses "light import" mode - no AI processing, just stores the data directly.

**`LIMITLESS_IMPORT_ID_NAMESPACE`** = `'limitless'`


## Functions

### `parse_lifelog_filename(filename: str) -> Tuple[Optional[datetime], Optional[str]]`

Extract datetime and title slug from a Limitless lifelog filename.

Filename format: 2025-10-08_07h00m25s_Title-slug-here.md

Returns:
    Tuple of (started_at datetime, title_slug) or (None, None) if parsing fails

### `parse_lifelog_md(content: str, filename: str) -> Tuple[Optional[datetime], List[TranscriptSegment], Optional[str], Optional[str], Optional[str]]`

Parse a Limitless lifelog markdown file into transcript segments.

Args:
    content: The markdown file content
    filename: The filename (used to extract started_at timestamp)

Returns:
    Tuple of (started_at, list of TranscriptSegment, title, plain_summary, formatted_summary)
    - plain_summary: unformatted text dump of H2/H3 headers (for overview)
    - formatted_summary: markdown formatted H2 headers + H3 as bullet points (for apps_results)

### `conversation_id_for_lifelog(uid: str, lifelog_path: str, *, started_at: Optional[datetime] = None) -> str`

Deterministic conversation ID for a Limitless lifelog file.

Keyed on (uid, stable lifelog identity) via the shared ``document_id_from_seed``
primitive, so re-importing the same export resolves to the same ID and the
importer can skip lifelogs it has already stored (idempotent import).

The identity is the lifelog's start timestamp parsed from the filename
(e.g. ``2025-10-08_07h00m25s_Title-slug.md`` -> ``2025-10-08T07:00:25+00:00``).
The mutable title slug is deliberately excluded so that if Limitless
regenerates a lifelog's title between exports, the re-import still maps to the
same conversation instead of creating a near-duplicate. A single pendant cannot
start two lifelogs in the same second, so the timestamp alone identifies a
lifelog. If the filename carries no parseable timestamp, a recovered
``started_at`` from the lifelog body (``startMs``) is used before falling
back to the archive path, so the same record packaged as
``export/lifelogs/note.md`` vs ``lifelogs/note.md`` does not duplicate.

### `find_legacy_limitless_conversation_id(uid: str, started_at: datetime) -> Optional[str]`

Return a pre-deterministic Limitless conversation id at this started_at.

Imports from before deterministic IDs used random UUIDs. A re-upload after
the upgrade must skip those rows instead of inserting a second document.

### `process_limitless_import(job_id: str, uid: str, zip_path: str, language_code: str = 'en') -> None`

Background worker to process a Limitless ZIP export using LIGHT IMPORT mode.

Light import mode:
- Uses the title directly from the Limitless markdown
- Creates a simple overview from the transcript (no AI)
- Skips AI processing (no memories, trends, action items, apps)
- Just stores the conversation with transcript

This makes imports almost instant (~0.1 sec per file instead of ~7 sec).

Args:
    job_id: The import job ID
    uid: User ID
    zip_path: Path to the uploaded ZIP file
    language_code: Language code for conversation processing

### `create_import_job(uid: str, source_type: ImportSourceType = ImportSourceType.limitless) -> ImportJob`

Create a new import job record.

## Internal functions

### `_notify_import_job(uid: str, job_id: str, title: str, body: str, data: Dict[str, str]) -> None`

Push is best effort; delivery cannot change a committed import status.

### `_create_overview_from_transcript(segments: List[TranscriptSegment], max_chars: int = 500) -> str`

Fallback: Create a simple overview from transcript segments.
Takes the first few segments up to max_chars.
Only used if no H2/H3 headers are found.

### `_is_macos_archive_metadata(name: str) -> bool`

Finder's ``__MACOSX/`` tree and ``._<name>`` AppleDouble entries: resource forks, not export files.

### `_job_cancelled(job_id: str) -> bool`
