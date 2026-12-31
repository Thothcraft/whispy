# `firebaseIdToken.ts`

<small>`main/auth/firebaseIdToken.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/auth/firebaseIdToken.ts)</small>

## Functions

### `expectedProjectId()`

The build-time project id this bundle trusts, or '' when unconfigured.

### `certTtlMs(cacheControl: string | null)`

Seconds from a `Cache-Control` header's `max-age`, or the fallback TTL.

### `fetchCerts(fetchImpl: typeof fetch)`

Fetch + cache the certs, or null on any failure (network/non-2xx/bad body).

### `signingCerts(fetchImpl: typeof fetch)`

Fresh-enough certs: the cache while valid, else a re-fetch, else last-good.
