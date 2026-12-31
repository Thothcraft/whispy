# `database.oversized_conversation_terminal`

<small>`database/oversized_conversation_terminal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/oversized_conversation_terminal.py)</small>

Terminal for a live-capture conversation stuck at Firestore's 1 MiB document ceiling.

Finalization starts by binding a durable job onto the conversation, which grows
the document; at the ceiling Firestore rejects that write on every attempt, so
the row stays ``in_progress`` (invisible to the user) and every later listen
session retries it. ``in_progress`` -> ``completed`` is two bytes shorter, so it
is the one lifecycle write such a document still accepts. This is the
``in_progress`` sibling of ``complete_unstampable_orphan_conversation``
(FC-permanent-write-rejection-retried-forever). Only the lifecycle owner
(``utils.conversations.lifecycle``) calls it.

## Functions

### `complete_oversized_in_progress_conversation(uid: str, conversation_id: str, *, quiet_for: timedelta | None = None, firestore_client: Any = None, recovery_fences: bool = False, recovery_cutoff: datetime | None = None) -> OversizedInProgressOutcome`

`@refresh_terminal_visibility_after_commit`

Terminalize an in_progress conversation too large to accept its finalization binding.

``recovery_fences`` re-asserts the SERVER_RECOVERY admission fences (expired
recording lease, no blocking account-deletion marker) inside the close
transaction; the live-listen sweep keeps relying on its quiet window alone.
``recovery_cutoff`` pins that quiet window to the check's own absolute
cutoff rather than reconstructing it from ``quiet_for`` at a later ``now``:
admission latency must not shift the fence forward. Exactly one of
``quiet_for`` / ``recovery_cutoff`` is required.

## Internal functions

### `_complete_oversized_in_progress_conversation_txn(transaction: Any, conversation_ref: Any, quiet_before: datetime, uid: str, time_zone_for_uid: Callable[[str], str | None] | None = None, *, conversation_id: str | None = None, recording_sessions_collection: Any | None = None, account_deletion_ref: Any | None = None, now: datetime | None = None) -> OversizedInProgressOutcome`

Close an ``in_progress`` row whose document is at the ceiling, keeping its content.

Fences, all read inside this transaction: the row is still ``in_progress``,
not discarded, deleted or deferred, has no durable finalization owner, no
writer has touched it since ``quiet_before`` (the server-owned
``update_time``, the stand-in for an ownership fence the processing sweep
also uses), and its estimated size is genuinely within the terminal
headroom of the ceiling, so a row that has since shrunk keeps normal
finalization instead. The transcript and every other field stay as stored;
only optional growth (the deterministic title) is added, and only if it fits.

The recovery variants of this terminal (quiet finalization) additionally
re-assert the admission fences that guarded the failed finalization: a
recording session whose lease is still live, or an account-deletion marker
that blocks access, refuses the close, because a reconnect that renews only
its lease document or a deletion started after that admission read must not
have its row terminalized underneath it. An absent session document is not
evidence of an active recorder — it can never become known again — so only
a live lease refuses; both refusals resolve without operator action (the
lease expires or the deletion finishes), leaving the row exactly as it was.
