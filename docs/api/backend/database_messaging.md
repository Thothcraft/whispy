# `database.messaging`

<small>`database/messaging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/messaging.py)</small>

Durable messaging identities, single-use proofs, inbox and fenced surface leases.

New clients are lazy and injectable. Payloads are encrypted, never exported to
training or analytics. No raw webhook body is retained.

**`TURN_TIMEOUT_SECONDS`** = `180`

**`STALE_SECONDS`** = `300`

**`PENDING_MAX_SECONDS`** = `1800`

**`PROOF_LIFETIME`** = `timedelta(minutes=10)`

**`_QUEUE_EVENTS`** = `Counter('omi_messaging_queue_events_total', 'Messaging queue decisions', ['reason'])`

**`_LINE_ASSIGNMENTS`** = `Counter('omi_messaging_line_assignments_total', 'New-link line decisions', ['channel', 'result'])`

**`_LINK_SETTINGS`** = `('visible_in_app', 'voice_notes', 'keep_private_memories_in_app', 'insights')`

**`_SETTING_DEFAULTS`** = `{'visible_in_app': False, 'voice_notes': True, 'keep_private_memories_in_app': True, 'insights': False}`


## class `MessagingStore`

### `__init__(self, *, firestore_client = None)`

### `db(self)`

`@property`

### `user(self, uid)`

### `identity(self, channel, provider, external_id)`

### `mint(self, uid, channel, provider, kind, *, now = None)`

### `capacity(self, channel)`

### `waitlist(self, uid, channel, *, now = None)`

### `seat_state(self, uid, channel)`

Read-only seat answer for display: None (no cap or seat available), 'seat_cap', or 'unavailable'.

### `waitlisted(self, uid, channel)`

### `check_capacity(self, uid, channel, *, now = None)`

### `assert_link_capacity(self, message, link)`

### `consume(self, proof, message, *, now = None)`

### `lookup(self, message)`

### `links(self, uid)`

### `set_visibility(self, uid, link_id, visible)`

### `set_settings(self, uid, link_id, updates)`

### `unlink(self, uid, link_id)`

### `delete_account(self, uid)`

### `enqueue(self, message)`

### `reply_target(self, message)`

### `claim(self, path, *, now = None)`

### `claim_next(self, path, *, now = None)`

A wake identifies an inbox, not necessarily the row to run.

### `seal_album(self, path, attachment_count)`

### `assert_running(self, path)`

### `complete(self, path)`

### `settle(self, path)`

### `acquire(self, uid, surface, *, now = None)`

### `assert_lease(self, uid, surface, token)`

### `release(self, uid, surface, token)`

### `session(self, uid, message, link)`

### `events(self, uid, session_id, limit = 40)`

Bounded awareness tail; model chat context is owned by chat_db.

### `migrate_event_fences(self, uid, session_id)`

One-time legacy fence migration before pruning. No message history is rewritten.

### `has_event(self, uid, session_id, event_ids)`

### `append_event(self, uid, session_id, event)`

### `reset_session(self, uid, message, link)`

### `notice_allowed(self, message, reason, window = 3600)`

### `claim_expired(self, channel, provider, limit = 20)`

### `retry(self, path)`

### `superseding_pending(self, path)`

True when a newer user message is waiting behind the running row at ``path``.

Uses the same status/created_at query as :meth:`pending` (no new index) and
reads only content-free fields.

### `pending(self, message)`

Recovery seam: Stage B's dispatcher periodically scans its owned identities.

### `assert_notice_link(self, message, link)`

### `assert_session_link(self, tx, uid, session)`

### `persist_message(self, uid, document, session_id)`

### `proof_owner(self, proof)`

### `prepare_launch(self, *, now = None)`

One-time content-free metadata backfill; run only with admissions disabled.

### `cleanup(self, *, now = None, limit = 100, retention_days = 30)`

Bounded hourly maintenance. Never sends messages or touches linked identities.

### `pending_jobs(self, channel, provider, limit = 100)`

**Internal methods**

### `_assign_line(self, uid, channel, now)`

### `_claim(self, path, *, take_head, now = None)`

## Functions

### `can_supersede(message)`

A plain user message (text or media) may replace a reply still being written.

Commands, button callbacks, link proofs and album parts never interrupt a turn.

## Internal functions

### `_queue_event(reason, path, age)`

### `_age(row, now, field = 'created_at')`

### `_display_handle(value)`

### `_deletion_blocks(snapshot)`
