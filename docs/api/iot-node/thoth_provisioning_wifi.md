# `thoth.provisioning.wifi`

<small>`thoth/provisioning/wifi.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/provisioning/wifi.py)</small>

Wi-Fi control via NetworkManager — the provisioning path's egress.

Thin ``nmcli`` wrapper with an injectable backend so the provisioning
state machine is testable off-hardware. Everything the daemon needs is
``status() / scan() / connect() / disconnect()``; AP-mode support
(``ap_start``/``ap_stop``) backs Phase 4's fallback.

**`DEFAULT_IFACE`** = `'wlan0'`


## class `WifiStatus`

Decorators: `dataclass`

- **`present`** = `bool`
- **`connected`** = `bool`
- **`ssid`** = `Optional[str]`
- **`iface`** = `str`
- **`ip`** = `Optional[str]`

## class `WifiNetwork`

Decorators: `dataclass`

- **`ssid`** = `str`
- **`signal`** = `int`
- **`security`** = `str`

## class `NmcliWifiManager`

NetworkManager via nmcli — the real backend on Raspberry Pi OS.

### `__init__(self, iface: str = DEFAULT_IFACE)`

### `available() -> bool`

`@staticmethod`

### `ensure_radio(self) -> None`

Unblock the Wi-Fi PHY. The stock image ships
``options rfkill default_state=0`` — every radio starts
soft-blocked, so joins and autoconnect silently fail until
something clears it. ``nmcli radio wifi on`` goes through the
polkit grant (service user, netdev group) and NM clears the
rfkill soft block; the direct ``rfkill`` call is a best-effort
fallback when the daemon runs unprivileged.

### `status(self) -> WifiStatus`

### `scan(self) -> List[WifiNetwork]`

### `connect(self, ssid: str, psk: str, *, hidden: bool = False) -> WifiStatus`

Create/activate a WPA-PSK connection for ``ssid``.

### `disconnect(self) -> None`

### `ap_start(self, ssid: str, psk: str) -> bool`

Broadcast an AP via NM's hotspot support.

### `ap_stop(self) -> None`

**Internal methods**

### `_run(self, *args: str, timeout: float = 15.0) -> str`

## class `NullWifiManager`

No Wi-Fi hardware — provisioning reports 'no iface'.

- **`iface`** = `DEFAULT_IFACE`

### `available() -> bool`

`@staticmethod`

### `status(self) -> WifiStatus`

### `scan(self) -> List[WifiNetwork]`

### `connect(self, ssid, psk, *, hidden = False) -> WifiStatus`

### `disconnect(self) -> None`

### `ap_start(self, ssid, psk) -> bool`

### `ap_stop(self) -> None`

## Functions

### `ssid_hash(ssid: str) -> str`

SSIDs never leave the node raw — the wire carries this hash.

### `default_wifi_manager(iface: str = DEFAULT_IFACE)`
