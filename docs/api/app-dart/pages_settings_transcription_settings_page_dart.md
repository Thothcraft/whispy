# `transcription_settings_page.dart`

<small>`pages/settings/transcription_settings_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/transcription_settings_page.dart)</small>

## enum `TranscriptionMode`

Top-level transcription source: Omi cloud or this phone, with Omi Parakeet and a cloud provider
under Advanced.

## class `TranscriptionSettingsPage extends StatefulWidget`

## class `_TranscriptionSettingsPageState extends State<TranscriptionSettingsPage>`

### `_languageFor(SttProvider provider)`

The provider's own language when overridden, else the primary language in its codes.

### `initState()`

### `dispose()`

### `_updateModelPresence()`

### `File(path).exists().then((exists)`

### `_checkConnectedDevice()`

### `setState(()`

### `_loadConfig()`

### `_loadAllProviderConfigs()`

### `_populateUIFromConfig(CustomSttConfig? config)`

### `_checkLocalModel()`

### `_initializeJsonConfigs()`

### `_regenerateRequestJson(SttProvider provider)`

### `_onLanguageOrModelChanged(String? newLanguage, String? newModel)`

### `_saveCurrentProviderConfig()`

### `_buildCurrentConfig()`

### `_validateAndSetError()`

### `_launchUrl(String url)`

### `_persistOnDevice(CustomSttConfig config)`

Persists an on-device config with raw audio kept on the phone. A free plan's phone choice is
pinned ([PhoneTranscriptionChoice]) so a later paid plan returns capture to Omi on its own; a
paid reader's choice, and an on-device config set up before this flow, are theirs to keep.

### `_applySource()`

Omi cloud, this phone and Omi Parakeet apply as soon as they are picked; a cloud provider
needs its settings first, so it keeps the Save bar.

### `_saveConfig()`

### `_exportConfig()`

### `_sanitizeHeaders(Map<String, String> headers)`

### `_importConfig()`

### `_parseAndApplyConfig(String jsonString)`

### `build(BuildContext context)`

### `_switchToOnDevice()`

### `_modeLabel(TranscriptionMode mode)`

### `_selectMode(TranscriptionMode mode)`

### `_buildSourceSelector()`

"Omi cloud" and "This phone", then a cloud provider and Omi Parakeet under Advanced.

### `_buildCodecWarning()`

### `_selectProvider(SttProvider provider)`

### `_buildProviderSection()`

### `_buildConfigSection()`

### `_buildLanguageSelector()`

### `_buildModelSelector()`

### `_buildUrlConfig(String label, String hint, String help)`

### `_buildApiKeyInput()`

### `_buildLocalWhisperConfig()`

### `_refreshPhoneReadiness()`

UI for On-Device Whisper Configuration
Reads whether this phone can transcribe now. iOS asks Apple's recognizer without prompting.

### `_allowSpeechRecognition()`

iOS speech-recognition permission, asked only here, where the reader chose the phone.

### `_buildOnDeviceWhisperConfig()`

"Set up this phone": what is still missing before the phone can transcribe, then its language.

### `_downloadOnWifiLater()`

Android "On Wi-Fi later": the background preparer downloads the model on the next Wi-Fi and
then persists this choice ([UsageProvider] runs it on every subscription refresh).

### `_estimatedModelMegabytes(String model) => switch (model.isEmpty ? 'tiny' : model)`

### `_cancelDownload()`

### `_buildAdvancedSection()`

### `_resetRequestConfig()`

### `_defaultRequestConfig()`
