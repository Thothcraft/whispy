# `utils.live_owner_continuity`

<small>`utils/live_owner_continuity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/live_owner_continuity.py)</small>

Additional acoustic verification for a recent same-account/install owner.

Never blend donor evidence into a query, reuse diarizer ids, or replenish a
handoff from a shortened accept. Enrollment and joint arbitration remain the
identity authority. All persisted vectors are encrypted by the cache adapter.

**`FRESH_SECONDS`** = `2.0`

**`SESSION_DISTANCE`** = `CONTINUITY.distance`


## class `OwnerContinuity`

### `__init__(self, matcher: Any)`

### `async start(self) -> None`

### `available(self) -> bool`

### `matches(self, centroid: Any, decision: Any) -> bool`

### `remember_accept(self, voice: int) -> None`

### `async authorize(self, *, voice: Optional[int] = None) -> bool`

A consumed capsule never supersedes the donor's durable manual revision.

Assignment/rejection transactions increment this generation, including
when the original socket is gone. Read it for each shortened acquisition;
do not cache authorization across sockets or attempts.

### `async authorize_roster(self, receiving: str, *, rollover_donor: Optional[str] = None) -> tuple[tuple[bool, set[tuple[str, int]]], Optional[dict[str, Optional[dict]]]]`

One final authority snapshot for the hint, proofs and receiving receipt.

A socket consumes only one capsule; its proofs share that provenance.
Fail closed for any mismatched proof instead of sequential reads whose
earlier authorization could become stale during a later await. Callers
must recheck generation and rebuild/arbitrate/publish without more awaits.

### `observe(self, voice: int) -> None`

### `refresh_due(self) -> bool`

### `async refresh(self) -> None`

The matcher queue deliberately skips mapped voices; refresh on its idle tick.

### `async update(self, receipt: Any, *, force: bool = False, generation: Optional[int] = None) -> None`

Refresh recent speech only from an independently accepted >=5s owner.

The receipt is from the current match/read, never a persisted prediction.
Serialize this socket's publications as well as fencing other sockets.

**Internal methods**

### `_authorized(self, donor: Any, receipt: Any) -> bool`

## Functions

### `profile_digest(vector: Any) -> str`
