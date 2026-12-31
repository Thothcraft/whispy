# `thoth.mdns`

<small>`thoth/mdns.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/mdns.py)</small>

Best-effort mDNS advertisement for the local dashboard/API.

Linux/Pi nodes get ``<hostname>.local`` from Avahi; Windows has no
mDNS responder, so nodes like ``thoth-denver`` are unreachable by
name without this. We register ``_thoth._tcp`` + ``_http._tcp``
services whose ``server=`` records point at ``<name>.local``.

When a system responder (Avahi) already owns the hostname we publish
**only** the service records (PTR/SRV/TXT) — no A record — so we never
fight it for the name and the hostname survives daemon restarts. On
hosts with no responder we publish the primary LAN address ourselves.

Soft dependency: missing ``zeroconf`` just disables advertisement.

**`_SERVICE_TYPES`** = `('_thoth._tcp.local.', '_http._tcp.local.')`


## class `MdnsAdvertiser`

### `__init__(self) -> None`

### `start(self, names: Iterable[str], port: int, device_id: str = '') -> Optional['MdnsAdvertiser']`

### `close(self) -> None`

## Internal functions

### `_sanitise(name: str) -> str`

hostname-safe mDNS label: lowercase, [a-z0-9-], no edge dashes.

### `_system_responder_active() -> bool`

A system mDNS responder already publishes ``<hostname>.local``.

Avahi keeps its socket at ``/run/avahi-daemon/socket`` while running;
systemd-resolved mDNS is rarer and skipped. When present, publishing
our own A record for the hostname conflicts (Avahi yields and renames
itself to ``<host>-2``, and our records die with the daemon).

### `_lan_addresses() -> List[str]`

Primary LAN IPv4(s) — never loopback/link-local.

``getaddrinfo(hostname)`` is useless for this: Debian/cloud-init maps
the hostname to ``127.0.1.1`` in /etc/hosts. A UDP "connect" to an
unroutable address reveals the primary outbound interface instead.
