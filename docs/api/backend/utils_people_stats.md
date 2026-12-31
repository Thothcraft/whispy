# `utils.people_stats`

<small>`utils/people_stats.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/people_stats.py)</small>

Per-person conversation stats for the People list.

Computed on demand from the newest conversations rather than denormalized onto each conversation: the
scan is bounded (PEOPLE_STATS_SCAN_CAP), so counts for a very long history cover the most recent
conversations only.

**`PEOPLE_STATS_SCAN_CAP`** = `1000`


## Functions

### `aggregate_people_stats(conversations: Iterable[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]`

person_id -> {conversation_count, last_heard_at, talk_seconds, auto_conversation_count}.

``auto_conversation_count`` counts conversations where every label for that person was an
automatic match (``speaker_match_source`` set): matches the user never reviewed.

### `apply_people_stats(people: List[Any], stats: Dict[str, Dict[str, Any]]) -> None`

Attach stats to ``models.other.Person`` objects and refresh their confidence reasons.

### `collect_people_stats(conversations: Iterable[Dict[str, Any]], scan_cap: int = PEOPLE_STATS_SCAN_CAP, *, uid: Optional[str] = None, budget: Optional[ListReadBudget] = None) -> Dict[str, Dict[str, Any]]`

Aggregate stats over up to ``scan_cap`` rows of one newest-first conversation iterator.

The reader owns paging: ``database.conversation_scan.iter_conversations``
issues bounded cursor pages (never ``offset``), advances past invisible
rows so a tombstone inside the window cannot end the scan early (#19908),
and stops at its ``ListReadBudget`` — in which case the prefix it already
yielded is the honest partial result.

With ``uid``, the aggregate map is served from and stored to the
generation-namespaced ``database.people_stats_cache``: the generation and
entry resolve before the iterator is consumed, so a hit performs no
Firestore reads. A truncated scan is never stored.

## Internal functions

### `_as_utc(value: Any) -> Optional[datetime]`
