# `utils.episodes.f_join`

<small>`utils/episodes/f_join.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/f_join.py)</small>

Episode-join variant F: admission, marking an uncertain recorded-time join, and settling it.

Owns the F cohort and its fail-open contract: any failure keeps today's time-only join.

- ``admitted``: the Omi flag store rule ``episode_f_join`` first (``scripts/omi_flags.py set
  episode_f_join --rollout N`` ramps, ``--inactive`` kills within 15 to 60 s). With no rule, an
  unconfigured store, or one that never loaded, ``EPISODE_F_JOIN_PERCENT`` decides (default 0).
  ``EPISODE_F_JOIN_ENABLED=off`` overrides both.
- ``arm_fields``: stamps an episode with the arm admitted when it opened (``f_join_arm``), so
  closed-episode size is attributed to the arm that was live, not to the arm at close.
- ``uncertain`` / ``mark_pending``: at attach, a join to a live recorded-time owner 2 to 30 minutes
  after its last speech is marked ``pending_boundary[cid]``, naming the predecessor member it was
  measured against. Shorter gaps, overlaps, closes and meeting-held joins keep today's rules.
- ``settle``: at the conversation's first moment, Jev answers P(same occasion) over the
  predecessor's transcript tail and the new speech. Below ``MOVED_ON_THRESHOLD`` the join splits off.
- ``record_closed_size``: closed-episode size by arm for the ramp guardrails.

**`ARM_FIELD`** = `'f_join_arm'`

**`MARK_PENDING_ATTEMPTS`** = `3`


## Functions

### `admitted(uid: str) -> bool`

### `arm_fields(uid: str) -> dict[str, str]`

Attach to a newly opened episode: the arm live at open, for the closed-size metrics.

### `latest_member(episode: Mapping[str, Any], exclude: str) -> Optional[str]`

The member with the latest recorded activity, other than ``exclude`` (the candidate).

### `uncertain(uid: str, owner: Optional[Mapping[str, Any]], conversation_id: str, source: Optional[str], started_at: datetime) -> Optional[policy.Boundary]`

The ambiguous decision for an admitted join to a live owner after a 2 to 30 minute gap, else None.

### `mark_pending(uid: str, owner: Mapping[str, Any], placed: Mapping[str, Any], conversation_id: str, decision: policy.Boundary, pending: Mapping[str, Any], firestore_client: Any) -> None`

Keep the time-only join (Home hides it under the live row) and mark it for F at its first moment.

A lost compare-and-swap or any error leaves today's join unmarked.

### `synced_failed(error: BaseException) -> None`

A sync or late join's F decision raised: today's time-only join stands and the fallback is reported.

### `previous_transcript(uid: str, episode: Mapping[str, Any], conversation_id: str, pending: Mapping[str, Any], c: Any, *, people_read_limit: int = F_JOIN_PEOPLE_READ_LIMIT) -> str`

Read one retained predecessor, rechecking processing visibility before decoding or naming.

No photos or people projections: one conversation document and at most eight name documents.
The ordinary owner-only sharing visibility (``private``) does not block owner processing.

### `may_feed_llm(uid: str, row: Mapping[str, Any]) -> bool`

The privacy gate for any conversation whose speech F may send to Jev, as predecessor or candidate.

Fail-closed: a missing required field is not permission (``is_locked`` and ``discarded`` must be False).

### `gate_refusal_reason(uid: str, row: Mapping[str, Any]) -> Optional[str]`

First refusal in the privacy gate's evaluation order; no additional reads.

### `candidate_head(segments: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]`

The candidate's first ``F_JOIN_NEW_CHARS`` of speech, naming at most ``F_JOIN_PEOPLE_READ_LIMIT`` voices.

Bounded before any name lookup, so a long transcript costs the spec's reads and not one per voice.
Only the head reaches Jev (``f_boundary_state``), so the rest is never needed for naming.

### `later_member(episode: Mapping[str, Any], conversation_id: str, started_at: datetime) -> bool`

Another member recorded past the candidate's start. A split would leave the episode's recorded end
past the successor's start (recorded_window_overlap), so such a join keeps today's shape.

### `settle(uid: str, episode: Mapping[str, Any], conversation_id: str, pending: Mapping[str, Any], named: Sequence[Mapping[str, Any]], c: Any, *, started_at: datetime, member: bool = True, candidate_row: Optional[Mapping[str, Any]] = None, people_read_limit: int = F_JOIN_PEOPLE_READ_LIMIT) -> policy.Boundary`

F's answer for a marked join. Killed, no answer, an error or a timeout keeps today's join.

``member=False`` answers for a candidate not yet in the episode (a sync or late conversation placed
after the answer); the split then needs only the episode still live and no later member.

### `record_orphans(uid: str, detached: set[str], c: Any) -> None`

Observe each actual F detach once after record_moment's bounded retries.

At most two owner-link/episode reads for the one candidate in this call.
A transient gap between close and a successful successor is not an orphan.
No reads occur for flag-off or non-splitting moments (``detached`` is empty).

### `record_closed_size(closed: Mapping[str, Any]) -> None`

Members and recorded span of a closed episode by the arm it opened under (pre-ramp episodes: none).

## Internal functions

### `_transcript_tail(segments: Sequence[Any]) -> list[dict[str, Any]]`

Keep a bounded text tail before collecting any person ids for naming.

### `_candidate_refusal_reason(uid: str, conversation_id: str, row: Optional[Mapping[str, Any]], c: Any) -> Optional[str]`

The candidate's own privacy gate. A caller that holds the row passes it; otherwise one snapshot read.

### `_user_consent_allows(uid: str, c: Any) -> bool`

The user's current private cloud sync consent, checked just before Jev.

The conversation row carries a snapshot of the consent, so a toggle after the row was written is seen here.
A missing user document or field is not permission (fail closed).

### `_fallback(reason: str, *, site: str) -> None`

### `_split_still_clear(uid: str, episode: Mapping[str, Any], conversation_id: str, started_at: datetime, c: Any, *, member: bool = True) -> bool`

Re-reads the episode after Jev answered: a split is clear only while the episode is live and no
member recorded past the candidate's start. An unreadable episode keeps today's join.
