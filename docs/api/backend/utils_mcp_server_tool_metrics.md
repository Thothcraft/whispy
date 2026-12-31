# `utils.mcp_server.tool_metrics`

<small>`utils/mcp_server/tool_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/tool_metrics.py)</small>

Unsampled Prometheus metrics for hosted MCP tool calls.

PostHog's ``MCP Tool Call`` event is sampled per user and carries no response
size, so it cannot answer "which tools fail, how slow are they, how big are
their answers, how often are reads cut short" for every call. These series can.

Every label is bounded: ``tool`` is allowlisted to the registry (else
``unknown``), ``client`` is the analytics client family, ``outcome`` and
``error_category`` are closed sets. No uid, query, id or payload is a label.

**`_OUTCOMES`** = `frozenset({'success', 'error'})`

**`_ERROR_CATEGORIES`** = `frozenset({'none', 'authorization_denied', 'validation', 'unknown_tool', 'internal', 'capped'})`

**`DURATION_BUCKETS`** = `(0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 60.0, 120.0)`

**`RESPONSE_CHAR_BUCKETS`** = `(1000, 4000, 16000, 32000, 64000, 100000, 120000, 250000)`


## Functions

### `record_tool_call(tool_name: Any, *, auth_type: Any, client_id: Optional[str], outcome: str, error_category: str, duration_ms: float) -> None`

### `record_tool_result(tool_name: Any, result: Mapping[str, Any], payload: Mapping[str, Any]) -> None`

Size and truncation of a successful result, from the text content already serialized.

## Internal functions

### `_registered(name: str, kind: type, labels: list, factory)`

Module-reload-safe: isolated test loads reuse the one registered collector of the same shape.
