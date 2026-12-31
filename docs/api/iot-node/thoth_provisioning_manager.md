# `thoth.provisioning.manager`

<small>`thoth/provisioning/manager.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/provisioning/manager.py)</small>

Provisioning state machine — credentials in (BLE GATT / local API),
Wi-Fi out, ``net.link.v1`` observations on every edge.

States: ``disabled → idle → provisioning → online | failed`` (+ ``ap``
when AP fallback is engaged, Phase 4). The manager serializes credential
requests on one worker thread so a BLE write and an API POST can't
interleave nmcli calls.

**`STATES`** = `('disabled', 'idle', 'provisioning', 'online', 'failed', 'ap')`

**`_PROV_FILE`** = `'provisioning.json'`

**`_ESP32_USB_VIDS`** = `(12346, 6790, 4292, 1027)`


## class `ProvisionManager`

Owns the bring-up loop. ``wifi`` is injectable — the state machine
is fully testable with a fake; production uses
:func:`~thoth.provisioning.wifi.default_wifi_manager`.

### `__init__(self, config: Any, emit: Callable[[Observation], Any], device_id: str, wifi: Any = None, ble: Any = None, path: Optional[Path] = None)`

### `enabled(self) -> bool`

`@property`

### `start(self) -> 'ProvisionManager'`

### `stop(self) -> None`

### `provision(self, ssid: str, psk: str = '', hidden: bool = False) -> Dict[str, Any]`

Queue a credential application (BLE write or API POST).

### `disconnect(self) -> Dict[str, Any]`

Queue a Wi-Fi disconnect — drops the STA link and re-engages
the commissioning surface (BLE GATT / AP fallback) so first-time
setup stays reachable.

### `scan_payload(self) -> List[Dict[str, Any]]`

### `status_payload(self) -> Dict[str, Any]`

### `status(self) -> Dict[str, Any]`

Local-facing status — SSID is fine here (never uplinked raw).

**Internal methods**

### `_load(self) -> Dict[str, Any]`

### `_save(self) -> None`

### `_conf(self, key: str, default: Any) -> Any`

### `_loop(self) -> None`

Worker: derive state from wifi status, then service queued
credential requests. Polls at ~1Hz; requests preempt the poll.

### `_tick(self) -> None`

### `_apply(self, req: Dict[str, Any]) -> None`

### `_sync_esp32_wifi(self, ssid: str, psk: str) -> None`

Push the same AP credentials to any ESP32 (thoth_csi) on USB —
the board's serial console accepts ``wifi=<ssid>,<pass>`` (persists,
reboots, joins the AP, then pings the gateway for high-rate CSI).
Best-effort: a non-ESP32 port just ignores the line.

### `_fail(self, err: str) -> None`

### `_enter_ap(self) -> None`

AP fallback — ``thoth-setup-<id6>`` so first-boot setup stays
reachable when STA credentials fail.

### `_set_state(self, state: str, error: Optional[str] = None) -> None`

### `_safe_status(self) -> Optional[WifiStatus]`

### `_link_obs(self, status: WifiStatus) -> None`

``net.link.v1`` edge — hashed SSID, never the raw string.

### `_install_gatt_handlers(self) -> None`

### `_start_gatt(self) -> None`

### `_stop_gatt(self) -> None`

### `_notify_gatt(self) -> None`

## Functions

### `esp32_serial_ports() -> List[str]`

Serial ports that plausibly host a thoth_csi ESP32 — Linux glob
first (native USB-JTAG enumerates as ttyACM), else pyserial
enumeration filtered to known USB vendor IDs.

### `esp32_write_line(port: str, line: str, baud: int = 921600, timeout_s: float = 0.5) -> None`

Write one console line to a thoth_csi board (``wifi=``,
``name=``, …). USB-JTAG ignores baud; the CH343 console runs at the
firmware's 921600.

### `host_wifi_credentials() -> Dict[str, Optional[str]]`

The host's own active Wi-Fi credentials — the default an ESP32
should provision with ("board uses the host's network"). nmcli on
Linux hosts, netsh on Windows; returns ``{}`` when the host is not
on Wi-Fi or the stored PSK isn't readable.
