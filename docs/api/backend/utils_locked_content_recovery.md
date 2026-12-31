# `utils.locked_content_recovery`

<small>`utils/locked_content_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/locked_content_recovery.py)</small>

Bounded reset recovery on authenticated HTTP requests, without STT or AI work.

The current quota window is a UTC calendar month, not the Stripe billing period.
Remaining is_locked rows are the durable checkpoint after any partial failure.

**`PAGE_SIZE`** = `100`

**`LEASE_SECONDS`** = `300`

**`RETRY_SECONDS`** = `60`


## Functions

### `register_cap_audio_recovery(callback: Callable[[str], None]) -> None`

The API sync owner supplies STT recovery; lean auth consumers do not.

### `recover_locked_content(uid: str, *, now: datetime | None = None) -> None`

## Internal functions

### `_memory_page_drained(count: int, page_size: int) -> bool`

True when neither memory collection filled its page.

The unlock helper returns the summed row count. A 60 + 60 pair is fully
drained and still sums past ``page_size``. ``page_saturated`` records that
either collection returned a full page. A missing attribute keeps the
single-count comparison used by one-collection callers and older doubles.
