# `http_pool_manager.dart`

<small>`backend/http/http_pool_manager.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/http_pool_manager.dart)</small>

## class `_ObservedStreamedResponse extends http.StreamedResponse implements http.BaseResponseWithUrl`

## class `HttpPoolManager`

### `resetConnections()`

Sends every later request over new sockets.

Keep-alive sockets live as long as requests keep arriving within the idle
timeout, so they outlive a Wi-Fi/cellular switch; iOS then fails the
reused socket with EADDRNOTAVAIL ("Can't assign requested address").
The old pool is retired, not closed: closing cancels connects in flight.
Its requests and response streams finish, its idle sockets expire, and
whatever is still open at its deadline was stalled and is closed.

### `_closeRetired(IOClient client)`

### `_resetAfterTransportFailure(Object error, IOClient failedClient)`

A transport failure can mean the network under the pool is gone, and the
failed socket's idle siblings were opened on the same network. Only the
pool that failed is replaced, so a burst of its failures resets once.

### `stampRequestTime(http.BaseRequest request)`

Stamps a fresh X-Request-Start-Time on any outgoing request.
Shared enforcement point: every pooled request flows through send() or
sendStreaming(), and the deliberately unpooled upload path
(makeMultipartApiCallUnpooled in shared.dart) calls this directly, so
retries, pool-queued requests, and multipart uploads all get a current
timestamp. (#6274)

### `_applyJourneyFaults(http.BaseRequest request)`

Local-dev journey fault chokepoint. Every pooled request consults the
gate; with no fault armed (and always in production-family builds, where
arming is impossible) this is a no-op and the request is untouched.

### `dispose()`
