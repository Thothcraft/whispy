# `integrations.dart`

<small>`backend/http/api/integrations.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/integrations.dart)</small>

## class `IntegrationResponse`

Response model for integration

## Functions

### `getIntegration(String appKey)`

Get integration connection status

### `saveIntegration(String appKey, Map<String, dynamic> details)`

Save integration connection details

### `deleteIntegration(String appKey)`

Delete integration connection

### `getIntegrationOAuthUrl(String appKey)`

Get OAuth URL for an integration

### `syncAppleHealthData(Map<String, dynamic> healthData)`

Sync Apple Health data to backend
This sends health data collected from HealthKit to the server
