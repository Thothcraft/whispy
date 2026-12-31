# `pendant_ring_custody.dart`

<small>`services/wals/pendant_ring_custody.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/pendant_ring_custody.dart)</small>

## class `CustodyWalRef`

### `fromJson(Object? json)`

## class `_BatchLiveSession`

Persisted mappings are not custody: only validated disk/index references
can fill their ordinal intervals. Session IDs prevent reconnect aliasing.

### `fromJson(Object? json)`

## class `LiveRangeProof`

### `fromJson(Object? json)`

## class `RingRangeProof`

### `fromJson(Object? json)`

## class `RingCustodyCheckpoint`

### `fromJson(Map<String, dynamic> json)`

## class `CustodyProofMemo`

Reuses only a read's index rows. Successful file checks are never memoized.

## class `LivePacketOrdinals`

### `observe(int packetCounter, int fragmentIndex)`

### `ordinalBoundaryFor(int liveIndex)`

## class `_DeviceCustody`

## class `CustodyReadValidation`

One read's index authority, never a cache of successful file hashes.
An unrelated index mutation revokes it; only the read's own durable write
obtains a replacement snapshot. Account/session fences remain independent.

## class `PendantRingCustody`

### `_validationSnapshot()`

### `createReadValidator()`

### `_state(String deviceId, int epoch)`

### `_batchAuthorityValid(state, frontier))`

### `setLivePersistEnabled(String deviceId, int epoch, bool enabled)`

### `observeLiveFrame(String deviceId, int epoch, int packetCounter, int fragmentIndex)`

### `observeLiveMark(String deviceId, int epoch, LiveMarkNotification mark)`

### `_queuePersistThenAdvance(_DeviceCustody state, String deviceId, int epoch)`

### `_referenceScopeMatches(CustodyWalRef ref, String device, int? ring)`

### `advanceTarget(String deviceId, int epoch)`

### `_noteDeviceReadFloor(_DeviceCustody state, int seq)`

The pendant acknowledged an advance to [seq], so its read pointer is at
least there and the proofs for everything below are spent. Dropping them
here keeps each later check proportional to what is still unreleased;
they used to pile up until the next INFO and every check walked them all.

### `acknowledgedReadSeqFor(String deviceId, int epoch, int ringId)`

### `latestEpoch(String deviceId)`

### `batchLiveContext(String deviceId)`

### `observeBatchFrame(BatchLiveContext context, int counter, int fragment)`

Called only after the batch writer accepted a whole frame. A declined
append must leave this tracker untouched for the ordinary WAL fallback.

### `_addBatchChunk(_BatchLiveSession session, CustodyWalRef ref)`

### `_foldBatchSession(_DeviceCustody state, _BatchLiveSession session)`

### `recordDurableBatchWal(Wal wal)`

### `_recordBatchWal(_DeviceCustody s, String device, int epoch, Object token, Wal wal)`

### `_restoreBatchProofs(_DeviceCustody s, String device, int epoch, Object token)`

### `currentRingId(String deviceId)`

### `observeLiveFrameLatest(String deviceId, int packetCounter, int fragmentIndex)`

### `_liveProving(String deviceId, int epoch)`

### `liveMarksReach(String deviceId, int epoch, int writeSeq)`

Whether a live mark covers the ring as far as [writeSeq], a committed
write position the pendant reported.

The pendant emits a mark at the committed write position with every commit
of an unbroken live run, and none once a record the phone was not sent has
joined the ring. So this holds exactly when nothing unsent is waiting. It
allows no slack: a few unmarked records followed by silence would
otherwise never be read. The mark for a commit is notified just after the
INFO that reported it, so callers give it a moment to arrive; judging too
early only costs a short read of audio that also arrived live.

### `liveRunCoversUnread(String deviceId, int epoch, RingInfo info)`

Whether everything still unread on the ring is audio this connection's
live proof will release, so there is nothing a ring read should fetch.

### `durableFrontierFor(String deviceId, int epoch)`

### `noteMismatch(String deviceId, int epoch)`

### `_persist(cp).catchError((e)`

### `noteInfo(String deviceId, int epoch, RingInfo info)`

### `_foldProvenRanges(_DeviceCustody state)`

### `_ordinalsDurable(_DeviceCustody state, int start, int end)`

### `_walsCovering(_DeviceCustody state, int start, int end)`

### `_validateCheckpoint(RingCustodyCheckpoint cp)`

### `flush()`

Completes once every checkpoint write queued so far has settled (written or
failed), including writes queued while waiting and the persists that open
sessions' live-mark chains still owe. Mismatch invalidation, ring
reincarnation and live marks persist without awaiting, so this is the
completion a caller waits on before tearing the custody directory down
(#20500). It also waits for any advance callback a mark chain is running.

### `_sameFutures(List<Future<void>> a, List<Future<void>> b)`

## class `PendantCustodyStore`

### `_directory()`

### `flush()`

Completes once the I/O queue is idle (every queued read or write settled,
written or failed), including work queued while waiting.

### `load(String deviceId)`

### `saveJson(String deviceId, Map<String, dynamic> payload)`

## Functions

### `walFileManagerCustodyValidator(CustodyWalRef ref)`

### `SharedPreferencesUtil().uid != ref.ownerUid)`
