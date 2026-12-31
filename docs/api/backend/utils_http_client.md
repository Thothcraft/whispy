# `utils.http_client`

<small>`utils/http_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/http_client.py)</small>

Shared httpx.AsyncClient instances for outbound HTTP.

Implements Lane 1 of the 3-lane async architecture (issue #6369):
- Connection pooling per service
- Bounded concurrency via asyncio.Semaphore
- Per-target circuit breakers for webhooks
- Latest-wins dropping for audio-byte-level calls

Lifecycle: clients are lazily created on first use and should be closed
at application shutdown via ``close_all_clients()``.

**`_CGNAT_NETWORK`** = `ipaddress.ip_network('100.64.0.0/10')`

**`_CIRCUIT_BREAKER_FAILURE_THRESHOLD`** = `5`

**`_CIRCUIT_BREAKER_RECOVERY_TIMEOUT`** = `30`

**`_CIRCUIT_BREAKER_HALF_OPEN_MAX`** = `1`

**`_CIRCUIT_BREAKER_MAX_ENTRIES`** = `500`

**`_CIRCUIT_BREAKER_IDLE_TTL`** = `3600`

**`_LATEST_WINS_MAX_ENTRIES`** = `10000`

**`_LATEST_WINS_IDLE_TTL`** = `600`

**`_SEMAPHORE_CACHE_MAX`** = `100`

**`BATCH_VENDOR_CONCURRENCY`** = `64`


## class `UnsafeWebhookURLError(Exception)`

Raised when a developer-configured webhook/callback URL resolves to a
non-public address (private LAN, loopback, or the 169.254.169.254-style
cloud metadata range) — blocks SSRF via app webhook_url / setup_completed_url.

## class `WebhookCircuitBreaker`

Per-target circuit breaker for outbound webhook HTTP calls.

States:
  CLOSED  — normal operation, failures counted
  OPEN    — target is down, calls short-circuited
  HALF_OPEN — recovery probe allowed (single request)

Thread-safe: uses only time.monotonic() and simple int/bool fields with
no asyncio primitives.  Safe to call from multiple threads / event loops
(e.g. asyncio.run() in sync FastAPI endpoints, executor threads).
httpx.AsyncClient instances are likewise thread-safe (httpcore is
thread-safe), but their pooled connections are not portable across event
loops, so both they and the semaphores are keyed by loop ID.

### `__init__(self, url: str)`

### `state(self) -> str`

`@property`

### `last_access_time(self) -> float`

`@property`

### `allow_request(self) -> bool`

### `record_success(self)`

### `record_failure(self)`

## Functions

### `assert_public_http_url(url: str) -> str`

Reject webhook/callback URLs that don't point at a public host.

Returns the first resolved IP address (as a string). Callers that go on
to make the actual request MUST connect to that exact address (see
`pin_to_resolved_ip` / `safe_request_target`) rather than letting the
HTTP client re-resolve the hostname — otherwise a DNS record can be
swapped between this check and the real connect (DNS rebinding), and
this validation is worthless.

### `assert_public_http_url_all(url: str) -> list[str]`

Return every resolved public IP for `url` in answer order.

Same validation contract as `assert_public_http_url` — any
private/loopback/link-local/reserved answer rejects the whole URL — but
keeps all safe answers so pinned delivery can fall back across them.

### `pin_to_resolved_ip(url: str, resolved_ip: str) -> tuple[str, dict]`

Rewrite `url` to connect directly to `resolved_ip` instead of trusting
a second DNS lookup at connect time. Returns (pinned_url, extra) where
`extra` carries the `Host` header and TLS `sni_hostname` extension the
caller must merge into its request so the original hostname is still
used for virtual-host routing and certificate verification — the
connection targets the pinned IP, but looks and authenticates exactly
like a normal request to the original hostname.

### `safe_request_target(url: str) -> tuple[str, dict]`

Validate `url` (see `assert_public_http_url`) and return the
(pinned_url, extra_kwargs) pair callers should actually request —
closing the DNS-rebinding gap in one step. Raises UnsafeWebhookURLError
for anything private/loopback/link-local/reserved/unresolvable.

### `safe_request_targets(url: str) -> list[tuple[str, dict]]`

Pin `url` to every safe resolved address, best candidate first.

Like ``safe_request_target`` but preserves HTTPX's normal fallback across
public answers: dual-stack or multi-A endpoints should not lose delivery
just because the first answer is unreachable. Any unsafe answer in the
full set still rejects the target outright.

### `get_webhook_circuit_breaker(url: str) -> WebhookCircuitBreaker`

Get or create a circuit breaker for a webhook target URL.

Keyed by the URL path (scheme + host + path, without query params) so that
different webhook endpoints on the same host are isolated from each other.
Evicts stale entries when the registry grows beyond _CIRCUIT_BREAKER_MAX_ENTRIES.

### `latest_wins_start(uid: str) -> int`

Increment and return the current version for a uid's audio byte call.

### `latest_wins_check(uid: str, version: int) -> bool`

Return True if this version is still the latest for the uid.

### `get_webhook_semaphore() -> asyncio.Semaphore`

### `get_maps_semaphore() -> asyncio.Semaphore`

### `get_auth_semaphore() -> asyncio.Semaphore`

### `get_messaging_media_semaphore() -> asyncio.Semaphore`

Bound downloaded buffers and media preparation per serving event loop.

### `get_stt_semaphore() -> asyncio.Semaphore`

### `get_batch_vendor_semaphore() -> asyncio.Semaphore`

### `get_stt_proxy_semaphore() -> asyncio.Semaphore`

### `get_stt_probe_semaphore() -> asyncio.Semaphore`

### `get_tts_semaphore() -> asyncio.Semaphore`

### `get_llm_gateway_semaphore() -> asyncio.Semaphore`

### `get_desktop_gemini_semaphore() -> asyncio.Semaphore`

Bound concurrent desktop Gemini calls per event loop.

The proxy accepts large multimodal bodies, so an upstream stall must not be
allowed to turn every request into a new socket and an unbounded in-memory
body. The client pool uses the same limit below.

### `get_webhook_client() -> httpx.AsyncClient`

Return a shared async HTTP client for webhook delivery.

Uses aggressive connect timeout (2s) and 30s read timeout to match
the previous per-call timeout=30 that partner webhooks relied on.

### `get_pinned_delivery_client() -> httpx.AsyncClient`

Return the client used only for pinned webhook deliveries.

Pinned URLs connect by resolved IP while presenting another hostname, so a
pooled connection could be reused across hostnames and skip TLS
verification of the next pinned target. Keep-alive is therefore disabled
here; every other caller (including other webhook consumers such as the
web-search gateway) keeps the pooled ``webhook`` client above and must not
pay a TLS handshake per request.

### `get_maps_client() -> httpx.AsyncClient`

Return a shared async HTTP client for Google Maps geocoding.

### `get_auth_client() -> httpx.AsyncClient`

Return a shared async HTTP client for OAuth/auth token exchanges.

Keep-alive is disabled (`max_keepalive_connections=0`) for the same reason
as `get_tts_client()`: in Cloud Run we observed stale keep-alive sockets
being reused after the remote (Google/Apple/Firebase token endpoints) or an
intermediate NAT silently dropped them, raising asyncio's "handler is
closed" RuntimeError mid-request. That surfaced as intermittent HTTP 500s
on `/v1/auth/callback/{google,apple}` and `/v1/auth/token`, breaking both
Sign in with Google and Sign in with Apple (both providers share this
client). Auth token-exchange volume is low, so paying a TLS handshake per
request is a fine trade for eliminating the stale-socket failures.

### `get_stt_client() -> httpx.AsyncClient`

Return a shared async HTTP client for STT/ML services (long timeout).

### `get_batch_vendor_client() -> httpx.AsyncClient`

Shared async client for batch provider-STT vendor calls, isolated from listen's STT pool.

A Velma batch POST holds its socket for the whole transcription (the API is synchronous),
so it must never borrow the 8-connection pool latency-sensitive listen callers share.

### `get_stt_proxy_client() -> httpx.AsyncClient`

Return a shared async HTTP client for the client-facing STT proxy route.

Isolated from `get_stt_client()` on purpose: proxy uploads can hold a
connection for minutes each, and the listen pipeline's latency-sensitive
internal callers (VAD, speaker embedding, speech profile) share that pool
without a semaphore — bulk user traffic must never starve them.

Keep-alive is disabled for the same reason as `get_auth_client()` /
`get_tts_client()`: volume is low and idle gaps are long, so a silently
dropped keep-alive socket would surface as a RuntimeError (500) instead
of a clean 502. A TLS handshake per request is noise next to GPU
transcription time.

### `get_tts_client() -> httpx.AsyncClient`

Return a shared async HTTP client for Gemini/legacy TTS streaming.

Keep-alive is disabled (`max_keepalive_connections=0`) because in Cloud
Run we observed stale keep-alive sockets being reused after the remote
or an intermediate NAT silently dropped them, raising asyncio's
"handler is closed" error and returning 502 to the client. TTS
volume is low enough that paying a TLS handshake per request is fine,
and the correctness win is worth it.

### `get_web_fetch_client() -> httpx.AsyncClient`

Return a shared async HTTP client for user-initiated URL fetches.

Isolated from the webhook pool so slow/stalled external pages don't
compete with partner webhook delivery slots.

### `get_llm_gateway_client() -> httpx.AsyncClient`

Return the shared async client for the internal LLM gateway.

### `get_desktop_gemini_client() -> httpx.AsyncClient`

Return the pooled client for non-streaming desktop Gemini requests.

``read`` is the upstream idle/first-byte bound. The proxy owns a separate
absolute logical deadline so these per-phase limits cannot accumulate into
another multi-minute request.

### `get_desktop_gemini_stream_client() -> httpx.AsyncClient`

Return the pooled client for streaming desktop Gemini requests.

A 30-second read timeout is an idle-gap bound, not a total stream duration.
Long healthy SSE responses remain valid while silent upstream sockets are
released promptly.

### `async close_all_clients()`

Close all shared HTTP clients. Call at app shutdown.

Only this loop's clients can be closed: another loop's connections are
already gone with it, and awaiting aclose() on them raises the dead-handle
RuntimeError described in `_get_client`.

## Internal functions

### `_is_unsafe_ip(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> bool`

### `_evict_stale_circuit_breakers()`

Remove circuit breaker entries not accessed for longer than _CIRCUIT_BREAKER_IDLE_TTL.

Uses _last_access_time (updated on every allow_request call) so actively
used breakers are never evicted, regardless of failure state.

### `_evict_stale_latest_wins()`

Remove latest-wins entries for UIDs not seen recently.

### `_get_semaphore(name: str, limit: int) -> asyncio.Semaphore`

Get or create a semaphore for the current event loop.

Keyed by (loop_id, name) so each event loop gets its own set. This is
necessary because asyncio.run() in sync FastAPI endpoints creates a
fresh event loop per call, and semaphores are loop-bound.

The main FastAPI event loop (used by async endpoints) reuses the same
loop_id for the lifetime of the process, so its semaphores are stable.
Entries from short-lived asyncio.run() loops are pruned when the cache
grows beyond _SEMAPHORE_CACHE_MAX to prevent unbounded growth.

### `_evict_foreign_loop_semaphores(live_loop_id: int) -> None`

Drop semaphores belonging to loops other than the one running now.

Mirrors _evict_stale_circuit_breakers / _evict_stale_latest_wins: remove only what is
stale. A blanket clear() also dropped the running loop's own entry, so the next caller
got a fresh Semaphore while in-flight tasks still held permits on the old one — briefly
allowing twice the concurrency the limit exists to cap.

### `_get_client(name: str, factory: Callable[[], httpx.AsyncClient]) -> httpx.AsyncClient`

Get or create a shared client owned by the current event loop.

Clients are per-loop for the same reason as `_get_semaphore`: a pooled
keep-alive connection belongs to the event loop that opened it. Sync
FastAPI endpoints run `asyncio.run()`, which closes its loop on return, so
a process-wide client ends up holding connections whose loop is gone. The
next request on a live loop makes the pool discard one, and closing it
calls `write_eof()` on a freed uvloop handle — `RuntimeError: unable to
perform operation on <TCPTransport closed=True ...>; the handler is
closed`, which httpcore re-raises at the caller. In prod that surfaced as
intermittent HTTP 500s on `/v1/apps/enable` and dropped app-integration
webhook deliveries (~270/day).

A finished loop's entry is dropped when the next loop appears — its
clients cannot be closed (that is the same dead-handle error) and its
sockets went down with the loop. Each entry keeps the loop itself, both to
recognise that moment and so no two live entries can share an id.

The main FastAPI event loop keeps one stable entry, so async callers — the
hot paths — reuse their pool exactly as before.
