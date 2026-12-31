# `phone_call_provider.dart`

<small>`providers/phone_call_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/phone_call_provider.dart)</small>

## enum `TranscriptionStatus`

## class `PhoneCallProvider extends ChangeNotifier`

### `PhoneCallProvider()`

### `_wireNativeCallbacks()`

### `loadVerifiedNumbers()`

### `startVerification(String phoneNumber)`

### `checkVerification(String phoneNumber)`

### `deleteNumber(String phoneNumberId)`

### `startCall(String phoneNumber)`

### `endCall()`

### `toggleMute()`

### `toggleSpeaker()`

### `loadAudioRoutes()`

### `selectAudioRoute(AudioRoute route)`

### `sendDtmf(String digit)`

### `getSpeakerLabel(TranscriptSegment segment)`

### `_onCallStateChanged(PhoneCallState state)`

### `_onAudioData(Uint8List audioData, int channel)`

### `_countFrameSent(Uint8List prefixedFrame)`

### `_armNoAudioWatchdog()`

Arm the no-audio watchdog only once the server has accepted the socket
(`_wsAccepted`): a still-connecting socket must not read as no-audio.
Start-of-call-only: the first delivered frame cancels this timer for the
rest of the call (see `_onAudioData`); it is not re-armed per frame.

### `_onCallEnded()`

### `_onNativeError(PhoneCallError error)`

### `_setCallState(PhoneCallState state)`

### `_onMuteConfirmed(bool muted)`

### `_onSpeakerConfirmed(bool speakerOn)`

### `_scheduleTokenRefresh(int ttlSeconds)`

### `_startDurationTimer()`

### `_stopDurationTimer()`

### `_connectTranscriptionSocket()`

### `_resetTranscriptSessionStats()`

### `_scheduleReconnect()`

### `_disconnectTranscriptionSocket()`

### `_handleTranscriptionMessage(String message)`

### `_resolveContactName(String phoneNumber)`

### `_cleanPhoneNumber(String number)`

### `dispose()`

### `clearUserData()`
