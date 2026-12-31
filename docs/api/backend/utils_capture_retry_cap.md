# `utils.capture.retry_cap`

<small>`utils/capture/retry_cap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/retry_cap.py)</small>

Capture-mode retry caps (dependency-free core).

Enforcement is OFF by default: the cap enforces for every uid only with
CAPTURE_RETRY_CAP_ENFORCED=true (see config/backlog_state_machine.py). With the
switch off (the default), the legacy CAPTURE_COVERAGE_MODE cohort decides, and
shadow decisions never consume or terminalize work. Kept free of Cloud Tasks and other sync-only
imports so the GPU batch worker image can use it (its dependency closure has no google-cloud-tasks).

**`MODE`** = `'CAPTURE_COVERAGE_MODE'`

**`DECISIONS`** = `Counter('omi_capture_retry_cap_total', 'Bounded retry decisions', ['check', 'outcome'])`


## class `RetryCap`

Decorators: `dataclass(frozen=True)`

- **`reached`** = `bool`
- **`serving`** = `bool`

## Functions

### `retry_cap(uid: str, attempts: int, maximum: int, *, enforce: bool = False) -> RetryCap | None`

``enforce=True`` (the batch lease-expiry cap) lets CAPTURE_RETRY_CAP_ENFORCED
serve it for every uid. Every other caller, including main's sync dispatch
cap, keeps the legacy CAPTURE_COVERAGE_MODE cohort decision unchanged.

### `observe(check: str, decision: RetryCap | None) -> None`
