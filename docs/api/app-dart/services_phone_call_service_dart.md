# `phone_call_service.dart`

<small>`services/phone_call_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/phone_call_service.dart)</small>

## class `PhoneCallService`

Native method channel bridge for phone call operations.
Communicates with iOS (Swift) and Android (Kotlin) native layers
for Twilio Voice SDK, CallKit, and audio capture.

The event stream carries live call audio (100 buffers/sec across two
channels). A single malformed event must never end the subscription:
audio coercion failures are counted and dropped, and an error/done from
the platform side triggers a resubscribe while [startListening] is active.

### `initialize(String accessToken)`

Initialize the native Twilio SDK with an access token.

### `endCall()`

End the current call.

### `toggleMute(bool muted)`

Toggle mute on the current call. State update comes via onMuteConfirmed callback.

### `toggleSpeaker(bool speakerOn)`

Toggle speaker on the current call. State update comes via onSpeakerConfirmed callback.

### `sendDtmf(String digits)`

Send DTMF tones during an active call.

### `startListening()`

Start listening for call events from native side.

The subscription survives malformed events and resubscribes after a
platform-side error or done until [stopListening] cancels it. Calling this
again replaces any existing subscription (never duplicates) and resets the
resubscribe backoff.

### `stopListening()`

Stop listening for call events and cancel any pending resubscribe.

### `resetEventStats()`

Reset per-call event counters. Called when a call session starts.

### `_scheduleResubscribe()`

Exactly one resubscribe may be pending at a time; a second error/done
before the timer fires replaces the timer instead of stacking a second
subscription attempt on top of it.

### `_handleEvent(Object? event)`

### `_dispatchEvent(Object? event)`

### `_coerceAudioData(Object? value)`

Native sides send `data` as Uint8List (iOS FlutterStandardTypedData,
Android ByteArray), but any List<int> shape is still valid audio —
coerce instead of dropping the frame.

### `_coerceChannel(Object? value)`

### `_parseCallState(String state)`

### `getAudioRoutes()`

Get available audio output routes (iPhone, Speaker, AirPods, Bluetooth, etc.)

### `selectAudioRoute(String routeId)`

Select a specific audio output route by ID.

### `isCallKitAvailable()`

Check if CallKit is available (false in China).

### `dispose()`
