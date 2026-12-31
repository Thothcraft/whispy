# `utils.llm.vertex_reservation_response`

<small>`utils/llm/vertex_reservation_response.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/vertex_reservation_response.py)</small>

Bounded, content-free proof of a completed Vertex provisioned response.

## class `ReservationResponseEvidence`

Accumulate completion and traffic metadata, never generated content.

A stream must end at an SSE frame boundary, with every seen candidate
finished and no contradictory traffic metadata. EOF alone is not success.

### `__init__(self) -> None`

### `observe(self, payload: Any) -> None`

### `feed(self, chunk: bytes) -> None`

### `traffic_type(self) -> str | None`

## Functions

### `completed_provisioned_traffic(payload: Any) -> str | None`
