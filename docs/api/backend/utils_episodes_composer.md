# `utils.episodes.composer`

<small>`utils/episodes/composer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/composer.py)</small>

Episode composer: one strong summary per closed episode.

The live incremental notes (``incremental.py``) are a cheap preview written by a small
model that only sees a few minutes at a time. Once an episode is closed and every retained
member conversation has finished processing, the composer reads the members' own summaries
plus the episode's full transcript in one ``episode_composer`` call and replaces the
episode's title, notes and moments with a whole-episode summary and a handful of chapters.

It runs again when the episode's evidence changes (a late member finishes, sync upgrades a
transcript, a member is discarded): the ``composed_fingerprint`` over retained members and
their transcripts remains the composed-state stamp. A narrower speech/name/membership trigger
and a bounded background quiet window avoid paying for label-only updates. Kill switch: ``EPISODE_COMPOSER`` (on unless set off). Never
raises to callers.

``EPISODE_COMPOSER_THRIFT`` (on unless set off) keeps paid composes: a parse failure gets
one repair retry over the bad output alone, a short episode may ship a title and lede with no
chapters, a superseded result is stored and the episode marked pending, and paid failures stop
at two per evidence. Off restores the previous discard-and-retry behavior and the four-failure
cap. Every run and every paid call carries a bounded trigger label (close, read, member_final,
settle, repair).
repaired or synced more than ``EPISODE_LATE_COMPOSE_AFTER_HOURS`` (48h) after capture is
deferred: it keeps the first member's title and composes when its page is first opened
(``schedule_opened``), with a read-side grace exit. Kill switches: ``EPISODE_COMPOSER`` and
``EPISODE_COMPOSER_THRIFT`` (both on unless set off). Never raises to callers.

**`_DONE`** = `{'completed'}`

**`_TURN_SECONDS`** = `60`

**`_TURN_GAP_SECONDS`** = `15`

**`_WINDOW_SECONDS`** = `600`

**`_CLOCK_SLACK_MINUTES`** = `2`

**`_OUTPUT_RULES`** = `'Return JSON only:\n{{"title": "<= 7 words, specific to what happened",\n "emoji": "one emoji",\n "lede": "one or two se`

**`REPAIR_SYSTEM_PROMPT`** = `'You repair a malformed JSON reply from an episode summarizer. Return JSON only, in exactly this shape:\n{{"title": "<= `

**`SYSTEM_PROMPT`** = `'You write the page people read for an "episode": one continuous stretch of {owner}\'s day captured by a wearable. It ca`

**`_BULLET_LINE`** = `re.compile('^(\\s*)(?:[-*+•]|\\d+[.)])\\s+(.*)$')`


## class `ComposeFailed(RuntimeError)`

## Functions

### `fingerprint(members: Sequence[Mapping[str, Any]]) -> str`

Changes when membership, any member's transcript text or timing, or its own summary changes.

### `evidence_trigger(row: Mapping[str, Any]) -> str`

Only speech and resolved names buy a new compose; labels and summaries remain prompt inputs.

### `notes_hash(state: Mapping[str, Any]) -> str`

Detects a later per-moment write (a closing tail, a sync replay) over composed notes.

### `speech_times(row: Mapping[str, Any]) -> list[datetime]`

Every segment's start: moments end on speech, which a merged line's own clock would cut short.

### `transcript_lines(row: Mapping[str, Any], owner: str, tz: ZoneInfo) -> list[tuple[datetime, str]]`

One line per speaker turn: batch units cut speech every few seconds, and repeating the clock and
the name on each fragment costs more tokens than the words. A turn still restarts each
``_TURN_SECONDS`` so a chapter can open inside a long monologue.

### `build_messages(members: Sequence[Mapping[str, Any]], *, owner: str, tz: ZoneInfo, language: str, context: Optional[tuple[str, str]] = None) -> list[tuple[str, str]]`

### `build_repair_messages(content: str) -> list[tuple[str, str]]`

The one repair retry: the bad output alone, never the transcripts.

