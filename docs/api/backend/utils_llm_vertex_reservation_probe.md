# `utils.llm.vertex_reservation_probe`

<small>`utils/llm/vertex_reservation_probe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/vertex_reservation_probe.py)</small>

Synthetic, globally leased reservation probe; never accepts user content.

## Functions

### `async probe_reservation(client: httpx.AsyncClient, token: Callable[[], Awaitable[str]], model: str, location: str) -> str`
