# `whispy.whispy.beacons`

<small>`whispy/whispy/beacons.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/beacons.py)</small>

BLE advertisement → beacon decoding shared by radio-scan sensors.

Both the host scanner (``whispy-sensor-radio`` via bleak) and the ESP32
firmware scan extension (``whispy-sensor-csi`` ``BLE_DATA`` lines) feed
``ble_scan`` payloads through :func:`decode_beacon`. When an advertisement
carries a recognised beacon record the decoded fields are attached to the
sample so consumers get structured beacon data instead of raw hex.

Recognised kinds:

- ``ibeacon``      — Apple/iBeacon mfg 0x004C, type 0x02 len 0x15.
- ``altbeacon``    — any company id, AD type 0xBEAC.
- ``eddystone_*``  — Google 0xFEAA service data (uid/url/tlm/eid).
- ``thoth_identity`` — fleet's owner tag: mfg 0xFFFF + ``th:<owner>``.

**`APPLE_COMPANY`** = `'004c'`

**`EDDYSTONE_SERVICE`** = `'feaa'`

**`THOTH_COMPANY`** = `'ffff'`

**`_EST_PREFIXES`** = `['http://www.', 'https://www.', 'http://', 'https://']`

**`_EST_SUFFIXES`** = `{0: '.com/', 1: '.org/', 2: '.edu/', 3: '.net/', 4: '.info/', 5: '.biz/', 6: '.gov/', 7: '.com', 8: '.org', 9: '.edu', 1`


## Functions

### `decode_beacon(payload: Mapping[str, Any]) -> Optional[Dict[str, Any]]`

Decode a ``ble_scan`` payload into a beacon record, or ``None``.

Reads ``mfg`` (``<company_hex><payload_hex>`` — the whispy compact
form), ``service_data`` (``{uuid: hex}``) and ``service_uuids``.

## Internal functions

### `_hex_bytes(value: Any) -> Optional[bytes]`

### `_decode_mfg(company: int, data: bytes) -> Optional[Dict[str, Any]]`

### `_decode_eddystone(data: bytes) -> Optional[Dict[str, Any]]`

### `_eddystone_url(raw: bytes) -> str`
