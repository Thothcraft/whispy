# `RealtimeHubController+WarmRecovery.swift`

<small>`FloatingControlBar/RealtimeHubController+WarmRecovery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+WarmRecovery.swift)</small>

## enum `RealtimeWarmCredential : Equatable`

Connect-path authorization for a warm realtime session. The plan gate and
`ensureWarm` share this so a stored-but-unusable voice key cannot skip the
gate and then fall through to a managed mint.

## extension `RealtimeHubController`

Recovery for the two *expected* warm-session lifecycle closes: provider
idle teardowns (presence-gated re-warm) and provider session rotation.

### `deferIdleRewarmIfUserAway(closeCategory: RealtimeHubCloseCategory?)`

A normal idle teardown with the user away from the machine does not
re-warm: each unconditional re-warm re-bills the full session context
(~18.5k tokens measured) around the clock, per running app — the loop
that exhausted the shared Gemini quota fleet-wide. Returns true when the
re-warm was deferred; the caller records the close resolution.

### `deferRewarmWhileUserAway()`

Idle teardown fired while the user is away: stop the re-warm loop and
poll for returned input. Any explicit `ensureWarm()` (PTT-down, settings
change) also clears the deferral immediately, so this can never make a
present user wait.

### `presencePollTick(elapsedSincePreviousSample: TimeInterval)`

### `shouldSkipAutomaticManagedWarm()`

Skip idle/reconnect/launch mint when the cached decision is `.planGated`
or after a typed server `plan_gated`. User-initiated PTT still attempts.
Same latch as LiveNotes `shouldSkipManagedAINotes`.

Text-lane `APIKeyService.isByokActive` (selected LLM provider enrolled and
fingerprint-matched) is NOT the hub's BYOK test. A basic user can keep
OpenRouter as the text provider, hold `dev_gemini_api_key`, and pick Gemini
as Voice Model: `isByokActive` is false so the subscription decision is
`.planGated`, but `selectedRealtimeBYOKKey(chosenForVoice:)` is non-nil and
the hub connects client-direct at our $0. Warming is governed by that
realtime key: exempt when this session can connect client-direct on the
current provider *or* via the one failover `ensureWarm` would run. A
known-bad current key with a healthy alternate is not a skip — that is
`$0` BYOK on the failover path. Only when no usable route exists does a
known-bad key fall through to managed mint, which the gate then skips.

### `realtimeBYOKKey(for provider: RealtimeHubProvider)`

Same key `ensureWarm` will pass to `startSession` for `provider`.

### `resolvedRealtimeBYOKKey()`

Same key `ensureWarm` will pass to `startSession` for the effective provider.

### `resolvedRealtimeWarmCredential()`

Authorization the connect path will make. A stored key is not enough;
known-bad fingerprints are `.unusableBYOK` unless failover can still reach
a usable alternate (`fallbackProvider == nil` and that key `canUseBYOK`).

### `clientDirectKeyIfUsable(for provider: RealtimeHubProvider)`

Usable client-direct key for `provider`, or nil if missing / known-bad.

### `prepareAutomaticWarm()`

Launch / re-entrant `PushToTalkManager.setup`: not a key press, so the plan
gate still applies, but an existing away deferral must not block an entitled
user the way a passive `ensureWarm()` would.

### `resetManagedPlanGateForOwnerChange()`

### `noteManagedPlanGateFromWarmFailure(_ error: Error)`

### `scheduleBoundedManagedWarmRetry()`

One delayed `ensureWarm` after a typed server denial. Without this, the
plan-gated close path tears down and never observes latch expiry.

### `performScheduledManagedWarmRetry()`

### `completeEntitlementRefresh()`

Refresh finished. If the decision is now allow (upgrade, BYOK, or a
newly populated cache), drop a stale skip and re-drive one warm. Does
not call `shouldSkipAutomaticManagedWarm` so it cannot loop a refresh.

### `admitWarmRequest(userInitiated: Bool)`

Gate on every `ensureWarm` entry. A path carrying direct user intent
(PTT press, automation) always clears an away deferral. Passive
lifecycle callers (mint completions, owner-change recovery, barge-in
cleanup) keep it unless the HID sample shows the user actually returned
— otherwise background churn would silently defeat the quota gate.

### `clearPresenceWarmDeferral()`
