# `utils.llm.jev_client`

<small>`utils/llm/jev_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/jev_client.py)</small>

Backend client for the Jev decision model, through the LLM gateway (#14835).

Jev takes one shared ``state`` string and a set of typed ``questions`` and
returns a probability per yes/no ("noul") question and a distribution per
choice question. It generates no text, so there is no prompt output to parse.

The call goes to the gateway's ``/v1/systemone`` surface on the pinned
``omi:auto:jev-decisions`` lane; the gateway holds the OpenRouter credential and
records accounting. This client never reaches a provider directly.

Every failure — gateway not configured, timeout, transport error, non-2xx,
an answer that does not match the questions asked, or a different model
version than the pinned one — returns ``None``. Callers treat ``None`` as "no
answer" and keep their existing safe default. Nothing here raises.

**`SYSTEMONE_PATH`** = `'/v1/systemone'`

**`TRUNCATION_MARKER`** = `'\n[... truncated ...]\n'`

**`_RETRYABLE_STATUS_CODES`** = `frozenset({500, 502, 503, 504})`


## class `JevAnswers`

Validated answers for exactly the questions that were asked.

Decorators: `dataclass(frozen=True)`

- **`served_model`** = `Optional[str]`
- **`answers`** = `Mapping[str, Mapping[str, Any]]`
- **`usage`** = `Mapping[str, Any]`

### `noul(self, name: str) -> float`

Probability that the answer to a noul (yes/no) question is true.

### `choice_probability(self, name: str, option: str) -> float`

Probability of one option of a choice question (0.0 when absent).

## class `_AttemptFailed(Exception)` *(internal)*

### `__init__(self, outcome: str, *, retryable: bool) -> None`

## Functions

### `truncate_state(state: str, *, max_chars: int = JEV_MAX_STATE_CHARS) -> str`

Bound a state to the route's context window, keeping its head and tail.

Head carries the framing a state builder puts first; the tail is the most
recent speech. Both matter more than the middle of a long transcript.

### `ask_jev(state: str, questions: Mapping[str, Mapping[str, Any]], *, lane: str, model: str | None = None, expected_model: str = JEV_MODEL, timeout_seconds: float = JEV_CLIENT_TIMEOUT_SECONDS, max_attempts: int = JEV_CLIENT_MAX_ATTEMPTS, outcome_observer: Callable[[str], None] | None = None, record_decision_metrics: bool = True) -> Optional[JevAnswers]`

Ask Jev ``questions`` about ``state``. ``None`` on any failure.

``lane`` is the bounded product decision name used for metrics and gateway
usage attribution (currently ``conversation_relevance``).
``record_decision_metrics=False`` suppresses ``omi_jev_decision_total`` and
its latency histogram when another verifier uses the shared Jev client.

## Internal functions

### `_post_once(body: Mapping[str, Any], *, lane: str, timeout_seconds: float) -> object`

### `_validated_answers(raw: object, questions: Mapping[str, Mapping[str, Any]], *, expected_model: str = JEV_MODEL) -> Optional[JevAnswers]`

### `_is_pinned_model(value: object, *, expected_model: str = JEV_MODEL) -> bool`

The served model must be the pinned version or one of its dated snapshots.

### `_is_probability(value: object) -> bool`
