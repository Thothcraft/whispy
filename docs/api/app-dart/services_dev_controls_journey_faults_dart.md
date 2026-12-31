# `journey_faults.dart`

<small>`services/dev_controls/journey_faults.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/dev_controls/journey_faults.dart)</small>

## enum `JourneyFault`

The named faults. `name` is the stable wire identifier used by the
`ext.omi.controls.fault` VM-service extension and journey receipts.

## class `JourneyFaultGate`

Client-side fault decisions for the HTTP egress chokepoint.

[HttpPoolManager] consults [beforeSend] on every pooled request. The gate
is a pure pass-through unless a fault is armed AND the semantic-controls
build gate is satisfied — in production-family builds `arm()` asserts, the
armed set stays empty, and requests are never inspected or mutated. The
class is dependency-free so the production chokepoint pays for it with one
map lookup, not an allocation.

### `arm(JourneyFault fault)`

### `_gateAllowsFaults()`

### `assert(()`

### `_isChatSend(String method, Uri url)`

The chat send endpoint is the streaming `v2/messages` POST. Narrow by
path so the fault cannot eat unrelated traffic (auth, memories).
