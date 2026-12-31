# `whispy.whispy.cloud.faces`

<small>`whispy/whispy/cloud/faces.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/cloud/faces.py)</small>

FaceGallery — client helper for Brain's face asset store.

Pulls the PCA basis (``GET /v1/faces/basis``) and the enrolled gallery
(``GET /v1/faces/gallery``) so an edge ``EigenfaceRecognizer`` can
match live faces against known persons. Mirrors ContextCache: inject a
fetcher, TTL-cached, keeps the last good snapshot on fetch error.

## class `FaceGallery`

TTL-cached view of Brain's face basis + enrolled projections.

``fetcher`` must return the ``/v1/faces/gallery`` payload::

    {"basis_id": "...", "image_size": 64, "max_distance": 12.3,
     "persons": [{"name": "gad", "projection": [...]}, ...]}

``basis_fetcher`` (optional) returns the ``/v1/faces/basis`` .npz
bytes; pass it when the recognizer needs the basis too.

### `__init__(self, fetcher: Callable[[], Dict[str, Any]], basis_fetcher: Optional[Callable[[], bytes]] = None, ttl_s: float = 300.0)`

### `refresh(self) -> Dict[str, Any]`

### `gallery(self) -> Dict[str, Any]`

### `basis_bytes(self) -> Optional[bytes]`

### `persons(self) -> List[Dict[str, Any]]`

### `projections(self) -> Dict[str, List[List[float]]]`

{name: [projection, ...]} — ready for EigenfaceRecognizer.

### `max_distance(self) -> float`

**Internal methods**

### `_stale(self) -> bool`
