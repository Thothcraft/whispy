# `utils.dream_prescan`

<small>`utils/dream_prescan.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_prescan.py)</small>

Deterministic no-LLM pre-scan: hand hunt passes concrete cleanup targets.

69% of completed passes apply nothing because hunts (passes with no dirty work)
explore from scratch. This scan reads only bounded projected metadata — never
decrypted content — and returns candidate cleanup refs for the people and task
signals the cleanup edits already validate. It measures recall in shadow and,
for a served cohort, puts its refs in front of the seed targets. It must never
skip or fail a pass: every error returns an empty scan.

**`PEOPLE_LIMIT`** = `500`

**`TASK_LIMIT`** = `300`

**`MAX_REFS`** = `16`

**`TASK_DUPLICATE_RATIO`** = `0.85`

**`EDIT_DISTANCE_MIN_CHARS`** = `5`

**`MAX_TEXT_COMPARISONS`** = `2000`

**`COMMON_WORDS`** = `frozenset({'thanks', 'okay', 'yeah', 'hello', 'canadian', 'sorry', 'welcome'})`

**`SPEAKER_LABEL`** = `re.compile('^(speaker|person)\\s*\\d+$')`

**`PEOPLE_FIELDS`** = `('name', 'aliases', 'is_dismissed', 'user_confirmed', 'is_user_created', 'pinned', 'label_evidence')`

**`TASK_FIELDS`** = `('source', 'status', 'completed', 'deleted', 'due_at', 'owner', 'account_generation', 'description', 'folder_id', 'manua`

**`EMPTY_COUNTS`** = `{'people_dupes': 0, 'junk_names': 0, 'task_dupes': 0}`


## Functions

### `normalized_name(value)`

Casefolded name with punctuation replaced and diacritics stripped.

### `within_one(left, right)`

True when the strings differ by at most one edit.

### `is_junk_name(name)`

A name that is clearly not a person name; deliberately conservative.

### `scan_people(uid, firestore_client)`

Unprotected, not-dismissed people from one projected, name-ordered page.

### `scan(uid, *, firestore_client = None) -> dict`

Bounded projected cleanup candidates: ``refs`` (ordered, <= MAX_REFS) and per-signal counts.

Fails open: any error logs one ``dream_lever_error`` line and returns an empty scan.

### `serve_targets(seed, refs, limits) -> int`

Serve arm: put scan refs first in the seed targets, inside the seed byte ceiling.

Dirty targets are never removed; only the prepended refs are dropped when the
serialized seed would exceed ``dream_seed.byte_ceiling``. Returns refs served.

### `applied_hits(report, refs) -> int`

Applied outcomes whose staged target is one of the scan refs.

## Internal functions

### `_client(firestore_client = None)`

### `_name_keys(row)`

### `_duplicate_people(candidates)`

Refs of unprotected people tied by equal normalized names/aliases or one edit.

### `_scan_tasks(uid, firestore_client)`

Refs of active generated tasks grouped by merge metadata with near-equal text.
