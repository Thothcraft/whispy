# `limitless_clock_drift.dart`

<small>`services/devices/connectors/limitless_clock_drift.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/limitless_clock_drift.dart)</small>

## class `LimitlessClockDrift`

Type-8 pendant clock parse + flash-page timestamp correction for #5734.

Pure helpers so the wire parser and correction math can be unit-tested
without a BLE stack. The Limitless RTC can diverge from phone wall clock
while offline; flash pages keep the RTC they were written under. Measuring
pendant−phone *before* SetCurrentTime lets batch WAL filenames overlap
real-time conversations so backend merge (`get_closest_conversation_to_timestamps`)
dedupes instead of creating a second conversation.

### `isUsableDeviceTimestamp(int? timestampMs)`

### `extractType8PendantEpochMs(List<int> data)`

Parses Type-8 pendant clock (epoch ms) from a BLE notification or payload.

Accepted shapes (#5734 / observed firmware):
- BLE wrapper f4 payload → f8 inner → f6 EPOCH_MS (varint)
- f8 → f6 length-delimited → f1 EPOCH_MS (SetCurrentTime mirror)
- f1=8 (message type) with sibling f6 EPOCH_MS

Returns null for mode-only Type-8 (f8 with f1/f2 flags, no clock),
unterminated varints, or epochs below [minValidEpochMs].

### `_findType8Epoch(List<int> data)`

### `_extractEpochFromType8Inner(List<int> inner)`

### `_extractField1Varint(List<int> data)`

### `static(int?, int) _decodeVarint(List<int> data, int startPos)`

Returns `(value, nextPos)` or `(null, startPos)` for unterminated/overlong.