### `parse(content: str) -> dict[str, Any]`

### `line_span(lines: Sequence[tuple[datetime, str]]) -> tuple[Optional[datetime], Optional[datetime]]`

The span the model saw: first and last transcript line clock, the same origin as the labels.

### `wire_points(value: Any) -> list[dict[str, Any]]`

The stored points of a moment as the client sees them; anything malformed is dropped.

### `to_updates(data: Mapping[str, Any], members: Sequence[Mapping[str, Any]], tz: ZoneInfo, spans: Optional[Sequence[tuple[str, Optional[datetime], Optional[datetime]]]] = None, times: Optional[Mapping[str, Sequence[datetime]]] = None) -> dict[str, Any]`

``spans`` are (member id, first line, last line) and ``times`` each member's line instants, on the
transcript clock the model saw.

### `has_notes(member: Mapping[str, Any]) -> bool`

Whether a member's own notes can stand in for a composed episode.

### `single_member_updates(member: Mapping[str, Any]) -> dict[str, Any]`

A one-conversation episode from that conversation's own notes: no model call.

The episode page and the conversation detail must agree, so the mapping is explicit:
title and emoji from the notes, the lede from the gist (or the overview when the notes
have no sections), one chapter per section with its bullets as points, follow-ups from
the open action items, and people from the participants.

### `invoke_model(uid: str, messages: list[Any], *, tools: Optional[list[dict[str, Any]]] = None) -> Any`

### `compose(uid: str, episode_id: str, *, collaborators: Any = None, force: bool = False, background: bool = False, trigger: str = 'close') -> str`

Compose a closed episode once its members are done. Returns an outcome label; never raises.

### `is_late(episode: Mapping[str, Any], *, now: Optional[datetime] = None) -> bool`

Whether the capture is older than the late threshold at this moment.

### `is_deferred(episode: Optional[Mapping[str, Any]]) -> bool`

Whether this episode is waiting for its first open instead of composing at finalize.

### `defer_late_compose(uid: str, episode: Mapping[str, Any], c: Any) -> bool`

Defer a late episode's compose to its first open. Returns whether it is deferred.

A failed stamp falls through to today's behavior (compose at finalize), so a write
fault never strands an episode's notes.

### `schedule_after_close(uid: str, episode_id: str, *, episode: Optional[Mapping[str, Any]] = None, collaborators: Any = None, trigger: str = 'close') -> bool`

Close/finalize scheduling: a late episode waits for its first open instead.

### `schedule_opened(uid: str, episode: Optional[Mapping[str, Any]], *, collaborators: Any = None) -> bool`

The episode page was opened: a deferred late episode composes now, at most once per window.

### `settle_delay(episode: Mapping[str, Any], *, now: Optional[datetime] = None) -> float`

A ten-minute quiet window, bounded by 25 minutes from the first uncomposed arrival.

### `needs_compose(episode: Optional[Mapping[str, Any]], *, visible_member_ids: Optional[Sequence[str]] = None, opened: bool = False) -> bool`

`@phase_shadow.compare('episode_composer')`

Cheap read-side check; the fingerprint decides for real inside ``compose``.

``visible_member_ids``, when the caller already read the members, catches a member
discarded or deleted directly on its conversation after the compose. A visible change
(members, notes drift, a regeneration request) always qualifies; the failure backoff
only holds back retries of an episode that was never composed.

``opened`` is the episode page's own read: it composes a deferred late episode now.
Every other read leaves a deferred episode alone until its grace window ends.

### `async retry_settled_composes() -> None`

Process-local deferral, like the existing executor; reads/finalizes recover work after restart.

### `schedule(uid: str, episode_id: str, *, collaborators: Any = None, throttle: bool = False, trigger: str = 'close') -> bool`

Compose in the background once per (uid, episode) at a time. Returns whether it was queued.

``throttle`` (read-side callers) skips an episode this process queued in the last few minutes,
so an episode still waiting on a member is not re-read on every list request. ``trigger`` is
the bounded origin label (close|read|member_final|settle) carried to the compose metric.

