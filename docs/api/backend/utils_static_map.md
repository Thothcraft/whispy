# `utils.static_map`

<small>`utils/static_map.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/static_map.py)</small>

Static map preview images — the single provider seam for app map previews.

Every in-app map preview is rendered through ``GET /v1/static-map``
(``routers/static_map.py``): the server holds the only Maps key, builds the
provider URL here, and caches rendered bytes in Redis keyed by the quantized
pin set, size and theme, so repeat renders of the same place (the home recap carousel
re-renders often) cost one upstream call per distinct pin set. Swapping the
provider means changing this module only.

Coordinates are never logged — only counts and outcomes (see
``utils/conversations/location.py`` for the same rule).

**`_MAX_AXIS_PX`** = `640`

**`_PIN_PRECISION`** = `4`

**`_MAX_PINS`** = `50`

**`_CACHE_VERSION`** = `4`

**`_CACHE_TTL_SECONDS`** = `604800`

**`_RENDER_LOCK_TTL_SECONDS`** = `30`

**`_RENDER_POLL_INTERVAL_SECONDS`** = `0.25`

**`_RENDER_WAIT_TIMEOUT_SECONDS`** = `15.0`

**`_DARK_STYLES`** = `['style=element:geometry%7Ccolor:0x161616', 'style=element:labels.icon%7Cvisibility:off', 'style=element:labels.text.fil`

**`_LIGHT_STYLES`** = `['style=element:geometry%7Ccolor:0xeaeaea', 'style=element:labels.icon%7Cvisibility:off', 'style=element:labels.text.fil`

**`_STYLES`** = `{'dark': _DARK_STYLES, 'light': _LIGHT_STYLES}`

**`_SCALE`** = `2`

**`_TILE_PX`** = `256`

**`_STREET_ZOOM`** = `15`

**`_FIT_MARGIN_PX`** = `24`

**`_PIN_RADIUS`** = `9.0`

**`_PIN_RING`** = `3.4`

**`_PIN_CENTER`** = `2.7`

**`_PIN_INK`** = `{'dark': ((255, 255, 255), (0, 0, 0)), 'light': ((0, 0, 0), (255, 255, 255))}`

**`_MAX_SIN_LATITUDE`** = `math.tanh(math.pi)`


## class `MalformedPinsError(ValueError)`

Client sent a pins parameter that cannot be parsed into bounded coordinates.

## class `PinsDoNotFitError(ValueError)`

The pins spread wider than the render holds, even at the provider's widest zoom.

## Functions

### `parse_pins(pins: str) -> List[Tuple[float, float]]`

Parse ``lat,lng|lat,lng|...`` into bounded, de-duplicated, sorted pins.

De-duplication and sorting happen on the quantized values so the same place
always maps to the same cache entry regardless of pin order or repeats.

### `frame_pins(pins: List[Tuple[float, float]], width: int, height: int) -> Tuple[Tuple[float, float], int]`

The render's centre and zoom: one pin centred at street zoom; several, the
closest zoom (at most street zoom) that keeps every pin a margin inside the
frame. Framed here rather than by the provider so the pins can be drawn where
they land. Raises ``PinsDoNotFitError`` when they don't fit even at zoom 0.

### `pin_pixels(pins: List[Tuple[float, float]], center: Tuple[float, float], zoom: int, width: int, height: int) -> List[Tuple[float, float]]`

Where each pin lands in the render, in its ``scale=2`` pixels.

### `draw_pins(image: bytes, pins: List[Tuple[float, float]], width: int, height: int, theme: MapTheme) -> bytes`

Draw each pin's dot onto a provider render (PNG in, PNG out).

### `build_static_map_url(pins: List[Tuple[float, float]], width: int, height: int, api_key: str, theme: MapTheme = 'dark') -> str`

Build the provider URL for the quantized pin set, size and theme.

The frame comes from ``frame_pins`` (one pin centred at street zoom; several
fitted inside the frame), and the provider draws no marker: ``draw_pins``
adds the dots after the render.

Callers pass already-normalized dimensions (see ``_effective_dimensions``);
the provider serves at most 640px per axis (1280 with ``scale=2``).

Provider URL budget: the Maps Static API restricts URLs to 16,384
characters (https://developers.google.com/maps/documentation/maps-static/
start). The old 2,048 figure is the legacy v2 limit and now belongs to the
separate Maps URLs service — do not guard against it. Measured worst case
with either theme's style list is about 1.2KB whatever the pin count, since the
pins no longer appear in the URL; re-measure if the style list or provider
changes.

### `async fetch_static_map(pins: List[Tuple[float, float]], width: int, height: int, theme: MapTheme = 'dark') -> Optional[bytes]`

Return cached rendered bytes, fetching from the provider on a miss.

Returns ``None`` on any upstream failure — callers surface an error and the
app falls back to its offline canvas; a failure is never cached.

Stampede dedup: a cache miss takes a short-lived per-key render lock
(``r.set(nx=True)``). The lock holder renders once; concurrent misses poll
the cache for the holder's result and, if the wait budget expires, render
without the lock — a lost lock must never turn into a 502, so every lock
error path fails open to a plain fetch.

## Internal functions

### `_world(latitude: float, longitude: float) -> Tuple[float, float]`

Web Mercator position as a fraction of the world, 0..1 on each axis. A latitude past
the projection's edge lands on it, as on the provider's tiles.

### `_wrapped(dx: float) -> float`

A world-x offset taken the short way round the antimeridian, in [-0.5, 0.5).

### `_from_world(x: float, y: float) -> Tuple[float, float]`

### `_pin_sprite(theme: MapTheme) -> Image.Image`

`@lru_cache(maxsize=2)`

One pin with its shadow, drawn at 4x and box-averaged down: smooth edges, no halo.

### `_effective_dimensions(width: int, height: int) -> Tuple[int, int]`

Normalize oversized requests with one proportional scale factor.

Scaling both axes by ``min(1, 640/width, 640/height)`` (instead of
independent per-axis clamps) preserves the aspect ratio AND makes every
request that differs only by scale share one cache entry — the provider
serves at most 640px per axis (1280 with ``scale=2``).

### `_cache_key(pins: List[Tuple[float, float]], width: int, height: int, theme: MapTheme = 'dark') -> str`

### `async _read_cache(key: str) -> Optional[bytes]`

### `async _write_cache(key: str, image: bytes) -> None`

### `async _render_from_provider(pins: List[Tuple[float, float]], width: int, height: int, theme: MapTheme) -> Optional[bytes]`

Fetch a fresh render from the provider. Failures return ``None`` and are never cached.
