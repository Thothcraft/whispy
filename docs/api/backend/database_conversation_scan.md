# `database.conversation_scan`

<small>`database/conversation_scan.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_scan.py)</small>

Single-pass, snapshot-cursor conversation reader for bounded scans.

People stats and speaker browsing walk the newest conversations. The retired
``fetch_page(limit, offset)`` contract made each page restart an unbounded
scan at the newest row and skip already-returned rows in Python, so a ten-page
scan re-read the same prefix ten times (5,500 documents for 1,000 visible
rows) and timed the People list out. ``iter_conversations`` instead streams
one bounded, newest-first pass: every page query carries a server-side
``limit``, pagination advances by ``start_after`` on the last raw snapshot —
never ``offset`` — and the caller's ``ListReadBudget`` bounds both raw
documents and wall-clock, so an exhausted budget returns the honest prefix
plus truncation state instead of hanging the request.

**`CONVERSATION_SCAN_MAX_DOCUMENTS`** = `2000`

**`CONVERSATION_SCAN_SECONDS`** = `20.0`

**`SPEAKER_BROWSE_SCAN_CAP`** = `1000`

**`SPEAKER_BROWSE_BATCH`** = `50`

**`PEOPLE_STATS_BATCH`** = `100`

**`PEOPLE_STATS_FIELD_PATHS`** = `('recording', 'id', 'is_locked', 'discarded', 'deleted', 'dream_duplicate_of', 'started_at', 'created_at', 'transcript_s`


## Functions

### `conversation_scan_budget(request: Any, *, route: str) -> ListReadBudget`

The request-scoped scan budget, anchored at the middleware start stamp.

### `iter_conversations(uid: str, *, limit: int = 1000, batch: int = 100, include_discarded: bool = False, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, field_paths: Optional[Sequence[str]] = None, budget: ListReadBudget, firestore_client: Any = None) -> Iterator[Dict[str, Any]]`

Yield visible conversations newest-first as one bounded single pass.

Pages advance by ``start_after`` on the last raw snapshot — invisible rows
advance the cursor too, so tombstones inside a window cannot end the scan
early. ``limit`` counts visible (yielded) rows. Iteration stops at the
visible target, end of data, or budget exhaustion; exhaustion leaves the
prefix yielded so far and marks ``budget.truncated``.

### `people_stats_scan(uid: str, *, budget: ListReadBudget, firestore_client: Any = None) -> Iterator[Dict[str, Any]]`

The People-stats recipe: the projection below over the shared reader.

### `speaker_browse_scan(uid: str, *, include_discarded: bool = False, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, budget: ListReadBudget, firestore_client: Any = None) -> Iterator[Dict[str, Any]]`

The speaker-browse recipe over the shared reader at its fixed cap/page shape.

## Internal functions

### `_scan_retry(budget: ListReadBudget) -> api_retry.Retry`

Retry transient transport failures inside the budget, never a deadline.

Firestore's default query retry also retries ``DeadlineExceeded``, which
would restart the budget-derived timeout instead of ending the scan. No
retry at all would turn one transient ``UNAVAILABLE`` into a 500.

### `_record_scan_truncation() -> None`
