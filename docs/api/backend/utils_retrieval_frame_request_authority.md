# `utils.retrieval.frame_request_authority`

<small>`utils/retrieval/frame_request_authority.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/frame_request_authority.py)</small>

Account-generation authority for privacy-approved frame requests.

Frame delivery is bound to the authenticated account generation. Eligibility
comes from the locally admitted screen capture, storage/signer availability,
and the route's subscription checks; no rollout cohort or PostHog lookup is used.

## class `FrameRequestAuthorityDecision`

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`account_generation`** = `int | None`
- **`kill_switch`** = `bool`

## Functions

### `async resolve_frame_request_authority(uid: str) -> FrameRequestAuthorityDecision`

Resolve the current owner generation for an authenticated frame request.

### `async authorize_frame_request(uid: str, account_generation: int) -> FrameRequestAuthorityDecision`

## Internal functions

### `_account_generation(uid: str) -> int`
