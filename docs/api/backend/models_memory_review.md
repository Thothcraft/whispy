# `models.memory_review`

<small>`models/memory_review.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_review.py)</small>

Pure contract for deterministic canonical-memory review queue records.

## Functions

### `build_memory_review_conflict(*, fact: Dict[str, Any], conflict_with: List[str], authority: Optional[str] = None, source_commit_id: Optional[str] = None, source_item_revision: Optional[int] = None, source_content_hash: Optional[str] = None, source_short_term_id: Optional[str] = None, impact: Optional[float] = None, ttl_hours: int = 72, now: Optional[datetime] = None) -> Dict[str, Any]`

Build the stable document written by both legacy and canonical review paths.
