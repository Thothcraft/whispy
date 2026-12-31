# `thoth.local_api.server`

<small>`thoth/local_api/server.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/local_api/server.py)</small>

Authenticated local API — loopback HTTP for the CLI and LAN clients.

Bound to localhost by default. Every request requires
``Authorization: Bearer <local_token>`` (the token lives in
``~/.thoth/config.json``). This is the node's local control surface —
it is never exposed to the public Internet (§24).

The same handler class also serves the node dashboard (React ``dist/``
on port 80 per CONTRACT §5): document and asset fetches authenticate via
``?token=`` once, which sets a ``thoth_dash`` session cookie, or via the
Bearer header/XHR path. When the privileged port cannot be bound the
daemon falls back to serving the UI on the API port.

**`_DASHBOARD_DIR`** = `Path(__file__).resolve().parents[1] / 'dashboard' / 'dist'`

**`_CONTENT_TYPES`** = `{'.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8',`


## class `_Handler(BaseHTTPRequestHandler)` *(internal)*

- **`server_version`** = `'ThothLocal/0.1'`

### `log_message(self, *args)`

### `daemon(self)`

`@property`

### `do_GET(self)`

### `do_POST(self)`

### `do_PUT(self)`

### `do_DELETE(self)`

**Internal methods**

### `_json(self, code: int, body: Any) -> None`

### `_authorized(self) -> bool`

### `_token_qs_ok(self, qs) -> bool`

Browser-doc auth: ``?token=<local_token>`` for page/asset fetches
where no Authorization header can be set (initial GET /, downloads).

### `_html(self, code: int, body: str, set_cookie: bool = False) -> None`

### `_redirect(self, location: str) -> None`

### `_static(self, rel: str) -> None`

Serve a file from the built dashboard ``dist/`` tree.

### `_dashboard_authorized(self, qs) -> bool`

Auth for document/asset fetches: ``?token=`` once (cookie is
set), the Bearer header on XHR, or the session cookie.

### `_dashboard_index(self) -> Optional[Path]`

### `_file(self, path, download_name: Optional[str] = None) -> None`

### `_body(self) -> dict`

### `_raw_body(self) -> bytes`

### `_multipart_file(self) -> tuple`

(file_bytes, params) from a multipart/form-data body — the
whisper.cpp ``/inference`` convention the app's localWhisper
provider speaks (``file`` audio part + scalar fields).

### `_sse(self, daemon, kinds: str = '') -> None`

Server-Sent Events over the daemon's EventHub.

``kinds`` is an optional comma filter (e.g. ``?kind=observation``).
Runs until the client disconnects; keepalive comments hold the
socket through proxies.

### `_authorized_header(self) -> bool`

## class `_FastBindHTTPServer(ThreadingHTTPServer)` *(internal)*

ThreadingHTTPServer without the reverse-DNS stall.

``HTTPServer.server_bind`` calls ``socket.getfqdn(host)`` which can
block ~20s on Windows when the resolver is slow — the node API must
come up immediately.

### `server_bind(self) -> None`

## class `_DualStackHTTPServer(_FastBindHTTPServer)` *(internal)*

IPv6 wildcard socket with V6ONLY=0 — accepts v4-mapped clients too.

Avahi/Bonjour advertise AAAA records for ``thoth-*.local``; an
IPv4-only listener makes the dashboard unreachable for clients that
prefer the v6 address.

- **`address_family`** = `__import__('socket').AF_INET6`

### `server_bind(self) -> None`

## class `LocalAPIServer`

Threaded loopback HTTP server hosting the node's local API.

``serve_ui`` gates the dashboard surface (GET ``/`` + ``/assets/*``);
API routes are always available on whatever port the server binds.

### `__init__(self, daemon, host: str = '127.0.0.1', port: int = 5000, token: str = '', serve_ui: bool = True, dashboard_dir: Optional[Path] = None)`

### `start(self) -> 'LocalAPIServer'`

### `url(self) -> str`

`@property`

### `stop(self) -> None`

**Internal methods**

### `_make_server(self)`

Wildcard binds prefer a dual-stack socket; explicit/loopback
hosts stay on the default IPv4 class.

## Internal functions

### `_device_listed(devices: list, device_id: str) -> bool`

Is ``device_id`` present anywhere in a Brain /v1/devices payload?

Contract drift between Brain deploys moves the uuid across fields
(``id`` / ``stable_uuid`` / ``device_id`` / ``uuid``); match any
string value, case- and dash-insensitive, so an older API can't
wrongly refuse a rightful owner.