### `after_finalized(uid: str, conversation_id: str, outcome: str, collaborators: Any = None, *, row: Optional[Mapping[str, Any]] = None) -> str`

A member finished: once its episode is closed and every member is done, compose it.

### `schedule_for_conversation(uid: str, conversation_id: str, *, collaborators: Any = None, row: Optional[Mapping[str, Any]] = None, transcript_updated: bool = False) -> None`

### `transcript_projected(uid: str, row: Mapping[str, Any], *, firestore_client: Any = None) -> None`

Post-commit signal, before playback/enrichment can stall. No model call on this thread.

### `owns_closed_notes(uid: str, episode: Mapping[str, Any], conversation_id: str, c: Any) -> bool`

Whether the composer will write this closed episode's notes, so a per-moment write may skip
its model call. Every other retained member must already be done (else compose would wait,
perhaps forever, and the skipped speech would never reach the notes) and the evidence must not
be backed off after failures.

### `recovery_notes_wait(episode: Optional[Mapping[str, Any]], updated_at: Optional[datetime], now: datetime) -> bool`

Recovered audio arrives batch by batch and the composer rewrites these notes at close, so draft
notes refresh at most once per interval. Unconsumed speech stays in the conversation for the composer.
Without a working composer these notes are the final ones and nothing waits.

### `notes_free(*_args: Any, **_kwargs: Any) -> Any`

Stands in for the per-moment model call on a closed episode the composer owns: no call,
no notes change; membership, cursors, receipts and member activity are still recorded.

### `no_changes(*_args: Any, **_kwargs: Any) -> dict[str, Any]`

## Internal functions

### `_utc(value: Any) -> Optional[datetime]`

### `_retained_ids(episode: Mapping[str, Any]) -> list[str]`

### `_segments(row: Mapping[str, Any]) -> list[Mapping[str, Any]]`

### `_span(row: Mapping[str, Any]) -> tuple[Optional[datetime], Optional[datetime]]`

### `_member_note_revision(row: Mapping[str, Any]) -> str`

Finalized note content; title/emoji/category and transcript bookkeeping are labels.

### `_evidence(members: Sequence[Mapping[str, Any]]) -> dict[str, str]`

### `_trigger_unchanged(episode: Mapping[str, Any], evidence: Mapping[str, str]) -> bool`

### `_speaker(segment: Mapping[str, Any], owner: str) -> str`

### `_origin(row: Mapping[str, Any]) -> Optional[datetime]`

The instant a member's segment offsets count from.

### `_fit(lines: list[tuple[datetime, str]], budget: int) -> list[str]`

Keep the densest 10-minute windows that fit, in time order, marking what was left out.

### `_content(reply: Any) -> str`

### `_recorded_seconds(members: Sequence[Mapping[str, Any]]) -> float`

Total recorded member time; a short episode may ship a lede with no chapters.

### `_short_episode(members: Sequence[Mapping[str, Any]]) -> bool`

### `_clock(value: Any, lo: datetime, hi: datetime, tz: ZoneInfo) -> Optional[datetime]`

Resolve a local HH:MM[:SS] to an instant inside the episode's transcript span (two-minute slack).

### `_speech_end(row: Mapping[str, Any]) -> Optional[datetime]`

When a member's last transcript segment ends, on the same clock as its lines.

### `_line(value: Any, limit: int) -> str`

### `_points(chapter: Mapping[str, Any]) -> list[dict[str, Any]]`

### `_markdown_points(body: Any) -> list[dict[str, Any]]`

A section body as the episode page's points: top-level bullets, nested details, prose paragraphs.

### `_section_offsets(member: Mapping[str, Any], sections: Sequence[Mapping[str, Any]]) -> list[tuple[float, float]]`

Each section's (start, end) seconds into its conversation, from its cited segments.

A section with no usable citation inherits the gap between its neighbours, so the
sections partition the conversation once instead of overlapping or inventing time.

