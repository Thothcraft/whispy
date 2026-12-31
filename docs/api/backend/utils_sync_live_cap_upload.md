# `utils.sync.live_cap_upload`

<small>`utils/sync/live_cap_upload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_upload.py)</small>

The live upload wait has a deadline; its workers can never commit receipts.

**`UPLOAD_ATTEMPT_SECONDS`** = `4.0`

**`UPLOAD_SOCKET_SECONDS`** = `1.5`

**`UPLOAD_ATTEMPTS`** = `2`

**`UPLOAD_TOTAL_SECONDS`** = `8.0`


## Functions

### `transient(error: BaseException) -> bool`

GCS transport and HTTP retry policy; permanent 4xx never retry.

### `async prepare(source: Publication, upload: Callable[[], dict]) -> None`

Exactly two upload-only attempts for this identity, including later flushes.

A Requests timeout bounds socket inactivity, not wall time. Bound each wait
too, including executor queueing, encoding, fences, upload and 412 reload.
Shield the future: a late put may land, and must keep its scratch and result.
Workers own neither Publication state nor any Firestore commit. Both puts
use generation zero, so overlap can only create one immutable object.
