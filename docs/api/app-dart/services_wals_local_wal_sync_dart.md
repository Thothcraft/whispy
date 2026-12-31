# `local_wal_sync.dart`

<small>`services/wals/local_wal_sync.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/local_wal_sync.dart)</small>

## class `LocalWalSyncImpl with WidgetsBindingObserver implements LocalWalSync`

### `configureDeviceAudio(BleAudioCodec codec, String deviceId, BtDevice device)`

### `intakeNativeRecordings()`

### `checkpointWatchAudio()`

A minute recovery receipt can arrive before the normal flush timer. Seal
its live tail first, keeping the active session identity and capture route.

### `_enqueueBuffer(()`

### `_runNativeIntake()`

### `unawaited(intakeNativeRecordings().then((_)`

### `_wals(List<Wal> value)`

### `setActiveRecordingSessionId(String? recordingSessionId)`

### `prepareConversationStamp(String? recordingSessionId)`

Recording id captured before a flush. [stampConversationId] keeps its
original signature so session spies do not have to learn a new argument.

### `_walAdmittedAtLoad(Wal wal)`

Load admission for a disk record: it belongs to this session when it
predates owner stamping (null — pre-upgrade data), was marked shared
('legacy'), or was created by the current account.

### `_admitLoadedWals(List<Wal> loaded)`

Partitions a freshly-loaded disk index into current-session records and
foreign-owner records. Both buckets remain in the shared durable index.
Load preserves pending capture rows alongside the published/parked inventories.

### `_notifyUpdated(int generation)`

### `clearUserData()`

### `cancelSync()`

### `start()`

### `_logTickFailure(String tick, Future<void> work) => work.catchError((Object e)`

Timer ticks have no caller: a failed index save (e.g. disk full) keeps its rows for the next tick, never uncaught.

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_drainPendantTail(generation, retainUnconfirmed: stopTailDrainEnabled).catchError((e)`

### `_drainPhoneTail(generation).catchError((e)`

### `_reportStaleWalsWhenReady(int generation)`

### `loadForOnDeviceWorker()`

Headless transcription loads custody without starting cloud-audio timers or migrations.

### `_initializeWals() => _initializationInFlight ??= _initializeWalsOnce().whenComplete(()`

### `_initializeWalsOnce()`

### `stop()`

### `_cancelStopRetry()`

### `_retryStoppedLedger(int generation, int startEpoch)`

### `setDeviceInfo(String? deviceId, String? deviceModel)`

### `setSessionGeolocation(Geolocation? geolocation)`

### `_chunk(int generation)`

### `_removeFrameIndices(List<int> indices)`

### `_localFileExistsByName(String fileName)`

### `_flush(int generation)`

### `_reportDurableBatchWal(Wal wal, int generation)`

### `_reportDurableLiveWal(Wal wal, int generation)`

### `_maybeAdvanceCustody(String deviceId, int epoch, int? proofRingId)`

### `_evaluateRetentionPressure()`

Surfaces the bounded-retention pressure once per cap-engagement event.
Pending (unsynced) copies are never evicted and admission is not refused
for count; only the disk reserve refuses new audio.

Synced WALs are excluded because their lifecycle is governed by the
user's local-storage preference; this policy specifically bounds audio
retained because the backend has not acknowledged it.

### `_freeDiskBytes()`

### `_consumeAdmission(int bytes)`

### `_walFileLength(Wal wal)`

### `_removeExpiredSyncedCopies()`

### `deleteWal(Wal wal)`

### `getMissingWals()`

### `getSessionUnsyncedWals(int sessionStartSeconds)`

Returns unsynced WALs whose timerStart falls within [sessionStartSeconds, now].
Used by the live capture screen to show inline audio safety indicators.

### `getSessionWals(int sessionStartSeconds)`

All disk WALs of the session window — synced ones included — so callers
can render a pending/total backlog count that drains as uploads finish.
Same window and storage scope as [getSessionUnsyncedWals].

### `markWalSyncedAndPersist(Wal wal)`

Mark a WAL as synced and persist the change to disk.

### `finalizeCurrentSession()`

Force-drain all in-flight frames (including the tail buffer that _chunk() normally
keeps in memory) and flush everything to disk. Call this when a capture session ends
to ensure no audio is lost in memory.

### `stampConversationId(int sessionStartSeconds, String conversationId)`

Stamp all session WALs with the given conversationId and persist to disk.
This makes WAL→conversation linkage survive app kill.

A WAL created for the recording passed to [prepareConversationStamp] is
stamped even when its backdated [Wal.timerStart] is earlier than
[sessionStartSeconds]. A WAL that already belongs to a different recording
is left alone, so a session roll during the flush cannot attach the next
recording to this conversation.

### `getOrphanedWals()`

Returns WALs that have a conversationId but haven't been synced yet.
Used for startup recovery after app kill.

### `persistRetryMetadata(Wal wal)`

Persist retry metadata (retryCount, lastRetryAt) for a WAL after failed sync attempts.

### `resetExhaustedAutoRetries()`

Re-arm recordings that spent their transient retry budget when the
network returns. Permanent audio/lookback failures use terminal statuses
and are intentionally untouched.

### `_keepForTranscriptRepair(Wal wal)`

### `getInFlightSeconds()`

Returns the approximate duration (in seconds) of UNSYNCED audio frames
still in memory. Frames already delivered via WebSocket are excluded so
the "Audio Saved Locally" indicator only appears when data is at risk.

### `persistOnDeviceConversation(Wal wal, Map<String, dynamic> conversation, int generation)`

Commit result before publishing it; stale-account work cannot rewrite the index.

### `getAllWals()`

### `deleteAllSyncedWals()`

### `deleteAllPendingWals()`

### `deleteAllCorruptedWals()`

### `_countPendantBuffered() >= _maxPendantBufferedFrames))`

### `_packetCounterOf(WalFrame frame)`

### `_fragmentIndexOf(WalFrame frame)`

### `markFrameSynced(FrameSyncKey key)`

### `_clearRecoveryMarkers(List<Wal> accepted, int generation)`

### `reportUploadProgress()`

### `_retireOutsideRecoveryWindow(List<Wal> rejectedBatch)`

Retires the recordings a `backfill_lookback_exceeded` rejection proves the
server will never accept, and only those.

The backend decides the lookback from the OLDEST capture in the upload
(`classify_sync_lane` measures `now - oldest_capture_at`), so a rejection
only proves that one recording is outside the window — a batch mixes ages,
and retiring all of it would strand recordings the server would still take.
Everything captured no later than the proven-too-old one is necessarily
outside the window as well, so the whole tail retires in one pass instead
of costing another doomed upload per recording. The rest of the batch stays
`miss` and re-forms into a batch without the poison on the next drain.

### `_localFileExists(Wal wal)`

### `reconcileUploadedWals()`

Resolve WALs sitting in [WalStatus.uploaded] by polling their server job
— out of the upload critical path. Returns the new/updated conversation
ids from jobs that reached a terminal state this pass so the caller can
surface them to the UI.

Idempotent and safe to run repeatedly and concurrently with an upload:
it only touches `uploaded` WALs, and the upload loop only ever touches
`miss` WALs, so the two never contend for the same recording. WALs are
grouped by their shared `jobId` (batched upload → one job : N WALs).
