# `server.services`

<small>`server/services.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/services.py)</small>

Service layer for handling business logic and utility functions.

This module contains non-endpoint functions that handle core business logic,
background tasks, and utility functions used across the application.

## Functions

### `get_status_message() -> str`

Generate a status message with current time and user count.

Returns:
    str: Status message

### `send_status(message: str = '', to_phone_number: str = '')`

Send status update to all connected devices.

### `auto_disconnect_stale_devices()`

Mark devices as offline if they haven't sent a heartbeat recently.

### `enforce_free_minute_retention()`

Enforce the Free plan's rolling minute quota.

Free accounts keep only the most recent ``minute_retention`` minutes
of capture chunks server-side. Paid plans are bounded by storage
bytes instead and are skipped.

### `enforce_time_series_retention()`

Bound the append-only telemetry tables to the Supabase DB budget.

``context_evidence``/``node_event``/``context_event`` grow without
limit today — on a free Supabase project (500 MB database quota) they
push the deployment over quota and Supabase flips the database
read-only, which would break *everything* including heartbeats.

Rows older than the configured window are deleted in small batches so
the job never holds a long transaction against live writers. Windows
are env-tunable (days); ``0`` disables a table's cleanup:

* ``TS_RETENTION_CONTEXT_EVIDENCE_DAYS`` (default 30)
* ``TS_RETENTION_CONTEXT_EVENT_DAYS``   (default 30)
* ``TS_RETENTION_NODE_EVENT_DAYS``      (default 14)
* ``TS_RETENTION_BATCH_ROWS``           (default 20000)

### `stop_scheduler()`

Stop the background scheduler gracefully.

### `start_scheduler()`

Start the background scheduler for periodic tasks.

### `send_twilio_message(to_phone_number: str, message: str) -> Dict[str, Any]`

Send an SMS message using Twilio.

Args:
    to_phone_number: Recipient's phone number in E.164 format
    message: The message content to send
    
Returns:
    Dict containing the message SID and status if successful
    
Raises:
    HTTPException: If there's an error sending the message
