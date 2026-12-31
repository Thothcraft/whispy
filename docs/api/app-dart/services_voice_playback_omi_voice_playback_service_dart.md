# `omi_voice_playback_service.dart`

<small>`services/voice_playback/omi_voice_playback_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/voice_playback/omi_voice_playback_service.dart)</small>

## class `VoicePlaybackOutputSnapshot`

## class `VoicePlaybackDebugHooks`

## class `OmiVoicePlaybackService`

### `_ensureInitialized()`

### `stopPreview()`

Stops only an active onboarding preview; real reply playback is untouched.

### `_probeOutput()`

True if at least one "private-listening" output is connected — AirPods
(Bluetooth A2DP/LE/SCO), wired 3.5mm / Lightning headphones, USB headset,
or AirPlay. False for the built-in speaker / earpiece alone.

### `_onInterruption(AudioInterruptionEvent event)`

### `_cancelPreview()`

### `_drainSynthesis()`

### `_speakFallback(String text)`

### `_tryStartPlayback()`

### `_drainPlaybackQueue()`

### `_maybeFinish()`

### `_delay(const Duration(milliseconds: 500)).then((_)`

### `_activateSession()`

### `_deactivateSession()`

### `_modeFromInt(int mode) => switch (mode)`

### `_noteFirstAudio(DateTime startedAt)`

### `_naturalOutcome()`

### `_fallbackReasonFromStatus(int statusCode) => switch (statusCode)`

### `_playPreviewSource(ProgressiveTtsAudioSource source)`

### `_speakPreviewFallback(String text)`

### `_unplayedRemainder(String text, _CloudPlaybackResult result, ProgressiveTtsAudioSource source)`

### `_stopPlayback()`

### `_stopPreviewPlayback()`

### `_stopFallback()`

### `_coarsenRoute(Iterable<AudioDevice> devices)`

### `_routeRank(VoiceReplyPlaybackOutputRoute route) => switch (route)`

### `_routeForType(AudioDeviceType type)`

### `debugNotifyPlaybackCompleted()`

### `debugReset()`

### `_cleanedPlaybackText(String input)`

### `_lastBoundaryAtOrBefore(String text, int lowerInclusive, int upperExclusive)`

## class `_PendingSynthesis`

## class `_PlaybackChunk`

## class `_CloudPlaybackChunk extends _PlaybackChunk`

## class `_FallbackPlaybackChunk extends _PlaybackChunk`

## class `_CloudPlaybackResult`
