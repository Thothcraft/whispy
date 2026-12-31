# `utils.conversations.relevance_circuit`

<small>`utils/conversations/relevance_circuit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_circuit.py)</small>

Process-local cost fence for relevance's attempted paid decision arms.

Match the gateway's two-failure / 30-second defaults without a new config
surface. An open primary skips *all* paid arms; only one half-open probe runs
per cooldown, preventing a fleet outage from becoming sustained nano fan-out.
State is per primary arm, never per user. Generation tickets fence completions
from calls already in flight when another request opened the circuit.

**`FAILURE_THRESHOLD`** = `2`

**`COOLDOWN_SECONDS`** = `30.0`


## class `RelevanceCircuit`

### `__init__(self, arm: str, *, monotonic: Callable[[], float] = time.monotonic) -> None`

### `acquire(self) -> Optional[int]`

Admit closed requests or exactly one probe after an open cooldown.

### `record(self, ticket: int, *, success: bool) -> bool`

Return whether the latch is open after this attempted primary result.

## Functions

### `observe_scorer_outcomes(observer: Callable[[str], None]) -> Iterator[None]`

`@contextmanager`

### `report_scorer_outcome(outcome: str) -> None`

Request-local failure category; outside a decision chain this is inert.

### `scorer_error_outcome(error: Exception) -> str`

### `get_relevance_circuit(arm: str) -> RelevanceCircuit`

`@lru_cache(maxsize=8)`
