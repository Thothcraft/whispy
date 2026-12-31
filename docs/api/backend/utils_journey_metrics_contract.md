# `utils.journey_metrics_contract`

<small>`utils/journey_metrics_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/journey_metrics_contract.py)</small>

Bounded label contract for client-segmented product journey metrics.

``X-App-Platform`` is authoritative when present. User-Agent matching is only
a compatibility fallback for clients that have not adopted that header.

The macOS and Windows pi-mono extensions currently send the identical
``OpenAI/JS 6.26.0`` User-Agent without a platform header. They are deliberately
reported as ``pi_mono_unknown_os``; inferring an operating system would turn an
unattributable population into misleading telemetry. Once those clients send
``X-App-Platform``, the header resolves them to the corresponding desktop kind.

**`_APP_BUILD`** = `re.compile('[0-9]{1,10}(?:\\.[0-9]{1,3}\\.[0-9]{1,5})?', re.ASCII)`

**`_CLIENT_JOURNEY_SET`** = `frozenset(CLIENT_JOURNEYS)`

**`_CLIENT_JOURNEY_OUTCOME_SET`** = `frozenset(CLIENT_JOURNEY_OUTCOMES)`

**`_CLIENT_JOURNEY_ISSUE_CLASS_SET`** = `frozenset(CLIENT_JOURNEY_ISSUE_CLASSES)`

**`_CLIENT_KIND_SET`** = `frozenset(CLIENT_KINDS)`


## Functions

### `bounded_client_journey(value: object | None) -> ClientJourneyName`

### `bounded_client_journey_outcome(value: object | None) -> ClientJourneyOutcome`

### `bounded_client_journey_issue_class(value: object | None) -> ClientJourneyIssueClass`

### `bounded_client_kind(value: object | None) -> ClientKind`

### `bounded_app_build(value: object | None) -> str`

Collapse anything that is not a sanitized numeric/dotted build to unknown.

### `resolve_client_kind(*, x_app_platform: object | None, user_agent: object | None) -> ClientKind`

Resolve a closed client population, preferring the explicit platform.

An unrecognized non-empty platform remains ``unknown`` instead of falling
through to a potentially contradictory User-Agent. Header values of the
wrong type also collapse to ``unknown`` instead of raising or falling back.

### `resolve_client_kind_from_headers(headers: Mapping[str, str]) -> ClientKind`

Resolve client kind from a case-insensitive HTTP header mapping.

## Internal functions

### `_bounded(value: object | None, *, max_length: int = 128) -> str`

Normalize and truncate a possible label value before allowlist lookup.
