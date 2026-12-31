# `server.endpoints.device_endpoints`

<small>`server/endpoints/device_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/device_endpoints.py)</small>

Device Management Endpoints

This module provides endpoints for device registration, status updates, and management.
It handles the communication between Thoth devices and the Brain server.

**`DEVICE_ONLINE_TIMEOUT_SECONDS`** = `max(30, int(os.getenv('DEVICE_ONLINE_TIMEOUT_SECONDS', '90')))`

**`PAIRING_CODE_ALPHABET`** = `'23456789ABCDEFGHJKLMNPQRSTUVWXYZ'`

**`PAIRING_TTL_MINUTES`** = `max(2, min(30, int(os.getenv('DEVICE_PAIRING_TTL_MINUTES', '10'))))`

**`MINUTE_DIR_RE`** = `re.compile('^\\d{8}_\\d{4}$')`

**`MINUTE_FILE_RE`** = `re.compile('^\\d{8}_\\d{4}_.+')`

**`MINUTE_PATH_RE`** = `re.compile('(^|/)\\d{8}_\\d{4}(/|_|$)')`

**`CAPTURE_SENSOR_KEYS`** = `('usb_camera', 'dreamhat_radar', 'esp32_csi', 'sense_hat')`

**`DEFAULT_CAPTURE_SETTINGS`** = `{'labels': [], 'sensors': {'usb_camera': True, 'dreamhat_radar': True, 'esp32_csi': True, 'sense_hat': True}, 'chunk_sec`

**`UPLOAD_STATES`** = `('queued', 'preparing', 'uploading', 'finalizing', 'completed', 'failed')`

**`UPLOAD_TRANSITIONS`** = `{'queued': {'preparing', 'failed'}, 'preparing': {'uploading', 'finalizing', 'failed'}, 'uploading': {'uploading', 'fina`

**`REGISTRATION_RATE_LIMIT`** = `{'max_attempts': 60, 'window_seconds': 60}`

**`_FEATURE_ENTITLEMENTS`** = `{'data_export': 'download_data', 'academy': 'labs', 'assistant': 'labs', 'ai_models': 'custom_models'}`


## class `DeviceRegistrationError(Exception)`

Custom exception for device registration errors.

## Functions

### `validate_ip_address(ip_str: str) -> bool`

Validate an IP address string.

### `get_client_ip(request: Request) -> str`

Get the client's IP address from the request.

### `async start_device_pairing(request: DevicePairingStartRequest, db: Session = Depends(get_db), authorization: Optional[str] = Header(None), _rate = Depends(rate_limit('pairing', 20, 60))) -> Dict[str, Any]`

`@router.post('/pairing/start', response_model=Dict[str, Any])`

Create a short-lived code that can be claimed from thothHUB.

### `async device_pairing_status(pairing_secret: Optional[str] = Header(None, alias='X-Pairing-Secret'), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/pairing/status', response_model=Dict[str, Any])`

Let only the initiating device exchange its secret for a device JWT.

### `async claim_device_pairing(request: DevicePairingClaimRequest, _rate = Depends(rate_limit('pairing', 20, 60)), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/pairing/claim', response_model=Dict[str, Any])`

Bind the physical device represented by a one-time code to this user.

### `async register_device(request: DeviceRegisterRequest, db: Session = Depends(get_db), user_agent: str = Header(None), request_obj: Request = None, authorization: Optional[str] = Header(None)) -> Dict[str, Any]`

`@router.post('/register', response_model=DeviceResponse)`

Register a new device for the authenticated user.

This endpoint allows devices to register with the system. If the device already exists,
its information will be updated. The device will be marked as online upon registration.
After successful registration, it will attempt to fetch the list of files from the device.

Authentication is required for device registration.

### `async list_pending_devices(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/pending')`

List devices awaiting approval for the authenticated user.

### `async approve_device(device_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_id}/approve')`

Approve a pending device so it shows in the main device list.

### `async device_offline(device_id: str, authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_id}/offline')`

Device calls this on graceful shutdown or uninstall to immediately mark itself offline.

No strong auth required — the device already has its own device_id as identity.
An invalid token just means we skip user-id validation.

### `async ack_deployment(device_id: str, deployment_id: str, status: str = 'delivered', payload: Dict[str, Any] = Body(default={}), authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_id}/deployment/{deployment_id}/ack')`

Device calls this after receiving a deployment.

No user auth required — the device uses its own device_id as identity.
Supports 'delivered', 'declined', and 'pending_confirmation' statuses.

### `async reject_device(device_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_id}/reject')`

Reject (delete) a pending device registration.

### `async list_user_devices(current_user: User = Depends(get_current_user), db: Session = Depends(get_db), include_offline: bool = False) -> Dict[str, Any]`

`@router.get('/list')`

List all registered devices for the authenticated user.

Args:
    current_user: The authenticated user
    db: Database session
    include_offline: Whether to include offline devices in the results
    
Returns:
    Dict containing devices array, count, and success status
    
Raises:
    HTTPException: 500 if there's an error retrieving the device list

### `async update_device_identity(device_id: str, payload: Dict[str, Any] = Body(default={}), authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/{device_id}', response_model=Dict[str, Any], include_in_schema=False)` `@router.put('/{device_id}/identity', response_model=Dict[str, Any])`

Persist the user-editable device identifier/name.

The hardware UUID remains stable so existing files, tokens, and capture
relationships do not break when a researcher changes the visible ID.

### `async update_device_status(device_id: str, request: DeviceStatusRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db), request_obj: Request = None) -> StandardResponse`

`@router.put('/{device_id}/status')`

Update the status of a specific device.

This endpoint allows updating various status fields of a device, such as
battery level, WiFi status, and collection status.

Args:
    device_id: The unique device identifier (UUID)
    request: Status update data
    current_user: Authenticated user
    db: Database session
    request_obj: The incoming request object
    
Returns:
    StandardResponse: Update confirmation
    
Raises:
    HTTPException: 404 if device not found, 500 on server error

### `async delete_all_devices(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/all', response_model=StandardResponse)`

Delete all devices for the current user.

This endpoint removes all registered devices and their associated files
from the database for the authenticated user.

### `async delete_device(device_id: str, mode: str = 'detach', confirmation: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{device_id}', response_model=StandardResponse)`

Delete a device and all its associated data.

Purpose: Remove a device registration and clean up all related data

Args:
    device_id: The unique device identifier (UUID)
    
Returns:
    StandardResponse: Deletion confirmation

### `async sync_device_files(device_uuid: str, data_path: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/sync-files', response_model=StandardResponse)`

Manually sync files from device data directory.

This endpoint scans the device's data directory and updates the file registry.
If no data_path is provided, it defaults to 'thoth/data'.

Args:
    device_uuid: The unique device identifier
    data_path: Optional custom path to scan (defaults to thoth/data)
    current_user: Authenticated user
    db: Database session
    
Returns:
    StandardResponse: Sync result with file count

### `async scan_local_files(data_path: Optional[str] = None, current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/scan-files', response_model=Dict[str, Any])`

Scan local data directory for files without requiring a device.

This endpoint scans the data directory and returns file information.
Useful for testing and general file discovery.

Args:
    data_path: Optional custom path to scan (defaults to thoth/data)
    current_user: Authenticated user
    
Returns:
    Dict with file information

### `async device_heartbeat(request: DeviceHeartbeatRequest, authorization: Optional[str] = Header(None), db: Session = Depends(get_db), request_obj: Request = None) -> Dict[str, Any]`

`@router.post('/heartbeat', response_model=StandardResponse)`

Receive heartbeat from a Thoth device.

This endpoint allows devices to send periodic heartbeats to indicate they are online.
The device's online status and last_seen timestamp are updated in the database.

Args:
    request: Heartbeat data including device_id and optional status updates
    authorization: Device authentication token
    db: Database session
    request_obj: The incoming request object
    
Returns:
    StandardResponse: Heartbeat confirmation
    
Raises:
    HTTPException: 401 if not authenticated, 404 if device not found, 500 on server error

### `async create_device_command(device_uuid: str, payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/commands', response_model=Dict[str, Any])`

Queue a collection command for an owned Thoth device.

### `async acknowledge_device_command(device_uuid: str, command_id: int, payload: Dict[str, Any] = Body(default={}), authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/commands/{command_id}/ack', response_model=Dict[str, Any])`

Acknowledge a command using the device's owner token.

### `async upsert_live_capture_chunk(device_uuid: str, payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/live-chunks', response_model=Dict[str, Any])`

Store one current-minute chunk without rewriting device or file rows.

### `async get_account_live_capture_chunks(after: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/live-seconds', response_model=Dict[str, Any])` `@router.get('/live-chunks', response_model=Dict[str, Any])`

Return changed live chunks for all of the account's devices in one query.

### `async get_live_capture_chunks(device_uuid: str, after: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{device_uuid}/live-seconds', response_model=Dict[str, Any])` `@router.get('/{device_uuid}/live-chunks', response_model=Dict[str, Any])`

Return current-minute chunks, optionally only rows newer than a cursor.

### `async get_device_capture_settings(device_uuid: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{device_uuid}/capture-settings', response_model=Dict[str, Any])`

### `async update_device_capture_settings(device_uuid: str, payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/{device_uuid}/capture-settings', response_model=Dict[str, Any])`

### `async update_device_capture_labels(device_uuid: str, minute: str, payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.patch('/{device_uuid}/captures/{minute}/labels', response_model=Dict[str, Any])`

Update a minute's labels and queue the same atomic change on its device.

### `async create_device_calibration(device_uuid: str, payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/calibrations', response_model=Dict[str, Any])`

### `async record_calibration_region(device_uuid: str, run_id: str, region: str, payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/calibrations/{run_id}/regions/{region}/start', response_model=Dict[str, Any])`

### `async get_device_calibration(device_uuid: str, run_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{device_uuid}/calibrations/{run_id}', response_model=Dict[str, Any])`

### `async commit_device_calibration(device_uuid: str, run_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/calibrations/{run_id}/commit', response_model=Dict[str, Any])`

### `async get_device_files(device_uuid: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{device_uuid}/files', response_model=Dict[str, Any])`

Get all files for a specific device.

Returns files from the DeviceFile table which tracks files on the device.
Files are marked as on_device=True when on the device, on_cloud=True when uploaded.

### `async request_capture_upload(device_uuid: str, minute: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/captures/{minute}/request-upload', response_model=Dict[str, Any])`

Request the complete minute from its owning Thoth device.

### `async report_capture_upload_progress(device_uuid: str, minute: str, payload: Dict[str, Any] = Body(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{device_uuid}/captures/{minute}/upload-progress', response_model=Dict[str, Any])`

Persist device-reported minute transfer progress in capture metadata.

### `async request_file_upload(device_file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/file/{device_file_id}/request-upload')`

Request a file to be uploaded from device to cloud.

Sets upload_requested=True on the DeviceFile record.
The device will see this in its next registration response and upload the file.

### `async update_file_type(device_file_id: int, file_type: str = Body(..., embed=True), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.patch('/file/{device_file_id}/type')`

Manually update the type of a device file.

Allowed types: image, video, audio, sensor, timelapse, other

### `async delete_device_file(device_uuid: str, file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{device_uuid}/files/{file_id}', response_model=Dict[str, Any])`

Delete a specific file from a device's file registry.

This removes the file record from the database. It does not delete
the actual file from the device.

Args:
    device_uuid: The unique device identifier
    file_id: The device file ID to delete
    current_user: Authenticated user
    db: Database session
    
Returns:
    Dict with deletion confirmation

## Internal functions

### `_pairing_hash(value: str) -> str`

### `_normalized_device_uuid(value: str) -> str`

### `_transfer_device_ownership(db: Session, device: Device, user_id: int) -> None`

Move a physically re-paired device without exposing its old account state.

### `_expire_stale_devices(db: Session, user_id: Optional[int] = None) -> int`

Make persisted device state agree with the heartbeat freshness contract.

### `_record_upload_state(record: DeviceFile, state: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

### `_product_plan(user: Union[User, Any]) -> str`

Resolve product access from verified billing state, never admin role.

### `_plan_subject(db: Session, user: Union[User, Any]) -> Union[User, Any]`

Return the persisted ``User`` row for plan/limit checks.

``get_user_from_token`` yields a JWT-only ``TokenUser`` that carries no
``plan`` claim, so ``_product_plan`` would report every caller as ``free``
and cap them at a single device. Re-load the row so the limit reflects the
account's actual plan. Falls back to the given object if it cannot resolve.

### `_require_feature(user: Union[User, Any], feature: str) -> None`

Gate a legacy feature flag through the centralized entitlements.

Features not present in ``_FEATURE_ENTITLEMENTS`` are core sensing
capabilities available on every plan, including Free.

### `_portal_upload_allowed_for_device(device: Device) -> bool`

Return whether the device allows portal-initiated uploads.

### `_is_minute_dir(path: Path) -> bool`

### `_is_minute_file_name(filename: str) -> bool`

### `_device_hardware_info(device: Device) -> Dict[str, Any]`

### `_normalize_capture_settings(value: Optional[Dict[str, Any]]) -> Dict[str, Any]`

### `_capture_settings_sort_key(value: Dict[str, Any]) -> tuple[int, str]`

### `_reconcile_capture_settings(current: Dict[str, Any], incoming: Dict[str, Any]) -> Dict[str, Any]`

Select the latest revision so offline device edits cannot be lost.

### `_capture_settings_for_device(device: Device) -> Dict[str, Any]`

### `_set_capture_settings_for_device(device: Device, updates: Dict[str, Any], db: Session, *, increment_revision: bool = True) -> Dict[str, Any]`

### `_scan_device_files(device_uuid: str, data_path: str = None, require_metadata: bool = False) -> List[Dict[str, Any]]`

Scan device data directory for files and return file information.

Uses content-based file type detection (extension + first-line analysis)
instead of filename prefix conventions. Files are identified by:
1. File extension
2. First-line/header content analysis for CSV files
3. Content structure analysis for JSON files

Args:
    device_uuid: Device UUID for identification
    data_path: Path to scan (defaults to thoth/data if None)
    require_metadata: If True, only return files with valid .meta.json

Returns:
    List of file information dictionaries with detected types

### `_auto_sync_device_files(device_id: int, user_id: int, device_uuid: str, db: Session, data_path: str = None)`

Automatically sync files from device data directory.

Args:
    device_id: Internal device ID
    user_id: User ID who owns the device
    device_uuid: Device UUID string
    db: Database session
    data_path: Path to scan (defaults to thoth/data if None)

### `_get_pending_uploads(device_id: int, db: Session) -> list`

Get list of files that have been requested for upload to cloud.

Returns list of filenames that need to be uploaded.

### `_get_pending_deployments(device_uuid: str, db: Session) -> list`

Return pending model deployments for a device (payload without model_data for size).

### `_get_file_type_from_extension(filename: str) -> str`

Determine file type based on extension.

Returns one of: image, video, audio, sensor, timelapse, other

### `_store_device_files(device_id: int, user_id: int, device_uuid: str, files: list, db: Session, *, commit: bool = True)`

Store file list pushed from device into database.

Args:
    device_id: Internal device ID (primary key)
    user_id: User ID who owns the device
    device_uuid: Device UUID string
    files: List of file info dicts from the device
    db: Database session

### `_apply_inventory_snapshot(device: Device, user_id: int, request: DeviceHeartbeatRequest, db: Session) -> bool`

Atomically reconcile a complete, monotonically revisioned device inventory.

### `_owned_device(device_uuid: str, user: User, db: Session) -> Device`
