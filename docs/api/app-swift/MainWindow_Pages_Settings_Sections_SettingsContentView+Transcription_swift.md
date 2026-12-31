# `SettingsContentView+Transcription.swift`

<small>`MainWindow/Pages/Settings/Sections/SettingsContentView+Transcription.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Sections/SettingsContentView+Transcription.swift)</small>

## extension `SettingsContentView`

### `saveSingleLanguageSelection(_ language: String)`

Persists a Single-Language selection to the account in the one order that survives a reload.

See `TranscriptionLanguageWriter` for why the order is the whole point.

### `addVocabularyWord()`

Add a word to the vocabulary

### `removeVocabularyWord(_ word: String)`

Remove a word from the vocabulary

### `editVocabulary(_ edit: TranscriptionVocabularyWriter.Edit)`

### `saveVocabulary(_ terms: [String])`

Save vocabulary to local settings and backend

### `restartTranscriptionIfNeeded()`

Restart transcription if currently running to apply new settings

## enum `TranscriptionLanguageWriter`

## struct `Outcome : Equatable`

Which of the two writes landed. Reported rather than thrown so a half-written change is
visible to the caller instead of disappearing into a detached `Task`.

## enum `TranscriptionVocabularyWriter`

## enum `Edit`

### `applied(to terms: [String])`

## struct `CloudTranscriptionLanguageHint : View`

One-line notice that meetings in the selected language use cloud STT, because no on-device
Parakeet model covers it (`STTLanguageCapability`). Intel Macs are always cloud, so no notice.
