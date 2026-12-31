# `OnboardingMemoryLogImportService.swift`

<small>`Onboarding/OnboardingMemoryLogImportService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/OnboardingMemoryLogImportService.swift)</small>

## enum `OnboardingMemoryLogSource : String, CaseIterable, Sendable`

## actor `OnboardingMemoryLogImportService`

## enum `ImportFailure : String, Sendable`

## struct `ExtractedMemoryLog : Sendable`

## enum `ImportOutcome : Sendable`

Distinguishes "the text had nothing durable" (an expected outcome the
user can fix by pasting the right content) from "the import itself
broke" (LLM/parse/save failure worth retrying as-is).
