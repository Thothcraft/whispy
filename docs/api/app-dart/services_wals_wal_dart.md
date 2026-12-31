# `wal.dart`

<small>`services/wals/wal.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal.dart)</small>

## enum `WalStatus`

Sync lifecycle of a recording.

- [inProgress] — still being written (audio is live).
- [miss]       — finalized locally, not yet uploaded (or reverted to retry).
- [uploaded]   — audio safely received by the server (HTTP 202); the server
job is processing. NOT yet confirmed and NOT deletable —
the local file is retained until [synced]. A reconciler
resolves the job_id to [synced] / [miss] / [corrupted].
- [synced]     — server job confirmed success; conversation created. Safe to clean up.
- [corrupted]  — the underlying local file is missing/unreadable.
- [outsideRecoveryWindow] — the server permanently refused this recording
because it is older than the automatic-recovery window
(HTTP 422 `backfill_lookback_exceeded`). The local file is
intact, but re-uploading it can never succeed, so it is
terminal for sync rather than pending work.
- [unsupportedAudio] — the server accepted the bytes and its job then failed
on the audio itself (`sync_invalid_audio` / `stt_invalid_input`).
The same bytes produce the same verdict every time, so like
[outsideRecoveryWindow] this is terminal rather than pending.
The local file is kept; only deletion is offered.
- [uploadRejected] — an upload request was refused (HTTP 400/413, or a
historical 403). Retained without user attention; automatic
uploads retry daily for seven days, then count as reported.
Invalid capture clocks continue weekly until accepted.

## enum `WalStorage`

## enum `SyncMethod`

## class `WalUploadRejection`

Bounded reasons an upload was refused, persisted so the row can say which
refusal it was instead of a bare "Failed". Tokens, never server prose.

## enum `WalSyncDisplayState`

User-facing sync state for a single recording, derived from [Wal.status],
[Wal.isSyncing] and [Wal.retryCount]. This is what the sync UI renders so a
recording is never shown as an indistinct row — every state is explicit.

- [syncing]    — actively uploading right now
- [uploaded]   — uploaded; processing on Omi's servers (will finish in the background)
- [synced]     — safely backed up to the cloud
- [waiting]    — recorded, never attempted yet (will sync automatically)
- [retrying]   — a sync attempt failed; will be retried automatically
- [failed]     — auto-retries exhausted; needs a manual retry
- [corrupted]  — the underlying file is missing/unreadable
- [outsideRecoveryWindow] — too old for the server to accept; retrying
cannot help, so the row explains that instead of offering
a Retry the user would spend forever
- [unsupportedAudio] — the server could not read the audio; re-uploading the
same bytes cannot change that, so the row offers deletion
rather than a Retry that is guaranteed to fail

## enum `WalCaptureTimeClass`

## class `WalStats`

### `_formatBytes(int bytes)`

## class `Wal`

### `_viewChanged()`

### `_changed()`

### `timerStart(int value)`

### `codec(BleAudioCodec value)`

### `channel(int value)`

### `sampleRate(int value)`

### `seconds(int value)`

### `device(String value)`

### `deviceModel(String? value)`

### `status(WalStatus value)`

### `storage(WalStorage value)`

### `onDeviceOnly(bool value)`

### `holdForUser(bool value)`

### `deviceType(DeviceType? value)`

### `onDeviceConversation(Map<String, dynamic>? value)`

### `onDevicePreparedUpload(Map<String, dynamic>? value)`

### `onDeviceUploadFailure(String? value)`

### `capturedOnDeviceOnly(bool? value)`

### `repairLegacyImportedCustody()`

Imported device storage was never part of the phone's live STT route.
Repair only the erroneous pre-fix stamp, preserving explicit capture consent.

### `filePath(String? value)`

### `storageOffset(int value)`

### `storageTotalBytes(int value)`

### `fileNum(int value)`

### `isSyncing(bool value)`

### `syncStartedAt(DateTime? value)`

### `syncEtaSeconds(int? value)`

### `syncSpeedKBps(double? value)`

### `deviceDownloadFraction(double? value)`

### `frameSize(int value)`

### `totalFrames(int value)`

### `syncedFrameOffset(int value)`

### `originalStorage(WalStorage? value)`

### `conversationId(String? value)`

### `recordingSessionId(String? value)`

### `ownerUid(String? value)`

### `captureRoot(String? value)`

### `sourceFrameStart(int? value)`

### `sourceClockEpoch(int? value)`

### `liveRingId(int? value)`

### `liveOrdinalStart(int? value)`

### `liveOrdinalEnd(int? value)`

### `batchLiveSession(String? value)`

### `liveDeviceId(String? value)`

### `downloadRingId(int? value)`

### `downloadSeqStart(int? value)`

### `downloadSeqEnd(int? value)`

### `liveFileWriteId(String? value)`

### `fileSha256(String? value)`

### `downloadFileBytes(int? value)`

### `geolocation(Geolocation? value)`

### `retryCount(int value)`

### `lastRetryAt(int value)`

### `jobId(String? value)`

### `uploadedAt(int value)`

### `jobPendingConfirmedAt(int value)`

### `syncedAt(int value)`

### `keptForTranscriptRecovery(bool value)`

### `clockRun(String? value)`

### `uploadRejectionReason(String? value)`

### `uploadRejectionStatusCode(int value)`

### `uploadRejectedAt(int value)`

### `uploadRefusalLastAttemptAt(int value)`

### `clockRecoveryValidBatches(int value)`

### `refusalRetryDue(int nowSeconds)`

Recovery is independent of the transient network retry budget. Capture
clocks can become admissible in a later server rollout: retry daily for
the first week, then weekly indefinitely, without changing either clock.
Other refusals keep the seven-day window; byte-determined refusals never resend.

### `markCorrupted()`

Marks this recording as terminally unavailable and clears any transient
upload presentation left by an interrupted attempt.

### `markOutsideRecoveryWindow()`

Marks this recording as permanently refused by the server for being older
than the automatic-recovery window. The local file is deliberately kept —
only the sync attempt is terminal.

### `markUnsupportedAudio()`

Marks this recording as permanently unreadable by the server's transcription
job. Like [markOutsideRecoveryWindow] the local file is kept and only the
sync attempt is terminal; the job id is dropped because it has been resolved.

### `prepareManualRetry()`

Fresh budget for transient failures. Refusals use their separate clock.

### `toJson()`

### `persistedIndexFingerprint(List<Wal> wals)`

Order-sensitive fingerprint of a persisted index snapshot, so a caller
that rewrites the index can tell an unchanged snapshot from a changed one
without re-encoding it.

### `getFileName()`

### `newClockRun()`

A fresh run name for audio whose recording time the app had to estimate.

### `getFilePath(String? pathOrName)`

## class `WalRefusalSummary`

Refusals are operator feedback: no per-recording gesture can repair them.

## Functions

### `worstSessionSyncState(Iterable<Wal> wals)`

Worst user-facing sync outcome across a set of WALs, so an aggregate
indicator (the live-capture one) can name the state that matters instead
of always claiming a healthy local save. Ordering: a WAL that can no
longer upload on its own (failed/corrupted/outside the recovery window)
outranks one that is retrying, which outranks one that is uploading;
healthy/quiet states lose to everything.

### `_syncOutcomeRank(WalSyncDisplayState state) => switch (state)`

### `walCaptureTimeClass(Wal wal, int nowSeconds)`
