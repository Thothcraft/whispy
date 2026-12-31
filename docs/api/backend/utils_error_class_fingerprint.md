# `utils.error_class_fingerprint`

<small>`utils/error_class_fingerprint.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/error_class_fingerprint.py)</small>

Error-class fingerprints for prod ERROR+ log entries.

A class is ``exception type + raising site + logger`` when the entry carries an
exception, else ``app level + normalized message template + logger``. Ids,
numbers, addresses, quoted values and digit-bearing slugs are normalized out so
one code defect maps to one class regardless of the per-instance payload.
Identifier-shaped tokens - Firebase-UID-shaped 28-char alnum, base62 ids (20+
chars, digits or not), hex blobs, emails, UUIDs - are stripped from every
payload-derived component before fingerprinting (lead privacy rule 2026-10-29):
fingerprints and labels become Redis keys, GMP label values and log lines, so
they must never carry a user- or document-identifiable token.

Container logs arrive one line per entry, so multi-line tracebacks are stitched
back together per source before fingerprinting. Everything here operates on
already-normalized text: fingerprints and labels are the only payload-derived
strings that may leave this module, and they never contain raw log content.

**`UUID_RE`** = `re.compile('[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}')`

**`EMAIL_RE`** = `re.compile('[\\w.+-]+@[\\w-]+\\.[\\w.-]+')`

**`IP_RE`** = `re.compile('\\b\\d{1,3}(?:\\.\\d{1,3}){3}\\b')`

**`HEX_RE`** = `re.compile('\\b[0-9a-fA-F]{12,}\\b')`

**`FIREBASE_UID_RE`** = `re.compile('\\b[A-Za-z0-9]{28}\\b')`

**`B62_ID_RE`** = `re.compile('\\b[A-Za-z0-9]{20,}\\b')`

**`SLUG_RE`** = `re.compile('\\b(?=[A-Za-z0-9_-]*[A-Za-z])[A-Za-z0-9_-]*\\d{4,}[A-Za-z0-9_-]*\\b')`

**`QUOTED_RE`** = `re.compile('\'[^\']*\'|\\"[^\\"]*\\"')`

**`NUM_RE`** = `re.compile('\\b\\d+(?:\\.\\d+)?\\b')`

**`WS_RE`** = `re.compile('\\s+')`

**`LEVEL_LOGGER_RE`** = `re.compile('^(DEBUG|INFO|WARNING|ERROR|CRITICAL)(?::|\\s)\\s*([A-Za-z_][\\w.]*)?(?::|\\s)\\s*(.*)')`

**`EXC_SUFFIX`** = `'Error|Exception|Conflict|Interrupt|Exit|Failure|Cancelled|Timeout|Refused|Denied|Expired|Reset'`

**`EXC_RE`** = `re.compile('^([A-Za-z_][\\w.]*(?:' + EXC_SUFFIX + '))\\s*(?::|$)', re.M)`

**`EXC_LINE_RE`** = `re.compile('^([A-Za-z_][\\w.]*(?:' + EXC_SUFFIX + '))\\s*:')`

**`FRAME_LINE_RE`** = `re.compile('^\\s+File "([^"]+)", line (\\d+), in (\\w+)')`

**`FRAME_RE`** = `re.compile('File "([^"]+)", line (\\d+), in (\\w+)')`

**`TRACEBACK_START`** = `'Traceback (most recent call last):'`

**`SITE_FIELD_RE`** = `re.compile('\\bsite=([\\w./:-]+)')`

**`PYLOC_RE`** = `re.compile('\\b([\\w./-]+\\.py):(\\d+)')`

**`TEMPLATE_MAX`** = `100`

**`LABEL_TEMPLATE_MAX`** = `60`

**`FP_LABEL_MAX`** = `120`


## class `ErrorClassFingerprint`

Decorators: `dataclass(frozen=True)`

- **`fingerprint`** = `str`
- **`label`** = `str`
- **`level`** = `str`
- **`exception`** = `str | None`

## Functions

### `strip_identifiers(text: str) -> str`

Replace every identifier-shaped token, wherever it appears.

Covers emails, UUIDs, Firebase-UID-shaped 28-char alnum tokens, base62
ids (Firestore auto-ids, job/document ids, base64 blobs) and hex blobs -
including when they sit inside a path (``users/<fuid>/x``): separators are
token boundaries. Ordinary words and numbers survive.

### `normalize(text: str) -> str`

Replace id-like tokens so templates stay stable across instances.

### `extract_exception(text: str) -> str | None`

Last exception-like line wins: it is the raised exception, not a cause.

### `extract_site(text: str, payload: Mapping[str, Any] | None = None) -> str | None`

Raising site: innermost traceback frame, ``site=`` field, or file:line.

Every return value is identifier-stripped: a ``site=`` value or frame path
embedding a user/document id must not reach the fingerprint or label.

### `entry_text(entry: Mapping[str, Any]) -> str`

Best-effort message text from a Cloud Logging entry, never the payload.

### `entry_logger(entry: Mapping[str, Any]) -> str`

### `fingerprint_entry(entry: Mapping[str, Any]) -> ErrorClassFingerprint`

Classify one log entry (already traceback-stitched) into a class.

### `entry_source_key(entry: Mapping[str, Any]) -> str`

Entries from the same container interleave; stitching groups by source.

### `stitch_tracebacks(entries: list[dict]) -> list[dict]`

Reassemble per-source traceback blocks so exception and site join.

Container stdout/stderr is one Cloud Logging entry per line. A block starts
at the marker line, collects indented frame lines, and closes at the
exception line, which carries the class; frame-only output without a
closing exception line is flushed unchanged. Non-block lines pass through.
A level-header line ("WARNING x: ...") immediately preceding the marker is
absorbed into the block so the app level survives into the fingerprint -
without it, a warning-logged exception would use the standard thresholds.

## Internal functions

### `_first_line(text: str) -> str`
