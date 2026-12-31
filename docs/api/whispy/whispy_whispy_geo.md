# `whispy.whispy.geo`

<small>`whispy/whispy/geo.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/geo.py)</small>

Public egress geolocation — each node resolves itself.

``public_geo()`` returns the caller's egress IP plus coarse postal
metadata via ipwho.is (no key required). Used by the thoth daemon's
``/api/v1/location`` endpoint and by ``LocalDevice.location()`` so a
node's postal code always reflects its own vantage point, not a
database row that can go stale.

**`_CACHE_TTL_S`** = `3600.0`


## Functions

### `public_geo(timeout: float = 8.0, force: bool = False) -> Optional[Dict[str, Any]]`

Resolve this node's public IP → coarse location.

Returns ``{"ip", "postal_code", "city", "region", "country",
"latitude", "longitude"}`` or ``None`` when unreachable. Cached for
one hour — egress IPs change slowly and the lookup should never be
on a hot path.
