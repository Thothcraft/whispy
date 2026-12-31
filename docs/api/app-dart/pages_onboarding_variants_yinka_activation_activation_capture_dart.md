# `activation_capture.dart`

<small>`pages/onboarding/variants/yinka/activation/activation_capture.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/activation/activation_capture.dart)</small>

## class `ActivationResult`

## enum `ActivationStart`

How starting to listen went.

## class `ActivationCapture`

The recording behind the first-run "Tell Omi about your day" step.

Uses the app's own capture pipeline, so the dictation becomes a real conversation that is first
on Home: through the reader's Omi when it is already streaming, otherwise through the phone
microphone. Replaceable in tests.

## class `PipelineActivationCapture implements ActivationCapture`

### `_meter(double target)`

Eases toward [target] so the meter moves with speech without flickering.

### `_pcmLevel(List<int> pcm)`

Loudness of 16-bit little-endian PCM: speech sits roughly between 500 and 6000 RMS.

### `_onCapture()`

### `start()`

### `_isDictation(ServerConversation conversation, String heard)`

Whether [conversation] holds the dictation. The audio from before it (the unboxing, the screens
before this one) can become a conversation in the same moment, so: it must not have begun well
before the dictation, and its transcript must share most of the reader's first real words
(whole words; "a", "to" and the like match anything).

### `_stopListening()`

### `_enrollVoice(Uint8List pcm, String heard)`

Uploads the dictation as the reader's voice profile, in the background: it never holds up the
notes, and a failure only means the Home card or Settings asks for it later.

### `watch()`

### `cancel()`

### `_stopPhone()`

## class `DemoActivationCapture implements ActivationCapture`

Debug-only stand-in for local servers without speech-to-text: "hears" [script] word by word and
returns sample notes, so the activation can be reviewed end to end. Turn on with
`--dart-define=OMI_ACTIVATION_DEMO=1`, or `=device` to also act as if an Omi were connected
(simulators have no Bluetooth). Never active in release builds.

### `start()`
