# `SubscriptionEntitlementService.swift`

<small>`Services/SubscriptionEntitlementService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/SubscriptionEntitlementService.swift)</small>

## enum `SubscriptionEntitlementDecision : Equatable, Sendable`

Client UX decision for paid-or-BYOK managed proactivity.

Unknown / unavailable plan fails open so the server remains the invariant.
Identified `basic` without BYOK is the only locally gated case.

## enum `SubscriptionEntitlement`

## class `SubscriptionEntitlementService : @unchecked Sendable`

Cached snapshot of `/v1/users/me/subscription` for S13 / S11.

Refresh on TTL and on auth/owner change. Fetch failure is unknown plan
(allow; server decides). BYOK is re-read on every decision so a key change
does not wait for the subscription TTL.

### `invalidate()`

### `cachedDecisionForManagedProactivity()`

Sync peek for call sites that cannot await (recording start). Empty or
expired cache is unknown plan and fails open.

### `decisionForManagedProactivity()`

### `snapshot()`

## enum `ManagedProactivityDecisionSource`

Test seam so Gemini / lane clients can pin a decision without touching
`SubscriptionEntitlementService.shared`.

## enum `ManagedPlanGateHTTP`

## struct `ManagedPlanGateLatch : Equatable, Sendable`

Bounded server-denial latch for managed proactivity.

Cached unknown plans fail open to `.allowManagedProactivity`, so an upgrade
that never changes the decision would otherwise retry forever after a typed
402 `plan_gated`. Clear when the decision becomes allow, or after
`defaultLifetime` (one probe per window). LiveNotes (`shouldSkipManagedAINotes`
on `fix/desktop-livenotes-respects-plan-gate`) and the realtime hub both use
this so the two call sites cannot drift.

## enum `RealtimeHubUsageLimitPresentation`
