# `utils.other.response_gzip`

<small>`utils/other/response_gzip.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/response_gzip.py)</small>

Response gzip compression with streaming-endpoint exemptions.

The API serves JSON responses to browsers, the web admin and OkHttp-based
clients uncompressed today; those clients send ``Accept-Encoding: gzip`` and
pay the transfer on the Cloud Run / GCE egress lines. This middleware applies
Starlette's ``GZipMiddleware`` for ordinary buffered responses only.

Starlette's GZipMiddleware compresses any matching response, including
``StreamingResponse``. Token/SSE/audio streams must keep their chunk
boundaries and first-byte latency, so the routes that stream are exempted by
path before the request reaches the compressor:

- routes declared ``response_class=StreamingResponse`` (voice-messages SSE,
  both ``/v1/tts/synthesize`` routes, the ``/v1/sync/audio/`` download) are
  pinned by ``tests/unit/test_response_gzip.py``, which fails when a new
  streaming route appears without an exemption;
- routes that return ``StreamingResponse`` conditionally (``/v2/chat/completions``
  with ``stream: true``, the desktop gemini proxy, the chunked
  ``/v1/users/export`` document) are exempted here and listed manually.

New streaming routes must be added to the exemption set in the same change.

Starlette's compressor matches a bare substring ``"gzip" in accept-encoding``
and ignores quality values, so a client sending ``gzip;q=0`` would still be
compressed. ``_gzip_acceptable`` parses the quality values first (RFC 9110
§12.5.3) and routes such requests to the plain app.

**`_EXEMPT_PATHS`** = `frozenset({'/v2/voice-messages', '/v1/tts/synthesize', '/v2/tts/synthesize', '/v2/chat/completions'})`

**`_EXEMPT_PREFIXES`** = `('/v1/sync/audio/', '/v1/proxy/gemini', '/v1/users/export')`

**`_EXEMPT_CONVERSATION_SUFFIXES`** = `('/summary/stream', '/summary/live-catchup/stream')`


## class `GatedGZipMiddleware`

GZipMiddleware, except for the streaming endpoints named above and for
clients whose Accept-Encoding rules gzip out with a zero quality value.

### `__init__(self, app: ASGIApp, minimum_size: int = 1024, compresslevel: int = 6) -> None`

### `async __call__(self, scope: Scope, receive: Receive, send: Send) -> None`

## Internal functions

### `_is_exempt(path: str) -> bool`

### `_header(scope: Scope, name: str) -> str`

### `_gzip_acceptable(accept_encoding: str) -> bool`

True when gzip is named with a non-zero quality value (RFC 9110 §12.5.3).

A wildcard-only header (``*``) passes this check but stays identity in
practice: the underlying Starlette compressor requires the literal
``gzip`` token. Serving identity is always RFC-acceptable.
