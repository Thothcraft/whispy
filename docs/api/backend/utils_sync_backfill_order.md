# `utils.sync.backfill_order`

<small>`utils/sync/backfill_order.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/backfill_order.py)</small>

Read-only rollout policy shared by durable and direct backfill dispatch.

## Functions

### `newest_first(uid: str) -> bool`

### `direct_schedule_at(payload: dict) -> int | None`

Prefer recent direct uploads with at most five minutes of eligibility delay.

Capture age already exists on the durable payload. Anchor to admission so
uncertain enqueue retries never push the deadline out. Sequenced tasks have
already been selected and must run immediately. Cloud Tasks is unordered
among eligible tasks: this is a bounded preference, not strict priority.
