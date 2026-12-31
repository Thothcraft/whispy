# `api_edge_throttle_telemetry.dart`

<small>`backend/http/api_edge_throttle_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api_edge_throttle_telemetry.dart)</small>

## class `ApiEdgeThrottleTelemetry`

Bounded, process-local telemetry. Templates come only from this allowlist;
unknown paths collapse to /other rather than guessing which segments are IDs.

### `endpointTemplate(Uri uri)`

### `observe(http.BaseRequest request, http.BaseResponse response)`
