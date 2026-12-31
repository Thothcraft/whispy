# `OnboardingPagedIntroCoordinator.swift`

<small>`Onboarding/OnboardingPagedIntroCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/OnboardingPagedIntroCoordinator.swift)</small>

## actor `OnboardingGoogleInsightGate`

Serializes the two Google browser-cookie imports during legacy onboarding.
Calendar and Gmail share the same Chromium Safe Storage grant, so launching
both readers at once can produce duplicate Chrome Keychain consent sheets.
This gate releases Gmail after Calendar reaches *any* terminal result — a
Calendar failure must never prevent Gmail from making progress.

### `waitForCalendar()`

### `markCalendarFinished()`

## class `OnboardingPagedIntroCoordinator : ObservableObject`

### `prepare(appState: AppState)`

### `refreshPermissions(appState: AppState)`

### `clearLastActionError()`

### `userEmail()`

### `importedMemoryCount(for source: OnboardingMemoryLogSource)`

### `isImportingMemoryLog(for source: OnboardingMemoryLogSource)`

### `copyPromptAndOpenMemoryLogSource(_ source: OnboardingMemoryLogSource)`

### `importMemoryLog(_ rawText: String, source: OnboardingMemoryLogSource)`

### `selectAppleNotesFolderAndSync()`

### `refreshAppleNotesInsights()`

### `confirmPreferredName()`

### `toggleLanguage(code: String)`

Toggle a language chip. Order is selection order; the first selected is the primary.

### `addCustomLanguage()`

Resolve the typed language name to a supported ISO code and add it to the selection.
(The old locale-scan here returned the literal typed word when it missed — that's
how `language="russian"` ended up saved to the account.)

### `confirmLanguages()`

Persist the multi-select: the full ordered list drives the voice assistant's
language identification; the primary also updates the backend `language` (the
LLM output language for summaries/notifications). Deliberately does NOT touch the
ambient transcription settings — picking Russian here must not pin the always-on
transcriber to a single language (that regression is exactly what this step used
to cause via set_user_preferences).

### `requestPermission(_ type: String, appState: AppState)`

### `isPermissionGranted(_ type: String, appState: AppState)`

### `startFileScanIfNeeded(appState: AppState)`

### `isAuthorized()`

### `loadGmailAccounts()`

### `selectGmailAccount(_ cookiePath: String?, label: String)`

### `cancelGmailAccountSelection()`

Dismissing the picker without a choice must not strand the gmail
background task: fall back to the automatic (first readable) account.

### `startBackgroundInsightsIfNeeded(userInitiated: Bool = false)`

### `saveGoalIfNeeded()`

### `completeIntro(appState: AppState)`

### `goalSuggestionCards()`

### `organizationHint()`

### `component(after name: String)`

## struct `ScanSnapshot : Equatable`

## enum `ScanState : Equatable`
