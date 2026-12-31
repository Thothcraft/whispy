# `device_provider.dart`

<small>`providers/device_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/device_provider.dart)</small>

## class `DeviceProvider extends ChangeNotifier implements IDeviceServiceSubsciption`

### `markDisconnectIntentional(String deviceId)`

### `_onSyncHealthEvaluation(SyncHealthEvaluation evaluation)`

Mirrors every watchdog evaluation into the wedge monitor's Needs
attention row and rebuilds listeners when the stall state flips.

### `_detachAccountOwnedDeviceBindings()`

### `clearUserData()`

Invalidates in-flight connect, firmware, and auto-sync work. The BLE link
is hardware and is not torn down; WAL attach, coordinator wake, and other
account publication from the retired generation must not land.

### `_handlePairingLost()`

### `_showPairingLostDialog(int generation)`

### `present()`

### `setProviders(CaptureProvider provider, LocalRecordingsProvider recordingsProvider)`

Called from the proxy provider on every CaptureProvider notify (each
transcript segment). The references only change when the providers are
recreated; notifying otherwise rebuilds every device listener per segment.

### `bindProviders(CaptureProvider provider, LocalRecordingsProvider recordingsProvider)`

Silent reference wiring for setup paths (e.g. quick actions): the device
read models do not derive from these dependencies, so re-binding them by
reference emits no device-state notifications.

### `setConnectedDevice(BtDevice? device)`

### `_markDevicePaired(String deviceId, int generation)`

### `_persistPairedDevice()`

Publishes the paired device to preferences unless a readoption armed a
pairing constraint and the persisted pairing has since moved on: the
armed publication belongs to the probe-time pairing, and writing here
would silently overwrite the newer choice (an input picker's selection).

### `findDevice()`

Hardware find-device LED. Not account publication; left unfenced.

### `_runFindDevice(BtDevice device)`

### `_defaultFindDeviceRunner(BtDevice device)`

### `_bleDisconnectDevice(BtDevice btDevice)`

### `_retrieveBatteryLevel(String deviceId)`

### `initiateBleBatteryListener()`

### `_presentFullyChargedNotification(String deviceId)`

### `_resetBatteryState()`

### `resetBatteryThrottlingForTesting()`

### `_startDiscoveryScanning()`

### `stopDiscoveryScanning()`

### `_runDiscoveryScan()`

### `scanAndConnectToDevice()`

### `updateConnectingStatus(bool value)`

### `setIsConnected(bool value)`

### `dispose()`

### `_notifyCaptureLinkLost(String? deviceId)`

### `_trackDeviceDisconnected(String? deviceId, int generation)`

Emits the enriched Device Disconnected analytics event with the reason
native persisted for this disconnect. Both platforms persist the event
before notifying Dart, so the freshest history entry is the one that
triggered this callback; diagnostics are best-effort and degrade to
`unknown` when the read fails (non-BLE devices, early teardown).

### `_onDeviceConnected(BtDevice device, int generation)`

### `_isFirmwareVersionSupported(String? version)`

Check firmware version to determine multi-file sync support.
Firmware >= 3.0.17 supports the new LittleFS multi-file protocol.

### `_checkAndStartAutoSync(BtDevice device, int generation)`

### `refreshRingStorageStatus()`

Refresh the on-device ring-buffer storage snapshot for the storage-usage
indicator. No-op on firmware < 3.0.20 (the ring protocol isn't served) or
when there's no active connection. Safe to call from UI (e.g. on page open).

### `_coherentRingStatus(RingStatus? status, RingInfo? info)`

### `_ensureCompanionAssociation(BtDevice device, int generation)`

### `_checkFirmwareUpdates(int generation)`

### `_isCurrentFirmwareCheckSession(FirmwareUpdateCheckSession session)`

### `_isCurrentDeviceSession(FirmwareUpdateCheckSession session)`

### `setOnFirmwareUpdatePage(bool value)`

### `showFirmwareUpdateDialog(BuildContext context)`

### `_resetOfflineStorageCapability()`

### `_readOfflineStorageCapability(String deviceId)`

### `refreshOfflineStorageCapability()`

### `readoptServiceLink(String deviceId)`

Readopts a service link native already holds while the mirror shows the
persisted pairing disconnected. The reconciler authorizes this at probe
time — and arms the pairing constraint before the link forms — so every
admission for this device revalidates the persisted pairing at admission
and through the publication continuation.

### `armReadoptPairConstraint(String deviceId)`

Arms the readoption pairing constraint for [deviceId] before the link
starts forming: whichever connected event queues the admission — the
transport's own event or the reconciler's — it must still match the
persisted pairing when it and its continuation run.

### `onDeviceConnectionStateChanged(String deviceId, DeviceConnectionState state)`

### `onDevices(List<BtDevice> devices)`

### `onStatusChanged(DeviceServiceStatus status)`

### `prepareDFU()`

### `resetFirmwareUpdateState()`

### `setFirmwareUpdateInProgress(bool inProgress)`
