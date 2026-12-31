# `native_batch_geolocation.dart`

<small>`services/capture/native_batch_geolocation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/native_batch_geolocation.dart)</small>

## class `NativeBatchGeolocationPreferenceFence`

Serializes the shared native phone-batch location preference and fences
writes by session. A delayed location result from session A can therefore
never repopulate the preference after session B has cleared it.

### `invalidateSession()`

### `writeIfCurrent(int generation, Geolocation? geolocation)`

## Functions

### `readNativeBatchGeolocation(String audioPath)`

Reads the private start-location snapshot copied by the native phone-batch
writer when it opens the corresponding audio file. Missing, oversized, or
malformed sidecars fail soft so recording discovery and upload still work.
