# `models.geolocation`

<small>`models/geolocation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/geolocation.py)</small>

## class `Geolocation(BaseModel)`

- **`google_place_id`** = `Optional[str]`
- **`latitude`** = `float`
- **`longitude`** = `float`
- **`address`** = `Optional[str]`
- **`location_type`** = `Optional[str]`
- **`captured_at`** = `Optional[datetime]`
- **`capture_source`** = `Optional[Literal['current_position', 'last_known_position', 'manual', 'integration']]`
- **`accuracy`** = `Optional[float]`
- **`altitude`** = `Optional[float]`

### `deserialize_safe(cls, data: Any) -> Optional['Geolocation']`

`@classmethod`

Safely deserialize a Geolocation instance from a raw stored or cached record.

Handles legacy cached dicts (e.g. {'lat': ..., 'lng': ...}), and returns None
on validation failure or corrupted data instead of raising unhandled ValidationError.

## class `GeolocationInput(BaseModel)`

Released wire contract for coordinates accepted at legacy API boundaries.

Bounds are enforced before any value is cached, geocoded, or persisted. Keeping
this transport shape broad preserves clients released before the bound contract
existed, while ``Geolocation`` remains the only usable server-side value.

- **`google_place_id`** = `Optional[str]`
- **`latitude`** = `float`
- **`longitude`** = `float`
- **`address`** = `Optional[str]`
- **`location_type`** = `Optional[str]`
- **`captured_at`** = `Optional[datetime]`
- **`capture_source`** = `Optional[Literal['current_position', 'last_known_position', 'manual', 'integration']]`
- **`accuracy`** = `Optional[float]`
- **`altitude`** = `Optional[float]`

## Functions

### `validated_geolocation_or_none(geolocation: Optional[GeolocationInput]) -> Optional[Geolocation]`

### `geolocation_from_private_header(value: Optional[str]) -> Optional[Geolocation]`

Parse a bounded, authenticated transport header without ever logging coordinates.
