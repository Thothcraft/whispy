# `PTTLanguageIdentifier.swift`

<small>`FloatingControlBar/PTTLanguageIdentifier.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PTTLanguageIdentifier.swift)</small>

## actor `PTTLanguageIdentifier`

Per-turn spoken-language identification for push-to-talk.

The realtime providers transcribe PTT audio with per-utterance language auto-detect,
which regularly mislabels short utterances (Russian rendered as Italian). This service
answers "which of the USER'S languages is this turn most likely in?" fast enough to
hint the provider before the turn commits:

• decode the (partial) turn buffer with the multilingual Parakeet v3 model that
ships with the app (~100× realtime on Apple Neural Engine, so ~25ms for 2.5s), then
• run Apple's NLLanguageRecognizer on the text, biased toward the user's languages.

This deliberately does NOT touch the ambient transcription pipeline — it holds its own
AsrManager (always v3/multilingual; the ambient one is v2/English-only for `en` users)
and only ever decodes PTT turn buffers handed to it.

### `prewarm()`

Load the multilingual model off the critical path (called when the hub warms up)
so the first PTT turn doesn't pay the model-load latency.

### `identify(pcm16k: Data, candidates: [String], clipSeconds: Double? = nil)`

Identify the language of a PTT turn buffer (16 kHz mono s16le PCM).
- Parameters:
- pcm16k: turn audio; may be a partial buffer (early hint) or the full turn.
- candidates: the user's base language codes (["ru", "en"]); biases detection and
gates the verdict — a dominant language OUTSIDE the set yields `languageCode` nil
("no match → let the provider decide"), while the transcript is still returned.
- clipSeconds: optionally decode only the first N seconds (early hint path).

### `transcribe(pcm16k: Data)`

Decode a PTT turn buffer to text on-device, with no language verdict.

Voice typing uses this to hear the wake word in the opening of a hold and,
with no network, to transcribe the whole turn at key-up — the realtime hub
does not transcribe the user's own speech until after commit, which is far
too late to decide that a turn dictates instead of asks. This reuses the
already-loaded multilingual model rather than standing up a second one.

## struct `Verdict`
