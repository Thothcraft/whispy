# `utils.imports.transcript_files`

<small>`utils/imports/transcript_files.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/imports/transcript_files.py)</small>

Transcript-file import: SRT, WebVTT and plain-text transcripts from other tools.

People switching from other recorders and meeting tools can bring their history:
export transcripts as ``.srt``, ``.vtt`` or ``.txt`` (alone or zipped) and each file
becomes a completed Omi conversation. Like the Limitless importer this is a light
import — parse and store the transcript, no AI processing — so it is fast, cheap,
and idempotent (a file's content decides its conversation ID).

**`TRANSCRIPT_EXTENSIONS`** = `('.srt', '.vtt', '.txt')`

**`UPLOAD_EXTENSIONS`** = `('.zip', *TRANSCRIPT_EXTENSIONS)`

**`TRANSCRIPT_ORIGINS`** = `{'plaud': ConversationSource.plaud, 'other': ConversationSource.unknown}`

**`MAX_TRANSCRIPT_FILES`** = `1000`

**`MAX_ARCHIVE_TRANSCRIPT_BYTES`** = `50 * 1024 * 1024`

**`MAX_TRANSCRIPT_FILE_BYTES`** = `1024 * 1024`

**`MAX_TRANSCRIPT_SEGMENTS`** = `5000`

**`MAX_COMPRESSED_TRANSCRIPT_BYTES`** = `350000`

**`MAX_ZIP_DIRECTORY_ENTRIES`** = `20000`

**`MAX_ZIP_DIRECTORY_BYTES`** = `2 * 1024 * 1024`

**`READABLE_ZIP_COMPRESSION`** = `(ZIP_STORED, ZIP_DEFLATED)`

**`ESTIMATED_WORDS_PER_SECOND`** = `2.5`

**`DEFAULT_TITLE`** = `'Imported transcript'`

**`MAX_TITLE_CHARS`** = `200`

**`TRANSCRIPT_IMPORT_ID_NAMESPACE`** = `'transcript-file'`

**`LABELED_FILE_MIN_SHARE`** = `0.6`

**`MIN_FILENAME_YEAR`** = `1990`

**`MAX_REPLACEMENT_CHARACTER_SHARE`** = `0.02`

**`MONTHLY_LIMIT_REACHED`** = `'monthly import limit reached'`

**`NOT_A_TRANSCRIPT`** = `'not a readable transcript'`

**`FILE_TOO_LARGE`** = `'file too large'`

**`TRANSCRIPT_TOO_LONG`** = `'transcript too long'`

**`FILE_DAMAGED`** = `'file is damaged'`

**`NOT_SAVED`** = `'could not be saved'`

**`UNEXPECTED_ERROR`** = `'unexpected error'`

**`INTERRUPTED_ERROR`** = `'The import was interrupted. Please try again.'`

**`UNEXPECTED_IMPORT_ERROR`** = `'There was an error importing your transcripts. Please try again.'`

**`_TIMESTAMP`** = `'(?:\\d{1,3}:)?\\d{1,2}:\\d{2}(?:[.,]\\d{1,3})?'`

**`_TIMESTAMP_RE`** = `re.compile('(?:(\\d{1,3}):)?(\\d{1,2}):(\\d{2})(?:[.,](\\d{1,3}))?')`

**`_CUE_TIMING_RE`** = `re.compile(f'^\\s*({_TIMESTAMP})\\s*-->\\s*({_TIMESTAMP})')`

**`_LABEL_RE`** = `re.compile('^(?P<label>[^\\W\\d_][^:\\n]{0,39}?)\\s*:\\s+(?P<rest>\\S.*)$')`

**`_GENERIC_SPEAKER_RE`** = `re.compile('^(?:(?:speaker|participant|person|spk)[\\s_]*\\d+|(?:unknown|unidentified)\\s+(?:speaker|participant))$', re`

**`_VOICE_RE`** = `re.compile('<v(?:\\.[\\w.-]+)?\\s+([^<>\\s][^<>]*)>')`

**`_VOICE_END_RE`** = `re.compile('</v\\s*>')`

**`_WORD_RE`** = `re.compile('\\w')`

**`_TAG_RE`** = `re.compile('<[^<>]*>')`

**`_SRT_TAG_RE`** = `re.compile('</?(?:[ibus]|font)\\b[^<>]*>', re.IGNORECASE)`

**`_ENTITY_RE`** = `re.compile('&(?:#[0-9]{1,7}|#[xX][0-9a-fA-F]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});')`

**`_HEADER_NAME_FIRST_RE`** = `re.compile(f'^(?P<name>\\S(?:[^\\n]{{0,58}}\\S)?)\\s{{2,}}\\(?(?P<ts>{_TIMESTAMP})\\)?$')`

**`_HEADER_TIME_FIRST_RE`** = `re.compile(f"^\\[?(?P<ts>{_TIMESTAMP})\\]?\\s+(?P<name>[^\\W\\d_][\\w .'-]{{0,39}})$")`

**`_INLINE_TIMED_RE`** = `re.compile(f'^\\[?(?P<ts>{_TIMESTAMP})(?![\\d.,:])(?:\\s*-->\\s*(?P<end>{_TIMESTAMP})(?![\\d.,:]))?+\\]?+\\s*(?:-\\s*)?(`

**`_BARE_TIMING_RE`** = `re.compile(f'^\\[?(?P<ts>{_TIMESTAMP})(?:\\s*-->\\s*(?P<end>{_TIMESTAMP}))?\\]?$')`

**`_CUE_SETTINGS_RE`** = `re.compile('(?:\\s+(?:[XY][12]|align|position|line|size|vertical|region):\\S+)*\\s*', re.IGNORECASE)`

**`_FILENAME_DATETIME_RES`** = `(re.compile('(?P<y>\\d{4})-(?P<mo>\\d{2})-(?P<d>\\d{2})[ T_]+(?P<h>\\d{2})[:_.h-](?P<mi>\\d{2})(?:[:_.m-](?P<s>\\d{2}))?`

**`_END_OF_DIRECTORY`** = `struct.Struct('<4s4H2LH')`

**`_ZIP64_LOCATOR`** = `struct.Struct('<4sLQL')`

**`_ZIP64_END_OF_DIRECTORY`** = `struct.Struct('<4sQ2H2L4Q')`

**`_END_OF_DIRECTORY_SIGNATURE`** = `b'PK\x05\x06'`

**`_ZIP64_LOCATOR_SIGNATURE`** = `b'PK\x06\x07'`

**`_ZIP64_END_OF_DIRECTORY_SIGNATURE`** = `b'PK\x06\x06'`


## class `TranscriptImportError(Exception)`

An upload the importer refuses as a whole, with a user-facing reason.

## class `TranscriptFileSkipped(Exception)`

One file the import skips, with the reason shown to the user; the others still import.

### `__init__(self, reason: str)`

## class `TranscriptCue`

Decorators: `dataclass(frozen=True)`

- **`text`** = `str`
- **`speaker`** = `Optional[str]`
- **`start`** = `Optional[float]`
- **`end`** = `Optional[float]`

## class `ParsedTranscript`

Decorators: `dataclass(frozen=True)`

- **`title`** = `str`
- **`started_at`** = `Optional[datetime]`
- **`cues`** = `tuple[TranscriptCue, ...]`

## class `_Entry` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`read`** = `Callable[[], bytes]`
- **`archived_at`** = `Optional[datetime]`

## class `_Upload` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`entries`** = `List[_Entry]`
- **`archive`** = `Optional[ZipFile]`

## class `_Settlement` *(internal)*

Which final status write an import makes: its own outcome, or a shutdown's interruption.

The final write is queued on the db pool, and a shutdown cancel can cancel it there
before it starts, when nothing else would ever record the job's end. So each side
claims the settlement inside its pool thread, as its write begins, and only the first
claim writes: a final write that began is never overwritten by "interrupted", and one
cancelled while still queued leaves the claim to the interruption. A write that raises
settled nothing, so it gives the claim back for the failure that follows it.

### `__init__(self) -> None`

### `run(self, write: Callable[..., Any], *args: Any) -> Any`

``write(*args)`` when this is the first claim, else nothing (None).

## Functions

### `parse_srt(text: str) -> List[TranscriptCue]`

### `parse_vtt(text: str) -> List[TranscriptCue]`

### `parse_text_transcript(text: str, *, blocks: Optional[Sequence[Sequence[str]]] = None) -> List[TranscriptCue]`

Speaker-header, inline-timestamped or paragraph text. ``blocks`` reuses ``_blocks(text)``.

### `started_at_from_filename(filename: str, tz: Optional[str] = 'UTC') -> Optional[datetime]`

Recording start from a date-time in the file name, read in the user's timezone unless marked GMT.

### `title_from_filename(filename: str) -> str`

### `parse_transcript_file(filename: str, data: bytes, *, tz: Optional[str] = 'UTC') -> Optional[ParsedTranscript]`

Parse one transcript file, or ``None`` when it is not a usable transcript.

### `segments_from_cues(cues: Sequence[TranscriptCue], *, owner_name: Optional[str], people: Mapping[str, str]) -> List[TranscriptSegment]`

Number speakers by first appearance and bind the owner and known people by name.

``owner_name`` is the owner's whole name when known (``get_user_full_name``).
``people`` maps name keys (``_name_key``) to person IDs. A speaker name that
binds to neither stays at the front of its text (``_segment_text``). Timed cues
are put in time order. Missing end times close at the next turn; untimed cues get
ordered, estimated times.

### `conversation_id_for_transcript(uid: str, data: bytes) -> str`

Deterministic ID: re-importing the same file finds the same conversation.

### `load_people_names(uid: str) -> Dict[str, str]`

Person name key (``_name_key``) -> person ID, so named speakers bind to known people.

A name two people share is left out: the label cannot say which of them spoke.

### `build_imported_conversation(uid: str, parsed: ParsedTranscript, data: bytes, *, source: ConversationSource, language_code: str, owner_name: Optional[str], people: Mapping[str, str], fallback_started_at: datetime) -> Conversation`

The completed conversation for one parsed file.

Raises ``TranscriptFileSkipped`` before building any segment when the file has
more turns than one conversation document can hold; segments cost far more
memory than cues.

### `create_transcript_import_job(uid: str) -> ImportJob`

### `async process_transcript_import(job_id: str, uid: str, upload_path: str, *, original_filename: str, language_code: str = 'en', tz: Optional[str] = 'UTC', origin: str = 'other') -> None`

Background coordinator: turn every transcript in the upload into a conversation.

Runs as an async task. Each blocking step (a job read or write, opening the
archive, importing one file) borrows a pool thread only for that step, so no
slot is held for the whole import (backend/AGENTS.md, lane 2).

## Internal functions

### `_seconds(value: str) -> Optional[float]`

### `_normalize(text: str) -> str`

### `_unescape(text: str) -> str`

Decode each ``;``-terminated character reference once; a bare "&" stays text.

### `_plain_cue_text(raw: str, tags: re.Pattern[str]) -> str`

A cue's text without its markup: the ``tags`` its format uses, then character references.

### `_blocks(text: str) -> List[List[str]]`

### `_is_name_label(label: str) -> bool`

### `_assign_speakers(cues: Sequence[TranscriptCue]) -> List[TranscriptCue]`

Split "Name: text" prefixes into speakers without mistaking prose for names.

A label is a speaker when the file is mostly speaker-labeled, when it is a
generic ``Speaker N`` label, or when it recurs. A one-off "Note: ..." in an
otherwise unlabeled file stays text. A name split off here is never lost:
``segments_from_cues`` puts it back in front of the text unless it names the
owner or a known person, or is a generic placeholder that names no one.

### `_srt_block_cues(lines: Sequence[str], *, keep_label: bool = False) -> Optional[List[TranscriptCue]]`

The cues in one SRT block, or None when neither of its first two lines is a cue timing.

A timing line followed by its text on the next lines is one cue. A timing line
that carries text itself ("00:00:01.000 --> 00:00:05.000 Hello") starts a run of
one-line cues, one per timing line; other lines continue the cue above them.
The line before a timing is the cue number; with ``keep_label`` (a .txt) a line
there that is not a number (a title, "Clip", "Quote:") is kept as its own cue.
SRT's formatting tags (``<i>``, ``<b>``, ``<u>``, ``<s>``, ``<font ...>``) are
removed from cue text before any "Name: " label is looked for; other angle
brackets are kept as words.

### `_paragraph_cues(block: Sequence[str]) -> List[TranscriptCue]`

An untimed block: one cue per "Name: text" turn when it holds several, else one cue.

A line that is not a label continues the turn above it (a wrapped turn), or
stands as its own cue before the first label (a title).

### `_voice_runs(raw: str) -> List[tuple[Optional[str], str]]`

A WebVTT cue's text as (voice, plain text) runs, in order.

A voice annotates only its own span (WebVTT 4.2.2), so ``<v Alice>Ship it?</v>
<v Bob>Not yet.</v>`` is two runs, and text outside every span is a run with no
voice. As in the WebVTT parser, ``<v>`` opens a span inside any still open, ``</v>``
closes the innermost, and an unclosed span runs to the end of the cue; text goes to
the innermost open voice. Other tags are formatting and are dropped.

A run with no word characters (the space or the "- " dash between two spans) is
dropped when the cue has words elsewhere, so it never becomes a turn of its own;
then adjacent runs of one voice merge. Raises ``TranscriptFileSkipped`` once the cue
holds more spans than a conversation can hold segments.

### `_voice_run_cues(runs: Sequence[tuple[Optional[str], str]], start: Optional[float], end: Optional[float]) -> List[TranscriptCue]`

One cue per voice run, sharing out the cue's time range by word count.

A cue gives no timing finer than its own range, so each run gets a consecutive
slice of it in proportion to its words, the first starting at the cue's start and
the last ending at its end (rounded to the millisecond); the runs stay in order
and do not overlap. A cue whose range is too short to give every run a slice of at
least a millisecond, or that has no usable range (a missing time, or an end not
after the start), leaves every run with the cue's own timing, for
``segments_from_cues`` to settle; those runs share that range.

### `_labeled(match: Optional[re.Match[str]]) -> Optional[re.Match[str]]`

### `_header_lines(content: Sequence[str]) -> List[Optional[re.Match[str]]]`

Per non-empty line, the speaker header that opens a turn there, if any.

"Name  0:03" headers win when a file has them, so a body line such as
"10:30 works for me" stays text. Otherwise "[00:01] Name" opens a turn only
when an untimed body line follows it: "[00:01] Hello there" followed by
another timed line is an inline-timestamped transcript, not a speaker.

### `_parse_header_turns(content: Sequence[str], headers: Sequence[Optional[re.Match[str]]]) -> List[TranscriptCue]`

### `_filename_datetime_match(stem: str) -> Optional[re.Match[str]]`

### `_zone(tz: Optional[str]) -> ZoneInfo`

### `_decode_transcript(data: bytes) -> Optional[str]`

Text of a transcript file, or ``None`` when the bytes are binary.

### `_txt_srt_cues(blocks: Sequence[Sequence[str]]) -> Optional[List[TranscriptCue]]`

A .txt read as SRT when most of its blocks are cues, else None.

Unlike a .srt, whose untimed blocks are not part of the format, a .txt keeps
them (a title, notes between quoted clips) as untimed text: reading it as SRT
only adds the timings and speakers, it never drops words.

### `_estimated_seconds(text: str) -> float`

### `_in_time_order(cues: Sequence[TranscriptCue]) -> Sequence[TranscriptCue]`

Cues sorted by start when the timed ones are out of order (stable).

An untimed cue keeps the start of the timed cue before it, so a continuation
stays with its turn.

### `_next_starts(cues: Sequence[TranscriptCue]) -> List[Optional[float]]`

For each cue, the start of the next cue that has one, in one reverse pass.

### `_name_key(name: str) -> str`

How speaker labels, the owner's name and People names compare: case and spacing aside.

### `_owner_keys(owner_name: Optional[str]) -> frozenset[str]`

The labels that name the owner: the whole name, or the first name alone.

A first name with another surname is someone else: with "Jane Doe" known, "Jane
Smith" is not the owner. When only one word of the name is known, a longer label
("Jane Doe") cannot be told apart from another person with that first name, so
only the word itself matches.

### `_segment_text(cue: TranscriptCue, *, bound: bool) -> str`

The cue's words, led by "Name: " when its speaker's name binds to no one.

A segment can only name its speaker through ``is_user`` or ``person_id``, so any
other name ("Alice Chen", or a label that was never a name, such as a recurring
"TODO" or an agenda heading) stays in the text rather than vanish. A generic
placeholder ("Speaker 2") names no one: the segment's ``SPEAKER_NN`` already
records the turn, and repeating it would only duplicate the app's own label.
Nor is a name added to text that already opens with it (``<v Alice>Alice: hi``).

### `_overview(segments: Sequence[TranscriptSegment], max_chars: int = 500) -> str`

### `_read_limited(open_member: Callable[[], object]) -> bytes`

### `_read_member(archive: ZipFile, info: ZipInfo) -> bytes`

### `_end_of_directory_at(tail: bytes) -> Optional[int]`

Where in the file's tail ``zipfile`` takes the classic end record from, or None.

The final 22 bytes when they hold a record with no comment; otherwise the last
signature, which must have a whole record behind it.

### `_declared_zip_directory(path: str) -> Optional[tuple[int, int]]`

The largest (entries, central-directory bytes) the end records zipfile reads could declare.

CPython versions differ in which zip64 record they read: the one the locator
points at, or the one just before the locator. Both are read, and each field
takes the largest value of the classic record and every zip64 record found; the
classic 0xFFFF / 0xFFFFFFFF markers only count when no zip64 record exists.

### `_is_transcript_member(info: ZipInfo) -> bool`

### `_looks_like_zip(path: str) -> bool`

is_zipfile, which older 3.11 releases let raise on a multi-disk zip64 locator.

### `_open_upload(upload_path: str, original_filename: str, tz: Optional[str]) -> _Upload`

The upload's transcript files, after every archive-wide limit is checked.

One bounded blocking step: it reads the end records and a capped central
directory, never a member's data.

### `_archive_entries(archive: ZipFile, tz: Optional[str]) -> List[_Entry]`

### `_release_upload(job_id: str, upload_path: str, upload: Optional[_Upload]) -> None`

Close the archive and delete the staged upload; the worker's last step, whatever happened.

### `_job_cancelled(job_id: str) -> bool`

Whether the user cancelled (or deleted) the job; a cancel is final.

Read before each file. Every status write the worker makes is also conditional
on it (``update_import_job_unless_cancelled``), so a cancel that lands between
this read and a write is never overwritten.

### `_record_cancelled_counts(job_id: str, processed: int, created: int, skipped: int) -> None`

The counts a cancelled import reached, so its history matches the conversations it left.

Progress is otherwise written only every 10 files. This writes the counters alone
(``update_import_job_progress``), never ``status``, so the cancel stands; a deleted
job is not recreated. Best effort: the import has already stopped.

### `_notify(uid: str, job_id: str, title: str, body: str, data: Dict[str, str]) -> None`

Push is best effort; delivery cannot change a committed import status.

### `_fail(uid: str, job_id: str, message: str) -> None`

### `async _settle_failure(settlement: _Settlement, uid: str, job_id: str, message: str) -> None`

Record the import's failure, even when a shutdown cancels the task while that write is queued.

The cancel can remove the queued write from the db pool before it begins; it is then
queued again, once, before the cancel goes on. A write that already began owns the
settlement, so the second attempt writes nothing.

### `_compressed_transcript_bytes(uid: str, segments: List[Any]) -> int`

Size of the transcript blob the conversation write path stores, before any encryption.

### `_import_file(job_id: str, uid: str, entry: _Entry, *, tz: Optional[str], source: ConversationSource, language_code: str, owner_name: Optional[str], people: Mapping[str, str]) -> bool`

Store one transcript file as a conversation; False when it was already imported.

Raises ``TranscriptFileSkipped`` with the user-facing reason when the file cannot be imported.
