# `utils.screen_frames.canonicalize`

<small>`utils/screen_frames/canonicalize.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/canonicalize.py)</small>

Image canonicalisation for screen-frame egress (contract §4 step 2).

The canonical digest computed here is authoritative, not the client's
transport-check digest from step 1. Every downstream decision — the judge,
the approval, the writer — is bound to these exact re-encoded bytes.

**`CANONICAL_LONG_EDGE_PX`** = `1600`

**`CANONICAL_JPEG_QUALITY`** = `82`

**`THUMBNAIL_LONG_EDGE_PX`** = `480`

**`THUMBNAIL_JPEG_QUALITY`** = `75`


## class `ScreenFrameCanonicalizationError(Exception)`

A candidate could not be turned into a safe canonical JPEG.

Callers MUST treat this as a per-candidate fail-closed rejection
(reject_reason="unreadable") — never a request-level error, and never
stored bytes. It short-circuits before the judge is ever called, since
there is nothing safe to send it.

### `__init__(self, reason: str)`

## class `CanonicalFrame`

Decorators: `dataclass(frozen=True)`

- **`jpeg_bytes`** = `bytes`
- **`sha256_hex`** = `str`
- **`width`** = `int`
- **`height`** = `int`
- **`thumbnail_jpeg_bytes`** = `bytes`

## Functions

### `canonicalize_candidate(raw_bytes: bytes) -> CanonicalFrame`

Decode, apply EXIF orientation, strip metadata, bound size, re-encode.

Raises ScreenFrameCanonicalizationError for corrupt/undecodable bytes or
an animated/multi-frame image (GIF, APNG, multi-page). See the class
docstring for the fail-closed contract this implies for callers.

## Internal functions

### `_resize_long_edge(image: Image.Image, long_edge_px: int) -> Image.Image`

### `_encode_jpeg(image: Image.Image, quality: int) -> bytes`
