# `MemoriesViewModel+ReconcileRetry.swift`

<small>`MainWindow/Pages/MemoriesViewModel+ReconcileRetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoriesViewModel+ReconcileRetry.swift)</small>

## enum `MemoryReconcileRunOutcome : String`

Terminal outcome of one cache-reconcile run, as reported to PostHog.

## enum `MemoryCacheReconcileTelemetry`

## struct `MemoryReconcileRunToken : Equatable, Sendable`

Identity of one reconcile run: the owner key plus a generation that
advances every time the scheduler is reset or a different owner starts a
run. An attempt captures the token at admission and every terminal report
carries it back, so a report from a superseded run — an owner switch reset
the scheduler mid-fetch and a new run was admitted — is ignored instead of
ending or replacing the live run.

## class `MemoryReconcileRetryScheduler`

### `isCurrentRun(_ token: MemoryReconcileRunToken)`

True while `token` still names the live run — same owner key, and no
`end()` since the token was issued. Terminal reports from any other run
are dropped on this check.

### `end()`

End the current run: cancel any pending retry and reset the counters so
the next admitted attempt starts a fresh run.

### `abortActiveRun(report: (MemoryReconcileRunToken, Int) -> Void)`

Report the active run (an in-flight attempt or a pending retry) through
`report` — with its pre-reset token and attempt count — and then end the
run exactly like `end()`. Used by the owner-switch reset, which must
carry the dying run's `aborted_owner_changed` terminal signal even
though the reset itself invalidates that token: the report fires before
the generation bump, and a later completion from the superseded run is
dropped by the token fence. A run that already terminated (or no run)
reports nothing.

## extension `MemoriesViewModel`

### `beginReconcileAttempt(userId: String)`

Admission for one reconcile attempt; call at the top of
`reconcileCacheIfNeeded()` after the launch-latch guard. Nil while
another attempt is in flight, a bounded retry is pending, or this user's
run already exhausted its retries this launch. The returned
token names the run and must ride with every terminal report of this
attempt, so a superseded run cannot end or replace the live one.

### `reconcileAttemptTruncated(run: MemoryReconcileRunToken)`

The pull came back truncated, so absence proves nothing this attempt:
schedule the next bounded in-launch retry, or — when the run's attempts
are exhausted — finish the run without pruning and latch the attempt so
the next launch, not the next reload, retries.

### `reconcileRunAbortedByOwnerChange(run: MemoryReconcileRunToken)`

An owner fence tripped mid-run: end it without pruning and without
latching; the new owner's own reconcile must run clean. Ignored when the
report comes from a run an owner switch already superseded.

### `endRunReportingOwnerChange()`

Owner-switch reset (`resetSessionState`): carry the dying run's
`aborted_owner_changed` terminal signal before the reset invalidates its
token, so a real account switch shows up on the reconcile telemetry
instead of vanishing when the reset drops the run without a report.

### `reconcileRunFailed(run: MemoryReconcileRunToken)`

The reconcile threw: no in-launch retry (the policy covers truncation,
not transport errors); unlatched, retried on the next launch as before.

### `reconcileRunCompleted(run: MemoryReconcileRunToken, pruned: Int)`

Complete pull, prune done, latch set: the terminal success.
