# `database.batch_pipeline_delivered_share`

<small>`database/batch_pipeline_delivered_share.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_delivered_share.py)</small>

Bounded metadata walk for the per-route, per-language delivered share.

The signal is "of recordings admitted, what share reached the user within the
target". It is read from job metadata only: admission clock, route, declared
language and the delivery stamp the projection acknowledge writes. The page
projects exactly those fields, so no owner id, content id, conversation id,
audio reference, transcript or email is read, and no document is streamed past
the page cap.

A ``record_pending`` row is a reservation, not an admitted unit: it has no
projection binding yet and its ``enqueued_at`` is the reservation clock. The
walk therefore selects the census job vocabulary minus that state, so a new
state registered in ``config.batch_census`` is covered without editing this
module.

**`TARGET_SECONDS`** = `300`

**`COHORT_SECONDS`** = `900`

**`PAGE_LIMIT`** = `5000`

**`ADMITTED_STATES`** = `tuple((state for state in JOB_STATES if state != 'record_pending'))`

**`FIELDS`** = `('segment_id', 'enqueued_at', 'state', 'stt_route', 'policy.stt_route', 'projection_binding.language', 'delivered_in_tar`


## Functions

### `delivered_share_page(client, namespace: str, now: float, limit: int = PAGE_LIMIT)`

Jobs admitted in the cohort window, oldest first, plus a truncation flag.

The cohort ends one target before ``now``, so every row has had the full
target to be delivered. Ordering by admission makes a saturated page the
oldest rows of the window, a lower bound on coverage rather than a biased
sample.

### `delivery_stamp(job: dict, now: float) -> tuple[float, bool]`

The first acknowledge time and whether it fell inside the target.

Sticky on replay: a retried acknowledge never moves an earlier delivery
time later, and a unit already stamped in-target stays in-target. The job
row is the stamp's home, so a replay reads the value it wrote.
