# `utils.episodes.metrics`

<small>`utils/episodes/metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/metrics.py)</small>

Episode telemetry. Bounded label vocabularies, never labeled by uid; helpers never raise.

- per-moment calls, tokens and estimated cost (``omi_episode_moment_*``)
- close reasons (``omi_episode_closed_total``)
- provisional precision: kept vs dropped vs dismissed at reconciliation
  (``omi_episode_provisional_items_total``)
- wrap-up latency: end of the closing conversation's speech to its finished
  notes (``omi_episode_wrapup_latency_seconds``)
- boundary decisions, including Jev answers (``omi_episode_boundary_total``)
- Variant F candidate privacy refusals (``omi_episode_f_gate_total``) and fallback
  call sites (``omi_episode_f_fallback_total``)
- client gating: moments skipped because no capable client was seen
  (``omi_episode_moments_skipped_no_client_total``), and live conversations by
  whether the user's client was seen (``omi_episode_live_sessions_total``)
- episodes API calls by client channel and admission outcome
  (``omi_episode_client_requests_total``)
- closed-episode composer runs by outcome and trigger, their latency, and the
  paid model calls inside them (``omi_episode_compose_total``,
  ``omi_episode_compose_seconds``, ``omi_episode_compose_calls_total``)
- Home attach-gap read observations (``omi_episode_home_attach_gap_total``)
- Home list members shown and hidden as below the notes floor
  (``omi_episode_home_members_total``)
- closed-episode size by join-variant arm recorded when the episode opened, ``f`` or
  ``control`` (``omi_episode_closed_members``, ``omi_episode_closed_span_seconds``)

**`EPISODE_HOME_ATTACH_GAP_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_home_attach_gap_total', 'Home reads observing an unlinked recording wholly inside `

**`MOMENT_OUTCOMES`** = `frozenset({'applied', 'skipped_short', 'skipped_applied', 'skipped_closed', 'composer_owned', 'rate_limited', 'llm_error`

**`MOMENT_TRIGGERS`** = `frozenset({'pause', 'rollover', 'interval', 'finalize', 'sync_recovery', 'session_end'})`

**`SKIP_TRIGGERS`** = `MOMENT_TRIGGERS | {'attach'}`

**`CLOSE_REASON_LABELS`** = `frozenset({'user', 'gap', 'idle', 'hard_cap', 'source_change', 'calendar_boundary', 'moved_on', 'boundary'})`

**`PROVISIONAL_OUTCOMES`** = `frozenset({'kept', 'dropped', 'dismissed'})`

**`BOUNDARY_OUTCOMES`** = `frozenset({'new', 'continue', 'parallel', 'pending', 'close', 'jev_continue', 'jev_close', 'jev_no_answer', 'sync_rejoin`

**`F_GATE_REASONS`** = `frozenset({'held', 'client_processing', 'deferred', 'local_pending', 'local_only', 'row_consent', 'user_consent', 'locke`

**`F_FALLBACK_SITES`** = `frozenset({'pending_conflict', 'pending_error', 'synced_failed', 'recheck_failed', 'previous_failed', 'gate_failed', 'un`

**`EPISODE_MOMENT_UPDATES_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_moment_updates_total', 'Per-moment incremental episode updates by trigger and outc`

**`EPISODE_MOMENT_TOKENS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_moment_tokens_total', 'Tokens spent by the per-moment incremental update (kind=inp`

**`EPISODE_MOMENT_COST_USD_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_moment_cost_usd_total', 'Estimated USD for per-moment updates at the gpt-5-nano ra`

**`EPISODE_MOMENT_LATENCY_SECONDS`** = `reuse_or_create(Histogram, 'omi_episode_moment_update_latency_seconds', 'Model latency of the per-moment incremental upd`

**`EPISODE_CLOSED_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_closed_total', 'Episodes closed, by close reason.', ['reason'])`

**`CLOSE_CONFLICT_REASONS`** = `frozenset({'recorded_window_overlap', 'recorded_window_incomplete', 'state_version_changed'})`

**`F_JOIN_ARMS`** = `frozenset({'f', 'control'})`

**`EPISODE_CLOSED_MEMBERS`** = `reuse_or_create(Histogram, 'omi_episode_closed_members', 'Member conversations per closed episode, by episode-join varia`

**`EPISODE_CLOSED_SPAN_SECONDS`** = `reuse_or_create(Histogram, 'omi_episode_closed_span_seconds', 'Recorded span of a closed episode in seconds, by episode-`

**`EPISODE_CLOSE_CONFLICT_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_close_conflict_total', 'Lazy episode closes deferred by a storage conflict.', ['re`

**`EPISODE_PROVISIONAL_ITEMS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_provisional_items_total', 'Provisional items at reconciliation: kept (became a sav`

**`EPISODE_WRAPUP_LATENCY_SECONDS`** = `reuse_or_create(Histogram, 'omi_episode_wrapup_latency_seconds', 'Seconds from the end of an episode-closing conversatio`

**`EPISODE_BOUNDARY_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_boundary_total', 'Moment boundary decisions against the open episode.', ['outcome'`

**`EPISODE_F_GATE_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_f_gate_total', 'Variant F candidate privacy gate refusals by first failing conditi`

**`EPISODE_F_FALLBACK_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_f_fallback_total', 'Variant F fallbacks by bounded call site. Existing fallback re`

**`EPISODE_MOMENTS_SKIPPED_NO_CLIENT_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_moments_skipped_no_client_total', 'Admitted moments, finalization tails and conver`

**`EPISODE_LIVE_SESSIONS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_live_sessions_total', 'Admitted live conversations at their first speech, by wheth`

**`COMPOSE_OUTCOMES`** = `frozenset({'settling', 'composed', 'composed_single', 'unchanged', 'leased', 'waiting', 'live', 'empty', 'no_episode', '`

**`COMPOSE_TRIGGERS`** = `frozenset({'close', 'read', 'member_final', 'settle'})`

**`COMPOSE_CALL_TRIGGERS`** = `COMPOSE_TRIGGERS | {'repair'}`

**`COMPOSE_CALL_OUTCOMES`** = `frozenset({'ok', 'parse_error', 'no_sections', 'error'})`

**`EPISODE_COMPOSE_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_compose_total', 'Closed-episode composer runs by outcome and trigger. Never labele`

**`EPISODE_COMPOSE_SECONDS`** = `reuse_or_create(Histogram, 'omi_episode_compose_seconds', 'Wall time of a composer run, including its model call, by out`

**`EPISODE_COMPOSE_CALLS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_compose_calls_total', 'Paid composer model calls by trigger (close|read|member_fin`

**`COMPOSE_MODES`** = `frozenset({'full', 'notes_first'})`

**`EPISODE_COMPOSE_INPUT_TOKENS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_compose_input_tokens_total', 'Input tokens spent by closed-episode composes, by pr`

**`EPISODE_COMPOSE_OUTPUT_TOKENS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_compose_output_tokens_total', 'Reported billed output tokens on every composer rep`

**`EPISODE_COMPOSE_TOOL_CALLS`** = `reuse_or_create(Histogram, 'omi_episode_compose_tool_calls', 'Transcript-excerpt tool calls per closed-episode compose, `

**`COMPOSE_SKIP_REASONS`** = `frozenset({'evidence_unchanged', 'late_deferred'})`

**`EPISODE_COMPOSE_TRIGGER_SKIPPED_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_compose_trigger_skipped_total', 'Composer triggers skipped before scheduling or pa`

**`HOME_MEMBER_OUTCOMES`** = `frozenset({'shown', 'hidden_below_floor'})`

**`EPISODE_HOME_MEMBERS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_home_members_total', 'Conversations considered for Home list rows by outcome. Neve`

**`CLIENT_CHANNELS`** = `frozenset({'beta', 'store', 'unknown'})`

**`CLIENT_REQUEST_OUTCOMES`** = `frozenset({'admitted', 'channel_closed', 'not_admitted'})`

**`EPISODE_CLIENT_REQUESTS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_client_requests_total', 'Episodes API calls by X-Omi-App-Channel (beta|store|unkno`

**`EPISODE_BATCH_PENDING_OVERDUE_READS_TOTAL`** = `reuse_or_create(Counter, 'omi_episode_batch_pending_overdue_reads_total', 'Home member observations without a batch proj`

**`LIVE_MEMBER`** = `reuse_or_create(Counter, 'omi_episode_live_member_total', 'Live member repair commits or compose-readiness exclusions (o`

**`LIVE_MEMBER_CLOCK_REFUSAL`** = `reuse_or_create(Counter, 'omi_episode_live_member_clock_refusal_total', 'Live member ownership retained because capture `


## Functions

### `reuse_or_create(factory, name: str, documentation: str, labelnames: list[str], **kwargs)`

Module-reload-safe collector: reuse only an identical registration, else raise.

### `record_home_attach_gap() -> None`

### `estimated_cost_usd(input_tokens: int, output_tokens: int) -> float`

### `record_moment_update(*, trigger: str, outcome: str, input_tokens: int = 0, output_tokens: int = 0, latency_seconds: float | None = None) -> None`

### `record_episode_closed(reason: str) -> None`

### `record_closed_size(arm: str, members: int, span_seconds: float | None) -> None`

### `record_close_conflict(reason: str) -> str`

### `record_provisional_outcomes(counts: Mapping[str, int]) -> None`

### `record_wrapup_latency(reason: str, seconds: float) -> None`

### `record_boundary(outcome: str) -> None`

### `record_f_gate(reason: str) -> None`

### `record_f_fallback(site: str) -> None`

### `record_moment_skipped_no_client(trigger: str) -> None`

### `record_live_session(client_seen: bool) -> None`

### `record_client_request(channel: str, outcome: str) -> None`

### `record_compose_trigger_skipped(reason: str) -> None`

### `record_compose(outcome: str, seconds: float, trigger: str = 'close') -> None`

### `record_compose_call(trigger: str, outcome: str) -> None`

One paid composer model call, including the repair retry.

### `record_compose_reply(mode: str, input_tokens: int, output_tokens: int) -> None`

Reported billed usage on every reply, even if parse/repair later fails.

### `record_compose_tools(mode: str, tool_calls: int) -> None`

### `record_home_members(*, shown: int, hidden: int) -> None`

Aggregate only, so the fleet effect of the below-floor hide stays visible.

### `record_batch_pending_overdue() -> None`

### `record_live_member(outcome: str) -> None`

### `record_live_member_clock_refusal(reason: str) -> None`

## Internal functions

### `_label(value: str, allowed: frozenset[str]) -> str`

### `_prime() -> None`

Export every bounded series at zero from process start.

Cloud Run and pusher replicas come and go; a series born at its first increment
makes ``increase()`` miss that increment, and for a rare event (a few calls a day)
that was most of them: the cost counter read about zero.
