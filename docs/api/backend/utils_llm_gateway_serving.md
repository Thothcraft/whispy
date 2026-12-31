# `utils.llm.gateway_serving`

<small>`utils/llm/gateway_serving.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_serving.py)</small>

Gateway-only serving transport-failure classification.

## Functions

### `is_gateway_transport_failure(exc: BaseException) -> bool`

Return True for gateway unreachable / hard HTTP failures.
