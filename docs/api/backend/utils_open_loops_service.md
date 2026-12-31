# `utils.open_loops.service`

<small>`utils/open_loops/service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/open_loops/service.py)</small>

Review-source service functions for open-loop cards.

The Review routes (PR 3) call these over the per-local-day cards document the
daily pass wrote (``users/{uid}/open_loop_cards/{date}``); each answer also
applies to the underlying loop:

- ``done``  → loop resolved. The linked task is completed **only** through a
  strong link — the model asserted the task as the loop's origin
  (``task_link == 'model'``) *and* the answered card's text names the task
  (strong links render the task's own description; see ``store.card_view``).
  Heuristic-only links stay ask-only: Done resolves the loop, never the task.
  Completion goes through the same path the app's toggle endpoint uses
  (``mark_action_item_completed`` + reminder reconciliation #5085), so
  ``completed_at`` and the client-scheduled reminder behave exactly as when
  the owner taps Done in the app.
- ``remind`` → loop snoozed two days (``snoozed_until``), status unchanged.
- ``drop``  → loop dropped, and the card is kept on the loop as a negative
  example future ranking can learn from.

**`CARD_ACTIONS`** = `('done', 'remind', 'drop')`

**`CARD_STATE_BY_ACTION`** = `{'done': 'done', 'remind': 'remind', 'drop': 'dropped'}`

**`PENDING_STATE`** = `open_loops_db.CARD_STATE_PENDING`

**`DEFAULT_DAY_NOON_SPLIT_HOUR`** = `12`

**`OWNER_FALLBACK_DAYS`** = `1`


## Functions

### `recap_completed_day(tz: Optional[str], now: Optional[datetime] = None) -> str`

The local day the legacy recap most recently completed — the noon-split
rule the recap job itself uses (``_display_date_for_now``): before noon local
time, yesterday is the last day whose recap and cards exist.

### `cards_display_day(uid: Optional[str], tz: Optional[str], now: Optional[datetime] = None) -> str`

The local day the daily pass most recently dated cards to — the producer's
rule, not the reader's: ``daily_recap.scheduled_date`` over the noon-split
legacy date. Uids serving ``CALLS_RECAP_MODE`` date every run to
``completed_day`` (always yesterday, no noon split — the pass runs ~01:00
local), everyone else to the noon-split day. The branch mirrors
``scheduled_date`` instead of calling it so a Review read never moves the
producer's recap-timing shadow counters.

### `list_pending_cards(uid: str, *, limit: int = 3, date_str: Optional[str] = None, tz: Optional[str] = None, now: Optional[datetime] = None, firestore_client: Any = None) -> List[Dict[str, Any]]`

One day's unanswered cards, in the order the pass ranked them.

Without ``date_str``, the day is the producer's most recent one (see
:func:`cards_display_day`); older pending cards age out with the day, and
their loops either re-surface after the cooldown or expire.

### `list_owner_pending_cards(uid: str, *, tz: Optional[str] = None, now: Optional[datetime] = None, limit: int = 3, firestore_client: Any = None) -> Tuple[str, List[Dict[str, Any]]]`

``(day, pending cards)`` for the owner's Review listing.

The day is resolved exactly as the pass dated it (``cards_display_day``);
when that day has no cards document yet (the pass has not run), the most
recent of the previous
``OWNER_FALLBACK_DAYS`` days that still has pending cards is listed
instead, so the answer endpoint's date path stays the day the cards
actually live in.

### `answer_card(uid: str, card_id: str, action: str, *, date_str: Optional[str] = None, tz: Optional[str] = None, now: Optional[datetime] = None, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Apply one owner answer (done|remind|drop) to a pending card.

The card's state change is one Firestore transaction
(``open_loops_db.transition_card_state``): two answers in flight — on two
cards, or a double tap on one — serialize, each preserving the other's
committed answer, and a card that is no longer pending answers as None
(the route's 409). The loop update runs only after this call's own
transition committed, which also makes it idempotent for a repeated
answer: a replay never re-resolves, re-snoozes or records a second
negative example. Task completion remains best-effort — a failing task
update never rolls back the loop transition, it logs; the next daily pass
re-raises the still-open task anyway.

### `local_today(tz: Optional[str], now: Optional[datetime] = None)`

The current local date in ``tz`` (UTC when absent/unusable).

## Internal functions

### `_zone(tz: Optional[str]) -> ZoneInfo`

### `_local_date_str(uid: str, tz: Optional[str], now: Optional[datetime], date_str: Optional[str]) -> str`

### `_record_answer_on_loop(uid: str, card: Dict[str, Any], action: str, moment: datetime, tz: Optional[str], firestore_client: Any) -> None`

### `_complete_linked_task(uid: str, task_id: str, loop_id: Any) -> None`

Complete a strongly linked task through the app's own path.

The same two steps as the app's ``PATCH /v1/action-items/{id}/completed``:
``mark_action_item_completed`` stamps ``completed_at``, then the reminder
reconciliation (#5085) cancels the client's scheduled reminder from the
task's final state. A raw ``update_action_item({'completed': True})``
would do neither.

### `_apply_answer_to_loop(uid: str, loop: Dict[str, Any], card: Dict[str, Any], action: str, moment: datetime, tz: Optional[str]) -> Dict[str, Any]`
