# `utils.episodes.service`

<small>`utils/episodes/service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/service.py)</small>

Episode orchestration: moments in, compact state and atomic membership out.

Entry points (all synchronous, fail-open, run on a worker thread by callers):

- ``attach_conversation``: a conversation's first live speech. Open or join the
  live episode by the cheap rules alone, with no model call, so the episode, its
  start and its member conversations exist from the first words. An ambiguous
  gap joins provisionally (``pending_boundary``) and the conversation's first
  moment settles it with Jev, splitting it off when the user moved on.
- ``record_moment``: a moment ended (a pause or a word-budget rollover in the
  live stream, or its conversation finalized). Decide the boundary, run the one
  cheap incremental update on the previous state plus this moment's new text,
  and store the result with a compare-and-swap.
- ``attach_synced_intake``: a sync (WAL) conversation the moment intake
  persisted it. It joins the live episode covering its span right away, so
  Home folds it under the live row from its first appearance instead of only
  after enrichment finishes. Retained speech merges into its notes with content
  receipts. Recorded-time ownership selects a covering live or closed episode;
  without an owner it creates a closed historical episode and leaves live
  navigation alone. The rollback path retains the former last-closed rejoin.
- ``on_conversation_finalized``: the conversation's normal processing has
  completed. Apply any trailing text the live stream did not deliver, then
  reconcile the provisional items heard in it against the tasks that
  processing saved (the shadow precision metric). A sync-finalized
  conversation that never attached (no realtime stream carried it) joins the
  episode covering its span here, as a parallel capture — the safety net
  for a row that landed before intake could attach it.
- ``close_on_finalize``: a conversation just ended (a client finalize, or the
  server ending an occasion conversation). Its live episode closes at once, and
  the next words open a new one. The ended conversation never reopens it or
  opens another; its tail and reconciliation land on the closed episode.
- ``wrap_up``: the user asked to wrap up now; the episode closes at once.
- ``live_episode`` / ``episode_for_conversation``: reads for the API, which
  close an idle live episode lazily.

**`_LAST_CLOSED_CACHE_MAX`** = `10000`

**`_CLOSE_CONFLICT_RETRY_SECONDS`** = `60`

**`_OUTPUT_LANGUAGE_CACHE_SECONDS`** = `4 * 60 * 60`

**`_OUTPUT_LANGUAGE_CACHE_MAX`** = `20000`

**`RECONCILE_TRIGGERS`** = `frozenset({'capture_end', 'client_finalize', 'server_recovery', 'sync_update', 'capture_group'})`

**`CLIENT_FINALIZE`** = `'client_finalize'`

**`SYNC_UPDATE`** = `'sync_update'`

**`FINALIZE_MIN_WORDS`** = `8`


## class `AdmissionClosed(Exception)`

The audio close already owns the capture: a late admission attached nothing.

## class `Collaborators`

Seams for tests; production uses the module defaults.

Decorators: `dataclass`

- **`invoke`** = `Optional[Callable[..., Any]]`
- **`ask`** = `Optional[Callable[..., Any]]`
- **`tz_name`** = `Optional[str]`
- **`firestore_client`** = `Any`
- **`saved_tasks`** = `Optional[Callable[[str, str], list[dict]]]`
- **`people_names`** = `Optional[Callable[[str, list[str]], dict[str, str]]]`
- **`owner_name`** = `Optional[Callable[[str], Optional[str]]]`
- **`now`** = `Optional[Callable[[], datetime]]`
- **`extras`** = `dict[str, Any]`

## Functions

### `new_episode(*, conversation_id: str, started_at: datetime, last_activity_at: datetime, calendar_identity: Optional[str], now: datetime) -> dict[str, Any]`

### `settle_episode_for_read(uid: str, episode: dict[str, Any], c: Collaborators) -> dict[str, Any]`

Reuse a successful close; one exact read only when another writer won.

### `attach_conversation(uid: str, conversation_id: str, source: Optional[str], *, started_at: datetime, ended_at: Optional[datetime] = None, collaborators: Optional[Collaborators] = None) -> str`

A conversation's first live speech joins or opens the live episode. No model call; never raises.

### `record_moment(uid: str, moment: MomentInput, collaborators: Optional[Collaborators] = None, *, member_episode_id: Optional[str] = None) -> str`

`@conversation_scope`

Returns a bounded outcome label. Never raises.

### `on_conversation_finalized(uid: str, conversation_id: str, row: Mapping[str, Any], *, trigger: str, absorbed_from: Optional[str] = None, collaborators: Optional[Collaborators] = None) -> str`

After the conversation's normal processing. Returns an outcome label; never raises.

### `close_on_finalize(uid: str, conversation_id: str, *, trigger: str, source: Any = None, collaborators: Optional[Collaborators] = None) -> str`

A conversation just ended: close the live episode it belongs to now. Never raises.

Callers run this when the finalize starts, before the conversation's processing, so the app's
next read shows no live episode and the next words open a new one. ``on_conversation_finalized``
repeats it after processing; a second close is a no-op.

### `attach_recorded(uid, conversation_id, row, started, finished, c, *, pending_transcription = False, new_occasion = False, deadline_floor = None, detach_from = None, admission = False) -> dict[str, Any]`

### `repair_closed_live_members(uid: str, episode: Mapping[str, Any], c: Collaborators) -> bool`

Lazy repair; uncertainty retains membership, while composition excludes active captures.

### `attach_synced_intake(uid: str, conversation_id: str, row: Mapping[str, Any], *, collaborators: Optional[Collaborators] = None) -> str`

A sync conversation at the moment intake persisted it: join the episode covering it now.

Without this, a landed WAL clip stays a standalone Home row until its
enrichment finalizes (``on_conversation_finalized``), which offline sync
can leave minutes behind. The join is the same one the finalize-time path
makes (``_attach_synced``): never opens an episode, merges retained speech into
the member's notes through idempotent recovery moments, and joins
only the current live episode covering its span or rejoins the
silence-closed one it belongs to, and a conversation already owned by an
episode (live or closed) never moves.
Fail-open; returns a bounded outcome label; never raises.

### `wrap_up(uid: str, episode_id: str, *, conversation_id: Optional[str], collaborators: Optional[Collaborators] = None) -> Optional[dict[str, Any]]`

The user's "Wrap up now": the episode closes at once, and a second wrap-up is a no-op.

``conversation_id`` is the conversation still being finished: its items stay provisional
until its processing reconciles them onto this closed episode, and it never reopens it.

### `dismiss_item(uid: str, episode_id: str, item_id: str, *, collaborators: Optional[Collaborators] = None) -> Optional[dict[str, Any]]`

The user's Undo on a captured item: it is dismissed, and never reconciled into a task.

### `live_episode(uid: str, *, collaborators: Optional[Collaborators] = None) -> Optional[dict[str, Any]]`

### `episode_for_conversation(uid: str, conversation_id: str, *, collaborators: Optional[Collaborators] = None) -> Optional[dict[str, Any]]`

### `last_closed_episode(uid: str, *, collaborators: Optional[Collaborators] = None, fresh: bool = False, now: Optional[float] = None) -> Optional[dict[str, Any]]`

The discoverable closed recap, behind the short live-poll cache.

``/v1/episodes/live`` polls often while a live surface is on screen, and the
recap changes only when an episode closes, so it is served from a per-process
cache for ``LAST_CLOSED_CACHE_SECONDS``. Callers reading it for
recovery navigation (no live episode on screen) pass ``fresh`` and always
read through; that also refreshes the cache.

### `reset_for_tests() -> None`

### `episode_by_id(uid: str, episode_id: str, *, collaborators: Optional[Collaborators] = None) -> Optional[dict[str, Any]]`

### `to_wire(episode: Optional[Mapping[str, Any]]) -> Optional[dict[str, Any]]`

Only the client-visible projection; applied offsets, usage and speaker keys stay server-side.

### `mentor_episode_state(uid: str) -> Optional[str]`

The compact live state for the mentor lane, or None. Never raises.

## Internal functions

### `_now(c: Collaborators) -> datetime`

### `_tz(uid: str, c: Collaborators) -> str`

### `_named_segments(uid: str, segments: Sequence[Mapping[str, Any]], c: Collaborators, *, person_limit: Optional[int] = None) -> list[dict[str, Any]]`

Attach stored person names so the model never sees only "Speaker 2" for a known voice.

### `_owner_name(uid: str, c: Collaborators) -> str`

Look up the owner's name once; an explicit fallback avoids a second auth read.

### `_language_cache_get(key: tuple[str, str, str, str, int]) -> Optional[str]`

### `_language_cache_set(key: tuple[str, str, str, str, int], language: str) -> None`

### `_episode_language_inputs(uid: str, session_id: str, moment: MomentInput, c: Collaborators) -> tuple[str, str]`

Resolve and memoize conversation language and user preference for this session.

### `_empty_episode(moment: MomentInput, now: datetime, *, started_at: Optional[datetime] = None, previous: Optional[Mapping[str, Any]] = None) -> dict[str, Any]`

### `_with_conversation(episode: Mapping[str, Any], conversation_id: str, source: Optional[str]) -> dict[str, Any]`

### `_carry_hard_cap_state(successor: dict[str, Any], previous: Mapping[str, Any], carried_items: Sequence[Mapping[str, Any]]) -> None`

Keep the running summary and unresolved tasks when a long occasion rotates at its cap.

### `_retain_activity(uid: str, episode: Optional[dict[str, Any]], conversation_id: str, at: datetime, c: Collaborators) -> Optional[dict[str, Any]]`

Speech owns liveness; notes consumption and its provider are independent.

### `_close(uid: str, episode: Mapping[str, Any], reason: str, c: Collaborators, *, now: datetime, detach: Optional[str] = None, closing: Optional[str] = None, carry_to_successor: Optional[str] = None, carried_items: Optional[list[dict[str, Any]]] = None, preserve_for_reconciliation: bool = False, extra_fields: Optional[Mapping[str, Any]] = None, split_after: Optional[datetime] = None, retained_member_window: bool = False, f_detaches: Optional[set[str]] = None, synced_f: bool = False) -> Optional[dict[str, Any]]`

Close once, returning committed state; None when the compare-and-swap loses.

``detach`` rewrites a provisional member's link into its successor.
``closing`` keeps that member's items for finalization without reopening.
``preserve_for_reconciliation`` keeps other members' provisional items.

### `_pending(episode: Optional[Mapping[str, Any]]) -> dict[str, dict[str, Any]]`

Provisional joins awaiting their first moment, by conversation id.

### `_idle_closed_at(episode: Mapping[str, Any], now: datetime) -> datetime`

An idle episode ended when its quiet reached the close gap, not when a later read noticed.

### `_close_stale_current(uid: str, episode: Optional[Mapping[str, Any]], c: Collaborators, now: datetime) -> Optional[dict[str, Any]]`

Close an idle live episode, or one a wrap-up left live (written before wrap-ups closed at once).

### `_close_pending_wrap_up(uid: str, episode: Optional[Mapping[str, Any]], c: Collaborators, now: datetime) -> bool`

### `_closed_owner(uid: str, episode: Optional[Mapping[str, Any]], moment: MomentInput, c: Collaborators) -> Optional[dict[str, Any]]`

Every closed member stays with its original owner; only a new conversation opens the successor.

### `_select_carried_segments(uid: str, episode: Mapping[str, Any], fragments: Sequence[Any], c: Collaborators, *, all_shards: bool) -> tuple[list[Mapping[str, Any]], dict[str, set[str]], dict[str, set[str]], dict[str, float]]`

Select pending transcript groups already owned by the same episode.

Conversation-local cursors and receipts stay separate even when their text
is folded into one LLM update. A boundary that opened another episode never
calls this helper, so an earlier occasion's buffer remains for finalization.

### `_attach_once(uid: str, conversation_id: str, source: Optional[str], started_at: datetime, c: Collaborators, *, ended_at: Optional[datetime] = None) -> str`

### `_settle_boundary(uid: str, episode: Optional[Mapping[str, Any]], moment: MomentInput, facts: policy.MomentFacts, text: str, c: Collaborators, now: datetime, named: Sequence[Mapping[str, Any]] = (), short: bool = False, f_detaches: Optional[set[str]] = None)`

Settle provisional joins and keep continuing members with their original owner.

### `_record_moment_once(uid: str, moment: MomentInput, c: Collaborators, *, member_episode_id: Optional[str] = None, f_detaches: Optional[set[str]] = None) -> str`

### `_saved_tasks(uid: str, conversation_id: str, c: Collaborators) -> list[dict]`

### `_finalize_closes(uid: str, trigger: str, source: Any) -> bool`

A client finalize always ends the occasion; the server ending a conversation does when it is one.

An occasion conversation (``config/occasion_conversations.py``) spans the whole occasion, so its
end by silence or recovery is the episode's end. Other conversations (desktop capture) still
split on short silences and keep their episode until the boundary rules close it. A sync
conversation is never a boundary: its finalize is when offline sync processed it, not when
its speech ended.

### `_close_for_finalize(uid: str, episode: Optional[Mapping[str, Any]], conversation_id: str, trigger: str, c: Collaborators, now: datetime) -> str`

### `_sync_member_updates(episode: Mapping[str, Any], conversation_id: str, source: Optional[str], *, finished: Optional[datetime], started: datetime, now: Optional[datetime] = None) -> dict[str, Any]`

Membership plus the clip's speech as activity: sync speech keeps the occasion's clock honest.

``commit_moment``/``update_episode`` merge ``last_activity_at`` as a max, so a
join racing a live moment can never move the clock backwards.

### `_join_live_synced(uid: str, episode: Mapping[str, Any], conversation_id: str, row: Mapping[str, Any], started: datetime, finished: Optional[datetime], c: Collaborators) -> str`

### `_rejoin_closed_synced(uid: str, conversation_id: str, row: Mapping[str, Any], started: datetime, finished: Optional[datetime], c: Collaborators, *, allow_reopen: bool) -> str`

A late WAL clip lands on the silence-closed episode it belongs to, never a newer one.

Only ``gap``/``idle`` closes rejoin — silence, not a user's finalize or
wrap-up and not a hard boundary. When the closed episode is the most recent
one and no newer episode exists it reopens (the occasion's late captures
continue it); when a newer episode owns the now, the clip attaches as a
member of the closed one without reopening it. Sync still never opens a
brand-new episode.

### `_synced_f_verdict(uid: str, conversation_id: str, row: Mapping[str, Any], started: datetime, finished: datetime, c: Collaborators)`

Variant F for a sync or late conversation: its whole transcript answers before it is placed.

Returns the owner and F's boundary, or None when F does not decide this join.

### `_attach_recorded_synced(uid: str, conversation_id: str, row: Mapping[str, Any], started: datetime, finished: datetime, c: Collaborators, *, attempts: Optional[dict[str, dict[str, Any]]] = None) -> dict[str, Any]`

Place a sync or late conversation on its recorded span and return the episode it joined or opened.

Variant F may split it into its own occasion. Every failure keeps today's placement.

``attempts`` is the state one sync attach shares across the lost-CAS retries of ``sync_attach``.
Jev answers once, on the first attempt. A retry places the conversation the way that answer
decided, and the owner closes at most once, so one sync attach asks Jev at most one question.

### `_attach_synced_once(uid: str, conversation_id: str, row: Mapping[str, Any], c: Collaborators, *, attempts: Optional[dict[str, dict[str, Any]]] = None) -> str`

A sync-finalized conversation joins its recorded-time owner (or forms a closed one).

The branch below the recorded-time switch is the legacy rollback path.

Offline-sync (WAL) conversations never attach at first words: no realtime
stream carries them. When one lands inside the live episode's span it joins
as a parallel capture — a member, so Home folds it under the live row. Its speech
also extends the episode's last activity, so an idle close cannot fire while
sync speech keeps landing late. When the covering episode already closed on
silence (``gap``/``idle``) the clip rejoins it (``_rejoin_closed_synced``).
A sync conversation is never an occasion boundary: it cannot close the live
episode, cannot open one, and a user, wrap-up or hard-boundary close stays
closed.

### `_no_owner(rows, started, finished)`

An occasion variant F has just split off: it opens its own episode rather than joining a neighbour.

### `_record_recovered(uid: str, episode_id: str, conversation_id: str, row: Mapping[str, Any], c: Collaborators, *, owner = None) -> str`

### `_attach_synced(uid: str, conversation_id: str, row: Mapping[str, Any], c: Collaborators, *, absorbed_from: Optional[str] = None) -> str`

### `_repoint_sync_donors(uid: str, survivor_id: str, row: Mapping[str, Any], c: Collaborators) -> None`

Sync intake merged earlier clips into this one: live-episode members follow the survivor.

Clips join at intake, so a donor can already be a member when a later
segment folds it into the canonical row (``sync_merged_from``). Same
repoint as a smart-merge donor, so Home never keeps a dead member.

### `_on_finalized(uid: str, conversation_id: str, row: Mapping[str, Any], trigger: str, absorbed_from: Optional[str], c: Collaborators) -> str`

### `_end_discarded(uid: str, conversation_id: str, row: Mapping[str, Any], trigger: str, c: Collaborators) -> None`

Hide discarded members and remove their contribution to recorded activity.

### `_repoint_absorbed(uid: str, episode: Mapping[str, Any], donor_id: str, survivor_id: str, c: Collaborators) -> None`

Smart merge folded the donor into the survivor: the episode follows the survivor id.

### `_reconcile(uid: str, episode: Mapping[str, Any], conversation_id: str, absorbed_from: Optional[str], row: Mapping[str, Any], c: Collaborators) -> str`

Provisional items heard in this conversation become kept (a saved task) or dropped.

### `_wire_heading(heading: Any) -> str`
