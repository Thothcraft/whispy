# `utils.conversations.location`

<small>`utils/conversations/location.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/location.py)</small>

## Functions

### `get_google_maps_location(latitude: float, longitude: float) -> Optional[Geolocation]`

### `resolve_geolocation(geolocation: Optional[Geolocation]) -> Optional[Geolocation]`

Enrich a raw geolocation via Google Places, keeping the original coordinates when the lookup
misses (returns None) or errors, so a geocode miss/failure never drops the user's location.

Only a geolocation that has coordinates but no google_place_id yet is enriched; anything else is
returned unchanged. Callers should assign the return value once (do not overwrite it afterward).

### `async async_get_google_maps_location(latitude: float, longitude: float) -> Optional[Geolocation]`

Async version of get_google_maps_location using httpx.AsyncClient.

### `async async_resolve_geolocation(geolocation: Optional[Geolocation]) -> Optional[Geolocation]`

Async variant of resolve_geolocation: enrich via async_get_google_maps_location, keeping the
original coordinates when the lookup misses (returns None) or errors.

### `async async_get_google_maps_city(latitude: float, longitude: float) -> Optional[str]`
