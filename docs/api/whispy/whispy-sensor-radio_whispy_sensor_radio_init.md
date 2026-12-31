# `whispy-sensor-radio.whispy_sensor_radio`

<small>`whispy-sensor-radio/whispy_sensor_radio/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-radio/whispy_sensor_radio/__init__.py)</small>

Host radio-environment scanner — Wi-Fi + BLE as seen by the node itself.

Pairs with the ESP32-C6 firmware scan extension: while the ESP32 reports
``WIFI_DATA``/``BLE_DATA`` lines over serial, this adapter lets the *host*
(the Pi or laptop it is attached to) contribute its own radios as another
RSSI vantage point, so the deployment has multilateration-grade coverage.

Payload schema matches the firmware lines exactly:

- ``wifi_scan``  ``{mac, kind:"ap", rssi, channel, ssid, freq_mhz}``
- ``ble_scan``   ``{addr, addr_type, rssi, tx_power, name, mfg}``
- ``self``       ``{role:"host", mac, name:"<hostname>", owner}``

Discovery:
- Wi-Fi — Windows: ``netsh wlan show networks mode=bssid``.
  Linux: ``iw dev <if> scan`` (needs CAP_NET_ADMIN/root; grant the
  thoth-node unit ``AmbientCapabilities=CAP_NET_ADMIN``), fallback to
  ``wpa_cli -i <if> scan_results`` and ``nmcli dev wifi list``.
- BLE — ``bleak`` (BlueZ on Linux, WinRT on Windows). If bleak is not
  installed the adapter still serves Wi-Fi; BLE samples just never appear.

**`_IS_WIN`** = `platform.system() == 'Windows'`


## class `_RadioHandle(SensorHandle)` *(internal)*

Polls host Wi-Fi periodically and BLE in duty-cycled windows.

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None)`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_sample(self, ptype: str, data: Dict[str, Any]) -> SensorSample`

## class `RadioSensorAdapter(SensorAdapter)`

Discovers one radio_env sensor when the host has a Wi-Fi or BLE radio.

### `metadata(self) -> Dict[str, Any]`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> SensorHandle`

## Functions

### `wifi_scan() -> List[Dict[str, Any]]`

Scan host Wi-Fi for APs. Returns [] when no radio/no permission.

### `host_mac() -> Optional[str]`

WLAN adapter MAC (station identity for self/localization keys).

### `ble_scan(seconds: float) -> List[Dict[str, Any]]`

Run one BLE discovery window; returns advertiser list.

Empty list when bleak is missing, no adapter exists, or nothing was
heard in the window.

## Internal functions

### `_run(cmd: List[str], timeout: float = 15.0) -> Optional[str]`

### `_wifi_scan_windows() -> List[Dict[str, Any]]`

netsh wlan show networks mode=bssid -> AP list.

### `_wifi_ifaces_linux() -> List[str]`

### `_chan_from_freq(freq_mhz: int) -> Optional[int]`

### `_parse_iw_dump(text: str) -> List[Dict[str, Any]]`

Parse 'iw ... scan dump' output.

### `_wifi_scan_linux(iface: str) -> List[Dict[str, Any]]`

### `_bleak()`