### `_readable_body(state: Mapping[str, Any]) -> bool`

### `_usage(reply: Any) -> tuple[int, int]`

### `_named(uid: str, row: Mapping[str, Any], c: Any) -> list[dict[str, Any]]`

Segments with stored person names, so a rename changes the evidence fingerprint too.

### `_stored_wait_until(episode: Mapping[str, Any]) -> Optional[datetime]`

A wait persisted under a longer limit never outlives the current limit.

### `_transcript_wait_until(row: Mapping[str, Any]) -> Optional[datetime]`

### `_members(uid: str, episode: Mapping[str, Any], c: Any, *, revisions: Optional[dict[str, live_members.MemberRevision]] = None, waiting_until: Optional[list[datetime]] = None, waiting_members: Optional[list[str]] = None, wait_observations: Optional[dict[str, Any]] = None) -> tuple[str, list[dict[str, Any]]]`

('ok' | 'waiting', retained visible members sorted by start).

### `_write(uid: str, episode_id: str, c: Any, updates: _Updates, *, guard: Optional[Callable[[Mapping[str, Any]], Optional[str]]] = None, expected_member_revisions: Optional[Mapping[str, live_members.MemberRevision]] = None) -> str`

CAS write with bounded retries. ``guard(current)`` returns an outcome to stop, or None.

### `_record_failure(uid: str, episode_id: str, c: Any, print_: str, *, count: int = 1, lease_token: str | None = None) -> None`

Back off after failed paid attempts. The count is per evidence: new evidence starts at one.

``count`` is the number of paid calls this attempt burned (a parse failure plus its
repair retry is two), so the cap counts money, not compose runs.

### `_release(current: Mapping[str, Any], print_: str, lease_token: str | None = None) -> dict[str, Any]`

Clear the lease only if it is still ours; a newer compose's lease stays.

### `_max_failures() -> int`

Paid failures allowed on one evidence: two with keep-paid on, the legacy four off.

### `_backed_off(episode: Mapping[str, Any], print_: Optional[str] = None) -> bool`

Failed paid attempts on the same evidence back off 10/20/40 min, then stop until it changes.

### `_opened_deferral(episode: Mapping[str, Any]) -> bool`

### `_deferred_within_grace(episode: Mapping[str, Any], *, now: Optional[datetime] = None) -> bool`

A deferred episode the read-side safety net must leave alone until the grace window ends.

### `_first_member_title(uid: str, episode: Mapping[str, Any], c: Any) -> str`

The first retained, visible member's own summary title: the row's title until composed.

### `_write_single_member(uid: str, episode_id: str, c: Any, episode: Mapping[str, Any], members: Sequence[Mapping[str, Any]], print_: str, member_ids: list[str], member_revisions: Mapping[str, live_members.MemberRevision]) -> str`

Persist the code-built notes for a one-conversation episode. Never raises to callers.

### `_compose(uid: str, episode_id: str, c: Any, *, force: bool, background: bool, service: Any, trigger: str = 'close') -> str`

### `_latest_transcript(members: Sequence[Mapping[str, Any]]) -> Optional[datetime]`

### `_unacknowledged_transcript(episode: Mapping[str, Any], members: Sequence[Mapping[str, Any]]) -> bool`

### `_trigger_stamp(episode: Mapping[str, Any], members: Sequence[Mapping[str, Any]]) -> dict[str, Any]`

### `_observe_evidence(uid: str, episode: Mapping[str, Any], c: Any, evidence: Mapping[str, str]) -> Optional[dict[str, Any]]`

Persist arrival activity; failure bypasses settling, never the compose or its lease.

### `_defer(uid: str, episode_id: str, c: Any, delay: float) -> bool`

Return whether work was retained; a full queue must leave the caller free to compose now.

### `_schedule_due() -> None`

### `_receive_transcript_receipts(receipts: Sequence[tuple[str, str, Any]]) -> None`

Composer-worker I/O; re-read committed evidence rather than retaining transcript payloads.
