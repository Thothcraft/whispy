# `utils.conversations.action_item_identity`

<small>`utils/conversations/action_item_identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/action_item_identity.py)</small>

Keep a conversation's task identity across the reprocess replace.

``process_conversation._write_action_items`` replaces every task a conversation wrote
before with the new extraction. It used to recreate all of them under fresh ids, which
dropped the ``exported`` marker that task-app delivery keys on, so every reprocess
(smart-merge survivor refresh, user reprocess, sync update, server recovery) offered
unchanged tasks to the user's Todoist/Asana/ClickUp/Google Tasks again.

Apple Reminders is deliberately NOT covered: a reprocess still gives an Apple-linked or pending
task a fresh id and pushes a second reminder, as before. Its client sync is
last-writer-wins on Omi ``updated_at`` vs the reminder's ``lastModifiedDate``
(``app/lib/services/integrations/apple_reminders_sync_service.dart:163-191``); the
replaced row has no ``updated_at`` edit history, so keeping the link would let the
extraction overwrite a title/due edit the user made in Reminders. A duplicate keeps
that edited copy; a kept link could silently lose it.

Identity rule. A new item is the same task as a prior row only when both belong to the
same conversation, the prior row is not Apple-linked, and their ``identity_key`` values
are equal and non-empty. The key is
an exact canonical form of the description: Unicode width/typography normalized,
ordinary text case-folded, zero-width space/BOM removed, sentence punctuation and
whitespace collapsed. Internal punctuation,
numeric signs and Unicode joiners are retained because they can change meaning. Numeric
compatibility symbols (e.g. exponents) and case in code-bearing descriptions are retained.
Nothing fuzzy: no embeddings, no similarity threshold, no cross-conversation lookup. Equal keys
pair one-to-one, so two identical tasks in one conversation keep two ids; a prior row
with the same due instant is preferred, then an exported row, then the oldest. A kept
row lends the new row its document id and its export marker (``CARRIED_FIELDS``);
every other field is the new extraction, exactly as before. A reworded task does not
match and is delivered as new. A prior row nothing matches is deleted, as before, and
its copy in the task app is left alone, as before.

Ordering. When prior rows exist, delivery is queued only after the task vectors are
written, so an attempt that fails there queues nothing for its retry to repeat.
This is best-effort export: overlapping deliveries and an unconfirmed provider create
still need provider-side idempotency. First processing keeps today's order and arguments.

An unexpected planner exception falls back to the kill-switch plan (fresh ids, every
row delivered, today's order), so the planner can never cost a conversation its tasks.

**`CARRIED_FIELDS`** = `('exported', 'export_platform', 'export_date')`

**`REUSED`** = `'reused_identity'`

**`NEW`** = `'new'`

**`SKIPPED_EXPORTED`** = `'skipped_already_exported'`

**`DISABLED`** = `'disabled'`

**`OUTCOMES`** = `(REUSED, NEW, SKIPPED_EXPORTED, DISABLED)`


## class `ReplacementPlan`

What the replace writes, under which ids, and which rows it delivers.

Decorators: `dataclass(frozen=True)`

- **`items`** = `List[Dict[str, Any]]`
- **`document_ids`** = `Optional[List[Optional[str]]]`
- **`outcomes`** = `List[str]`
- **`kept_reminders`** = `Dict[str, bool]`
- **`deliver_after_persist`** = `bool`

### `reused_ids(self) -> frozenset[str]`

`@property`

### `create_kwargs(self) -> Dict[str, Any]`

### `deliverable(self, created_items: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]`

Created rows minus those the user's task app already holds.

### `reconcile_kept_reminder(self, uid: str, task_id: str, action_item: Mapping[str, Any], reconcile: Callable[..., Any]) -> bool`

Reschedule a kept id's reminder with one update message; True when ``task_id`` was kept.

A kept id must not get the replaced-row cancel followed by a fresh schedule: FCM
does not order the two, and a late cancel would silence the kept reminder. The
update message cancels and reschedules on the client, in order.

## Functions

### `plan_replacement(conversation_id: str, items: Sequence[Dict[str, Any]], prior_rows: Sequence[Mapping[str, Any]], trigger: object = None) -> ReplacementPlan`

Pair the new extraction with this conversation's prior rows (see module docstring).

Runs on every task write, first processing included, so it never raises: an
unexpected error falls back to the kill-switch plan. ``trigger`` is only logged.

## Internal functions

### `_instant(value: object) -> Optional[int]`

UTC microseconds for a datetime or ISO string; naive values are UTC, as on write.

### `_preference(row: Mapping[str, Any]) -> tuple[bool, bool, int, str]`

### `_eligible(row: Mapping[str, Any], conversation_id: str) -> bool`

A prior row the identity rule may ever lend its id: this conversation's, id-bearing, not Apple-linked.

### `_apple_linked(row: Mapping[str, Any]) -> bool`

An Apple link or pending push whose delayed callback must not link a replacement row.

### `_unchanged(items: Sequence[Dict[str, Any]]) -> ReplacementPlan`

The kill-switch plan: today's replace, fresh ids, every row delivered before the vectors.

### `_plan(conversation_id: str, items: Sequence[Dict[str, Any]], prior_rows: Sequence[Mapping[str, Any]], trigger: object = None) -> ReplacementPlan`

### `_emit(plan: ReplacementPlan, prior_rows: int, trigger: object) -> ReplacementPlan`

One bounded metric per outcome and one log line per replace; never ids or task text.
