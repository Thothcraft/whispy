# `utils.email.day3_reengagement`

<small>`utils/email/day3_reengagement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/email/day3_reengagement.py)</small>

EXP-001: the day-3 re-engagement email, and the experiment around it.

Contract: ``backend/docs/experiments/EXP-001-day3-reengagement.md``. That file
is pre-registered and this module must not drift from it — in particular the
eligibility predicate and the 50/50 standing split.

The shape here is deliberately boring: pure decision functions that take plain
data, and one orchestration function that does the I/O. The reason is that the
interesting failures of a batch mailer are all decision failures — mailing
somebody twice, mailing somebody who opted out, mailing the wrong cohort — and
those are only cheap to test when the decision does not need Firestore.

## The ordering that matters

Enroll **before** sending, and treat a failed enrollment as a hard stop.

An unsent treatment email is one lost data point. A sent-but-unenrolled email
is a user who got the treatment while counting as control for the life of the
experiment, which biases the result in the direction that makes the email look
worse and cannot be detected afterwards. The asymmetry is total, so the order
is not negotiable.

**`EXPERIMENT_ID`** = `'EXP-001-day3-reengagement'`

**`CAMPAIGN`** = `'day3_reengagement'`

**`PRE_REGISTRATION`** = `'backend/docs/experiments/EXP-001-day3-reengagement.md'`

**`ENABLED_ENV`** = `'DAY3_REENGAGEMENT_EMAIL_ENABLED'`

**`KILL_SWITCH_ENV`** = `'DAY3_REENGAGEMENT_EMAIL_KILL_SWITCH'`

**`DAY_ZERO_HOURS`** = `24`

**`SEND_WINDOW_START_HOURS`** = `72`

**`SEND_WINDOW_END_HOURS`** = `96`

**`MAX_USERS_PER_RUN`** = `500`

**`MACOS_SIGNUP_OS_VALUES`** = `frozenset({'macos', 'mac', 'mac os x'})`

**`ENDED_CONVERSATION_STATUSES`** = `tuple((status.value for status in ConversationStatus if status is not ConversationStatus.in_progress))`

**`_LIFECYCLE_SEND_LEDGER_COLLECTION`** = `'lifecycle_email_sends'`


## class `Day3Authority`

Both switches default closed: a deployed job is dark until opened.

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`kill_switch_active`** = `bool`

### `may_send(self) -> bool`

`@property`

## class `CandidateFacts`

Everything the eligibility decision needs, as plain data.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`signup_at`** = `Optional[datetime]`
- **`signup_os`** = `Optional[str]`
- **`email`** = `Optional[str]`
- **`day_zero_conversation_count`** = `int`
- **`conversations_after_day_zero`** = `int`
- **`opted_out`** = `bool`
- **`already_sent`** = `bool`

## class `EligibilityDecision`

Decorators: `dataclass(frozen=True)`

- **`eligible`** = `bool`
- **`reason`** = `str`
- **`has_day_zero_output`** = `bool`

## class `RunSummary`

Content-free receipt. Counts only — never uids, never email addresses.

Decorators: `dataclass`

- **`considered`** = `int`
- **`enrolled_treatment`** = `int`
- **`enrolled_control`** = `int`
- **`sent`** = `int`
- **`failed`** = `int`
- **`ineligible`** = `dict[str, int]`

### `note_ineligible(self, reason: str) -> None`

## Functions

### `authority_from_environment() -> Day3Authority`

### `evaluate_candidate(facts: CandidateFacts, *, now: datetime) -> EligibilityDecision`

Apply the pre-registered predicate. Pure; order matters for the funnel.

Reasons are returned in a fixed precedence so the funnel counts are a
partition rather than an overlapping tally — each candidate is attributed
to exactly the first rule it fails.

### `build_reengagement_email(*, display_name: Optional[str], has_day_zero_output: bool, day_zero_conversation_count: int, unsubscribe: str) -> dict[str, str]`

Two branches, one arm. See the pre-registration for why they are pooled.

Copy is intentionally plain and short. Everything user-supplied is escaped;
no conversation content is interpolated — a count is a count, and putting a
transcript-derived title into an email is a privacy decision nobody has
made.

### `collect_day3_candidates(*, now: datetime, firestore_client: Any | None = None, limit: int = MAX_USERS_PER_RUN) -> list[CandidateFacts]`

The Firestore I/O ``run_day3_reengagement`` needs: one day's signup cohort,
resolved into plain ``CandidateFacts``.

## Two fields, and why the obvious query matches nothing

``record_user_platform`` (``database/users.py``) writes **two** platform
fields with different granularity: ``signup_platform`` gets the *coarse*
bucket — ``'desktop'`` for both macOS and Windows — and ``signup_os`` keeps
the granular OS string. So the obvious query, ``signup_platform ==
'macos'``, matches zero documents forever and silently: the experiment
would enroll nobody and nothing would say why.

## Why the narrowing has to happen in the query

Matching a single literal against ``signup_os`` would drop real macOS
users, because only the coarse bucket goes through the alias table. But the
set of values that can produce the ``'desktop'`` bucket *for a Mac* is
closed and known — ``MACOS_SIGNUP_OS_VALUES`` — and ``_normalize_platform``
lowercases the header before writing, so an indexed ``in`` over that set
matches exactly the same rows ``evaluate_candidate`` would keep.

Leaving the narrowing to ``evaluate_candidate`` instead is not merely
wasteful: ``limit`` is applied to the raw stream, so Windows rows consume
page slots and then get thrown away as ``'not_macos'``. Once a 24h cohort
holds more than ``MAX_USERS_PER_RUN`` desktop signups, every eligible macOS
user past that slot is never evaluated — and because the job runs once a
day (``0 15 * * *``) against a window exactly one day wide, the next run
has already aged them out as ``'too_late'``. They are skipped permanently,
and the funnel counts cannot show it because the rows never arrived.

``evaluate_candidate`` still re-checks ``signup_os``; the predicate stays
the source of truth for eligibility, and the query is now an indexed
prefilter that cannot starve it.

### `run_day3_reengagement(*, candidates: Iterable[CandidateFacts], now: datetime, authority: Day3Authority, display_name_for: Callable[[str], Optional[str]], firestore_client: Any | None = None, treatment_share: float = 0.5) -> RunSummary`

Enroll every eligible candidate and send to the treatment arm.

## Internal functions

### `_escape(value: Optional[str]) -> str`

### `_has_existing_send(uid: str, client: Any) -> bool`

Whether ``CAMPAIGN`` was already claimed/sent for ``uid``.

Reads the same ``users/{uid}/lifecycle_email_sends/{campaign}`` document
``claim_lifecycle_send``/``release_lifecycle_send`` (``utils.email.lifecycle``)
write, without claiming it. This is the pre-filter that keeps a user who
was already mailed out of a later day's candidate set; it is not the
double-send guard itself — that atomicity comes from ``claim_lifecycle_send``
at send time, unaffected by this read.

Fails closed: an unreadable ledger is treated as "already sent", because a
duplicate lifecycle send is worse than a skipped candidate.

### `_conversation_signals(uid: str, signup_at: Optional[datetime], *, client: Any) -> tuple[int, bool]`

Day-0 output count (capped) and whether the user returned after day 0.

## What counts as a conversation here

Both probes require ``discarded == False`` and a status in
``ENDED_CONVERSATION_STATUSES`` — that is, anything except ``in_progress``.
Both halves are load-bearing, and both directions of getting it wrong hurt.

**Too loose.** The desktop listen socket writes an ``in_progress``
conversation document on every session start and reconnect, so a Mac that
is merely *running* — launch-at-login, wake from sleep, socket reconnect —
mints documents with fresh ``created_at`` values and no content. Counting
those would make "has the user come back?" true for every install still
switched on, which is exactly the contamination that disqualified
``last_active_at`` as the eligibility signal.

**Too strict.** ``status == 'completed'`` looks like the obvious tightening
and silently deletes real output: ``_store_deferred_conversation`` persists
a desktop conversation for a freemium/Neo user with ``deferred = True`` and
``status = processing``, and it stays there until the user opens it. Those
are recorded conversations that are permanently not ``completed``, and they
belong to precisely the new-macOS-user cohort this experiment targets —
requiring ``completed`` would report those users as having produced nothing
and never returned.

Note this is deliberately *not* ``get_conversations``' default, which
filters ``discarded`` only and leaves ``in_progress`` stubs in.

The "after day 0" check uses ``limit(1)``: it is a boolean, so streaming
the whole set would be pure waste. The day-0 count is capped at 11 because
the copy only ever reports "N conversations" for small N.

Without a ``signup_at`` neither can be windowed; both come back
zero/False and ``evaluate_candidate`` rejects on ``no_signup_timestamp``
before either value is ever read.
