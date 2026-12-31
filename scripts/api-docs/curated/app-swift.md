## Architecture overview

The native macOS desktop app is a SwiftPM executable (no Xcode project)
incrementally splitting into library targets. It is the richest client: local
audio capture, screen activity (Rewind), on-device inference, and the agent
runtime.

Major areas under `Sources/`:

- **`MainWindow/`, `Chat/`, `Onboarding/`** — the user interface.
- **`Rewind/`** — screen-activity capture, OCR, and the lossless sync pipeline.
- **`OmiWAL`** — the write-ahead log backing offline-first capture.
- **`OmiTheme`, `OmiSupport`** — shared design system and runtime helpers.
- **`APIClient*`** — the typed client for the cloud backend and edge brain.
- **`LocalInference/`** — on-device Apple Foundation Models / ONNX inference.
- **`SiriIntegration/`** — App Intents (compiled only with Swift ≥ 6.4).
- **`Resources/Companion/`** — the packaged edge workspace.

The desktop shares its Python backend with the mobile apps — see the
[backend reference](api/backend/README.md).
