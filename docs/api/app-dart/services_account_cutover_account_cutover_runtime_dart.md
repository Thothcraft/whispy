# `account_cutover_runtime.dart`

<small>`services/account_cutover/account_cutover_runtime.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/account_cutover/account_cutover_runtime.dart)</small>

## enum `AccountCutoverBlockingReason`

Why product traffic is currently fenced.

This is deliberately separate from [AccountCutoverGateDecision]. The gate
decision owns access policy; this reason owns what the client may truthfully
tell the user. A failed or pending control fetch is not evidence that an
account is migrating, even when both conditions must fail closed.

## class `AccountCutoverRuntime extends ChangeNotifier`

### `_reasonForAuthoritativeControl(AccountCutoverControl control)`

### `resetForTesting()`

### `applyFetchResult(AccountCutoverFetchResult result)`

### `skipUnresolvedFence()`

Escape hatch for a fence this client synthesized after the server had
allowed the owner: returns to that last authoritative projection.

A no-op — the fence holds — whenever there is nothing the server itself
allowed to go back to: a confirmed migrating/new/rolled_back_stranded
state, an unavailable or malformed document before any allow, or an owner
whose first fetch has not landed yet. It can never synthesize a legacy
projection of its own.
