# `utils.conversations.smart_merge_policy`

<small>`utils/conversations/smart_merge_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/smart_merge_policy.py)</small>

Deterministic rules for folding a conversation into its predecessor.

Everything here is pure: it reads decoded conversation dicts (transcripts
already decrypted by the database adapter) and returns verdicts or write
payloads. The Firestore transaction in ``database/smart_merge.py`` calls
``absorb_payloads`` with rows it re-read inside the transaction, so every
precondition is checked against current data, not the caller's snapshot.

Partition, exclusions and gap arithmetic follow the sync bridge
(``utils/sync/live_overlap.compatible_capture`` / ``assignment.auto_mergeable`` and
``models/conversation_continuity``) so the two merge paths agree on what a
device partition and a user-managed row are.

**`SMART_MERGE_FIELD`** = `'smart_merge'`

**`DECISION_FIELD`** = `'smart_merge_decision'`

**`ROLE_SURVIVOR`** = `'survivor'`

**`ROLE_DONOR`** = `'donor'`

**`_USER_MANAGED_FLAGS`** = `('user_title', 'starred', 'folder_user_set', 'sync_relevance_user_kept', 'has_photos', 'is_locked', 'manual_speaker_assi`

**`_FRAGMENT_ID`** = `re.compile('[A-Za-z0-9_.:\\-]{1,128}')`


## class `SkipReason`

Bounded reasons a pair never reaches Jev (metric label values).

- **`NOT_ELIGIBLE_SOURCE`** = `'not_eligible_source'`
- **`NOT_CAPTURE_END`** = `'not_capture_end'`
- **`CONVERSATION_NOT_ELIGIBLE`** = `'conversation_not_eligible'`
- **`USER_MANAGED`** = `'user_managed'`
- **`WAKE_WORD`** = `'wake_word'`
- **`NO_PREDECESSOR`** = `'no_predecessor'`
- **`PREDECESSOR_NOT_COMPLETED`** = `'predecessor_not_completed'`
- **`PREDECESSOR_USER_ENDED`** = `'predecessor_user_ended'`
- **`PREDECESSOR_REFRESH_PENDING`** = `'predecessor_refresh_pending'`
- **`GAP_OUT_OF_WINDOW`** = `'gap_out_of_window'`
- **`TOO_FEW_WORDS`** = `'too_few_words'`
- **`SPAN_CAP`** = `'span_cap'`
- **`SEGMENT_CAP`** = `'segment_cap'`
- **`FRAGMENT_CAP`** = `'fragment_cap'`
- **`REFRESH_UNAVAILABLE`** = `'refresh_unavailable'`
- **`FLATTEN_ANCESTOR_INVALID`** = `'flatten_ancestor_invalid'`
- **`FLATTEN_ANCESTOR_USER_MANAGED`** = `'flatten_ancestor_user_managed'`
- **`FLATTEN_ANCESTOR_CAP`** = `'flatten_ancestor_cap'`
- **`FLATTEN_CONTENT_CHANGED`** = `'flatten_content_changed'`
- **`WALLCLOCK_GAP_NEGATIVE`** = `'wallclock_gap_negative'`
- **`WALLCLOCK_TIME_INVALID`** = `'wallclock_time_invalid'`
- **`INTERVENING_DISCARDED`** = `'intervening_discarded'`

## class `PairCheck`

Decorators: `dataclass(frozen=True)`

- **`reason`** = `Optional[str]`
- **`gap_seconds`** = `Optional[float]`
- **`speech_gap_seconds`** = `Optional[float]`
- **`same_recording`** = `bool`

## Functions

### `smart_merge_state(row: Mapping[str, Any]) -> Mapping[str, Any]`

### `is_donor(row: Mapping[str, Any]) -> bool`

### `revision(row: Mapping[str, Any]) -> int`

### `refreshed_revision(row: Mapping[str, Any]) -> int`

### `refresh_owed(row: Mapping[str, Any]) -> bool`

A survivor whose transcript changed after its last completed refresh.

### `partition(row: Mapping[str, Any]) -> tuple[Any, Any, bool, Any]`

Unknown device is its own partition, never a wildcard (same rule as sync).

So is an estimated-clock run: its recorded gap to any other row is fiction.

### `user_managed(row: Mapping[str, Any]) -> bool`

### `user_ended(row: Mapping[str, Any]) -> bool`

The user stopped this capture themselves: a split we honor.

### `has_wake_word(segments: Sequence[Mapping[str, Any]]) -> bool`

### `word_count(segments: Iterable[Mapping[str, Any]]) -> int`

### `speech_bounds(row: Mapping[str, Any], segments: Sequence[Mapping[str, Any]]) -> Optional[tuple[float, float]]`

Absolute first-speech start and last-speech end, as sync assignment computes them.

### `fragment_of(row: Mapping[str, Any]) -> Optional[Fragment]`

### `ledger_fragments(row: Mapping[str, Any]) -> list[Fragment]`

The fragments a row represents: its ledger once it absorbed any, else itself.

### `newest_wallclock_fragment(row: Mapping[str, Any]) -> Optional[Fragment]`

The ledger fragment that finished last, by server wall time.

``started_at`` drifts on rollover generations, so the ledger's sort order
cannot be trusted to name the newest fragment; ``finished_at`` is a server
wall clock and does not drift. Ties resolve to the later ledger position.
An over-budget or malformed ledger proves nothing (``None``), leaving the
caller on the exact legacy policy — the fragment cap is never hidden by
truncation.

### `valid_fragment_id(value: Any) -> bool`

### `live_recording_origin(row: Mapping[str, Any]) -> Optional[str]`

The client recording id proving a row is a live rollover generation.

Live captures stamp ``external_data.recording_session_id`` per server
generation and ``recording_origin_id`` for the client's whole recording
(routers/listen/conversations.py). Both must be nonempty strings for the
origin to mean anything; sync rows carry neither.

### `fragment_segments(row: Mapping[str, Any], segments: Sequence[Mapping[str, Any]], fragment: Fragment) -> list[Mapping[str, Any]]`

The survivor's segments that belong to one fragment (by absolute start time).

### `stretch_before(a: Fragment, candidates: Iterable[Fragment]) -> list[Fragment]`

Up to four fragments that chain into A with gaps under 30 minutes, oldest first.

### `new_conversation_skip(row: Mapping[str, Any], segments: Sequence[Mapping[str, Any]], *, capture_end: bool, before_processing: bool = False) -> Optional[str]`

Why the just-finished conversation cannot join anything, or ``None``.

### `predecessor_status_skip(row: Mapping[str, Any]) -> Optional[str]`

Checks that need only the projected metadata row.

### `check_pair(survivor: Mapping[str, Any], survivor_segments: Sequence[Mapping[str, Any]], new: Mapping[str, Any], new_segments: Sequence[Mapping[str, Any]], *, wallclock_gap: bool = False, last_fragment_row: Optional[Mapping[str, Any]] = None) -> PairCheck`

Full deterministic gate for (survivor, new), both decoded and current.

With ``wallclock_gap`` the recorded/speech-gap window is replaced by the
server wall clock, but only for a pair proven to be generations of one
client recording: the newest-``finished_at`` ledger fragment's own row must
carry ``external_data`` live stamps whose ``recording_origin_id`` equals
the new row's. Any absent or mismatched proof falls back to the exact
legacy policy; ``last_fragment_row`` supplies the fragment's decoded row
when the newest fragment is a donor tombstone rather than the survivor.

### `rebase_donor_segments(survivor: Mapping[str, Any], survivor_segments: Sequence[Mapping[str, Any]], donor: Mapping[str, Any], donor_segments: Sequence[Mapping[str, Any]], *, uid: str | None = None, observations: list[dict] | None = None) -> list[dict[str, Any]]`

Survivor transcript followed by the donor's, on the survivor's absolute timeline.

Conversation-local speaker numbers are reallocated so a donor voice can
never collapse into a different survivor voice with the same number; the
refresh's speaker resolution may later unify genuinely equal voices.
Segment ids are kept, so an undo can remove exactly the donor's segments.

### `absorb_payloads(survivor: Mapping[str, Any], survivor_segments: Sequence[Mapping[str, Any]], donor: Mapping[str, Any], donor_segments: Sequence[Mapping[str, Any]], *, merged_at: datetime, decision: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]`

Decoded survivor update and donor tombstone update for one absorb.

## Internal functions

### `_epoch(value: Any) -> Optional[float]`

### `_check_pair_legacy(survivor: Mapping[str, Any], survivor_segments: Sequence[Mapping[str, Any]], new: Mapping[str, Any], new_segments: Sequence[Mapping[str, Any]]) -> PairCheck`

### `_wall_times(row: Mapping[str, Any]) -> Optional[tuple[datetime, datetime]]`

### `_last_fragment_row_eligible(row: Mapping[str, Any], survivor_id: str) -> bool`

A retained donor row proves lineage only as a completed row or as the
genuine smart-merge tombstone this survivor already absorbed.

### `_check_pair_wallclock(survivor: Mapping[str, Any], survivor_segments: Sequence[Mapping[str, Any]], new: Mapping[str, Any], new_segments: Sequence[Mapping[str, Any]], last_fragment_row: Optional[Mapping[str, Any]]) -> Optional[PairCheck]`

Same-recording wall-clock gate; ``None`` means no proof, run legacy.

### `_stronger_protection(*levels: Optional[str]) -> str`
