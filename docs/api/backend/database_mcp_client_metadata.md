# `database.mcp_client_metadata`

<small>`database/mcp_client_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_client_metadata.py)</small>

Client ID Metadata Document (CIMD) fetch, validation, and Redis caching.

A URL-form OAuth ``client_id`` is an HTTPS URL pointing at a JSON metadata
document the third-party client publishes itself. Because the document comes
from an arbitrary host on the internet — and the URL is supplied by an
unauthenticated caller — fetching it is both an SSRF surface and a thread
exhaustion vector:

- DNS resolves on the dedicated bounded module-local pool and every single
  resolved address must be unambiguously public unicast (private, loopback,
  link-local, multicast, unspecified, reserved, NAT64 ``64:ff9b::/96`` and
  ``64:ff9b:1::/48``, IPv4-compatible ``::/96``, 6to4 ``2002::/16``, Teredo,
  and any IPv4-mapped/embedded form whose inner address is unsafe all reject
  the whole host — anti-rebinding).
- The TLS connection is pinned to a validated address while hostname
  verification stays on the original host, never follows redirects, tries
  valid addresses IPv4-first, and bounds the response size.
- DNS, connect, and the iterative ~1 KiB reads share ONE hard monotonic
  deadline of ``CIMD_FETCH_TIMEOUT_SECONDS`` — the socket read timeout is
  reset to the remaining budget before every recv so no slow-drip peer can
  hold a worker past the deadline.
- Failures are negative-cached for ``CIMD_NEGATIVE_CACHE_TTL_SECONDS`` keyed
  by the canonical URL so cache-busting retries back off.

Only a whitelist of validated fields is ever cached or returned — the raw
response is discarded. ``_resolver``/``_dial`` keyword hooks exist strictly
for tests; production callers never pass them, so loopback stays rejected.

**`CIMD_MAX_URL_CHARS`** = `2048`

**`CIMD_MAX_BODY_BYTES`** = `16 * 1024`

**`CIMD_FETCH_TIMEOUT_SECONDS`** = `3.0`

**`CIMD_NEGATIVE_CACHE_TTL_SECONDS`** = `60`

**`CIMD_MAX_REDIRECT_URIS`** = `20`

**`CIMD_MAX_CLIENT_NAME_CHARS`** = `64`

**`CIMD_CACHE_TTL_MAX_SECONDS`** = `3600`

**`_CIMD_CACHE_KEY_PREFIX`** = `'mcp:cimd:'`

**`_CIMD_NEG_CACHE_KEY_PREFIX`** = `'mcp:cimd:neg:'`

**`_CIMD_INTEGRITY_TAG`** = `'cimd'`

**`_CIMD_READ_CHUNK_BYTES`** = `1024`

**`_CIMD_MAX_HEAD_BYTES`** = `16 * 1024`

**`_CIMD_MAX_WIRE_BYTES`** = `_CIMD_MAX_HEAD_BYTES + CIMD_MAX_BODY_BYTES + 64`

**`_NATIVE_LOOPBACK_HOSTS`** = `{'localhost'}`

**`_NATIVE_LOOPBACK_SUFFIX`** = `'.localhost'`

**`_NAT64_WELL_KNOWN_PREFIX`** = `ipaddress.IPv6Network('64:ff9b::/96')`

**`_NAT64_LOCAL_USE_PREFIX`** = `ipaddress.IPv6Network('64:ff9b:1::/48')`

**`_6TO4_PREFIX`** = `ipaddress.IPv6Network('2002::/16')`

**`_IPV4_COMPATIBLE_PREFIX`** = `ipaddress.IPv6Network('::/96')`

**`_SITE_LOCAL_PREFIX`** = `ipaddress.IPv6Network('fec0::/10')`

**`_CIMD_DNS_WORKERS`** = `4`

**`_CIMD_DNS_QUEUE`** = `8`


## class `McpCimdUnavailable(RuntimeError)`

The bounded CIMD fetch path cannot take more work right now.

The OAuth layer maps this to a fast ``temporarily_unavailable``/503 —
never queueing unauthenticated network fetches on shared pools and never
negative-caching a capacity signal.

## class `_BoundedPool` *(internal)*

Thread pool whose submit fails fast once workers plus queue are full.

Kept module-local (not ``utils.executors``) because ``database`` must not
import ``utils`` — and because an unauthenticated caller must never grow
an unbounded DNS work queue on a shared pool.

### `__init__(self, workers: int, queue: int) -> None`

### `submit(self, fn: Callable[..., Any], *args: Any) -> 'concurrent.futures.Future[Any]'`

## class `_PreloadedSocket` *(internal)*

Feeds already-buffered response bytes into ``http.client``'s parser —
all real socket I/O happened under the shared deadline.

### `__init__(self, data: bytes)`

### `makefile(self, *args: Any, **kwargs: Any) -> io.BytesIO`

## Functions

### `parse_metadata_url(client_id: str) -> Optional[Tuple[str, str]]`

Return ``(ascii_host, request_target)`` for a safe HTTPS metadata URL.

Query strings are rejected outright: they cannot change which client a
document describes but would let an attacker mint unbounded distinct
fetch/cache identities for one host (cache-busting).

### `sanitize_client_name(value: object) -> str`

NFKC-normalize, strip bidi/control/format characters, clamp to 64
printable characters so a hostile ``client_name`` cannot spoof or inject.

### `get_url_client(client_id: str) -> Optional[Dict[str, Any]]`

Resolve a URL-form client id to a client record, or ``None``.

Non-HTTPS URLs, URLs with query/fragment components, unreachable hosts,
and invalid documents all return ``None`` — an unknown client — without
any network access unless the URL itself passed the SSRF checks above.
May raise ``McpCimdUnavailable`` when the bounded fetch path is saturated.

## Internal functions

### `_is_global_unicast(address: Any) -> bool`

### `_is_safe_resolved_address(raw: str) -> bool`

A resolved address is usable only when it — or the IPv4 embedded in a
transition form — is unambiguously public unicast.

### `_ipv4_first(addresses: List[str]) -> List[str]`

Order validated addresses IPv4-first so a working v4 path wins over a
possibly blackholed v6 route inside the shared deadline.

### `_resolve_public_addresses(hostname: str, deadline: float) -> List[str]`

Resolve ``hostname`` on the dedicated bounded DNS pool and keep the
addresses only when every single one passes the vector checks — a single
unsafe answer rejects the whole host (anti-rebinding). IPv4 sorts first.

### `_get_tls_context() -> ssl.SSLContext`

Lazily load the default verifying context — importing this module (and
its cert store I/O) must stay cheap.

### `_dial_tls(address: str, hostname: str, deadline: float) -> ssl.SSLSocket`

TCP-connect to the VALIDATED ``address``:443 and complete TLS with SNI
and certificate/hostname verification for ``hostname`` (never the IP).
``deadline`` is the absolute monotonic deadline shared with the caller:
the socket timeout is re-anchored to the remaining budget immediately
before ``wrap_socket`` so a stalled handshake cannot overrun it.

### `_header_content_length(head: bytes) -> Optional[int]`

### `_read_response(tls: ssl.SSLSocket, hostname: str, target: str, deadline: float) -> Optional[bytes]`

Send one GET and read the raw response in ~1 KiB chunks, each recv
bounded by the remaining shared deadline so no single read can overrun
it. A peer that stalls mid-response ends usable input here — whatever
arrived is parsed (or rejected) downstream.

### `_parse_metadata_response(raw: bytes) -> Optional[Tuple[Dict[str, Any], int]]`

Parse the buffered response: 200 + application/json + bounded JSON
object body, or ``None``. Returns ``(document, cache_ttl_seconds)``.

### `_fetch_document(hostname: str, target: str, *, _resolver: Optional[Callable[[str, float], List[str]]] = None, _dial: Optional[Callable[[str, str, float], Any]] = None) -> Optional[Tuple[Dict[str, Any], int]]`

Fetch the metadata document under ONE hard monotonic deadline shared by
DNS, connect, and the iterative body reads; every validated address is
tried IPv4-first until one serves a usable response or the deadline ends.

``_resolver``/``_dial`` are test-only hooks — production callers never
pass them, so the SSRF address checks can never be bypassed in prod.

### `_cache_ttl_seconds(cache_control: Optional[str]) -> int`

Honor ``max-age`` and the no-caching directives, clamped at one hour.
``no-store``, ``no-cache`` (must revalidate), and ``private`` (not for a
shared/server-side cache) all disable caching entirely.

### `_is_native_loopback_host(host: str) -> bool`

### `_valid_cimd_redirect_uri(uri: object) -> bool`

CIMD redirect URIs are exact-match only: HTTPS, or HTTP strictly on a
loopback/localhost host for native PKCE apps. No userinfo, no fragment.

### `_display_name_for(metadata: Dict[str, Any], hostname: str) -> str`

Consent-screen name: every self-published ``client_name`` is suffixed
with the verified ASCII host — a near-homoglyph like Cyrillic "Сlaude"
slips past any exact-match brand check, so the suffix is unconditional.
The host itself is never doubled when it is already the fallback name.

### `_validated_metadata(document: Dict[str, Any], client_id: str) -> Optional[Dict[str, Any]]`

Reduce a fetched (or cached) document to the whitelisted fields the
authorization flow may trust, or ``None`` when anything fails.

### `_cache_key(client_id: str) -> str`

### `_neg_cache_key(canonical_url: str) -> str`

### `_read_cached(client_id: str) -> Optional[Dict[str, Any]]`

### `_write_cache(client_id: str, metadata: Dict[str, Any], ttl_seconds: int) -> None`

### `_negative_cached(canonical_url: str) -> bool`

### `_negative_cache(canonical_url: str) -> None`

Suppress repeat fetches for a URL that just failed for
``CIMD_NEGATIVE_CACHE_TTL_SECONDS`` — a failing host must not get a fresh
3-second fetch on every unauthenticated request.
