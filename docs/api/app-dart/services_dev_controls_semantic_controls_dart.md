# `semantic_controls.dart`

<small>`services/dev_controls/semantic_controls.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/dev_controls/semantic_controls.dart)</small>

## enum `SemanticReadiness`

The named semantic conditions [SemanticControls.waitReady] can poll.

Conditions are product-meaningful states, not widget-count heuristics. Each
id maps to a synchronous probe below; polling is bounded by a deadline and
never by fixed sleeps.

## class `SemanticPrincipal`

## class `SemanticCaptureState`

## class `SemanticState`

## class `SemanticReadinessTimeout implements Exception`

Thrown by [SemanticControls.waitReady] when the deadline passes. Carries
the last observed state — structured, actionable, and secret-free — so a
caller can tell *what* was not ready, not just that something timed out.

## class `SemanticControls`

### `_registerExtensions(void Function(String, developer.ServiceExtensionHandler) register)`

### `register('omi.controls.capabilities', (method, params)`

### `state()`

Snapshot of the semantic product state. Reads only public production
surfaces: the global navigator (route + provider scope),
SharedPreferencesUtil identity fields, auth-provider session flags, and
the capture provider's public recording identity. No tokens, no raw
preference dumps, no arbitrary introspection.

### `_currentRoute(BuildContext? context)`

### `_principal(BuildContext? context)`

### `_capture(BuildContext? context)`

### `isReady(SemanticReadiness condition)`

### `registerDestination(String name, WidgetBuilder builder)`

Registers a named destination built from the production pages. Journeys
and the app bootstrap register what they own; the control surface itself
holds no page imports (keeps it testable without the whole widget graph).

### `navigate(String destination)`

Pushes a destination through the same [MaterialPageRoute] mechanism the
production UI uses. Journeys still perform at least one real UI
interaction per behavior; navigation exists for setup and diagnosis,
not to replace the button under test.

### `armFault(JourneyFault fault)`

Arms a named journey fault. Faults mutate external I/O at declared
boundaries only (HTTP egress, fixture backend behavior, replay upload
scripting) — never product decisions. See [JourneyFault] for the
boundary each fault owns.

### `clearFault(JourneyFault fault)`
