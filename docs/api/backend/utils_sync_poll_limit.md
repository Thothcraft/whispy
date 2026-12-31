# `utils.sync.poll_limit`

<small>`utils/sync/poll_limit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/poll_limit.py)</small>

Account-wide hot-loop ceiling, independent of generic rate-limit settings.

**`SYNC_POLL_WINDOW_SECONDS`** = `20`

**`SYNC_POLL_MAX_REQUESTS`** = `40`


## Functions

### `admit_sync_job_poll(uid: str) -> bool`

Reserve one poll across all jobs/replicas; Redis outages fail open.

### `with_poll_hint(status: dict, *, uid: str | None = None, surface_open: bool = False) -> dict`

Use already loaded state only; never query all of an owner's work.

Unknown/active jobs remain quick. A terminal job has no remaining work;
queued work may wait 60s. A new/active job immediately selects the short
interval, independent of previous hints. Surface-open callers can explicitly
request foreground cadence on this read-only endpoint.
