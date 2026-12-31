# `TaskContextualResurfacingService.swift`

<small>`ProactiveAssistants/Services/TaskContextualResurfacingService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/TaskContextualResurfacingService.swift)</small>

## enum `TaskContextEventKind : String, Codable, CaseIterable`

## enum `TaskContextUrgency : String, Codable`

## struct `TaskContextSubject : Hashable, Sendable`

### `hash(into hasher: inout Hasher)`

## struct `TaskLocalContextEvent : Equatable, Sendable`

A privacy-bounded local event. Raw window titles, person names, document names,
and meeting text are normalized and hashed before this value exists.

### `attaching(subject: TaskContextSubject)`

## class `TaskContextSubjectMatcher`

### `resolve(_ event: TaskLocalContextEvent, now: Date = Date())`

### `bindRecentContext(to subject: TaskContextSubject, now: Date = Date())`

## struct `TaskContextEventAccumulator`

## enum `TaskRecommendationEligibilityDenial : String, Equatable`

## struct `TaskRecommendationEligibilityInput`

## enum `TaskRecommendationEligibility`

## enum `ProactiveTaskCohort : String, Codable`

## struct `ProactiveTaskInterruptionConfiguration : Codable, Equatable`

### `isEnrolled(cohort: ProactiveTaskCohort)`

## enum `ProactiveTaskInterruptionSettings`

## struct `TaskInterruptionCandidate : Equatable`

## struct `TaskInterruptionEnvironment`

## enum `TaskInterruptionGateReason : String, Codable, Equatable`

### `encode(to encoder: Encoder)`

## struct `TaskInterruptionGateTrace : Codable, Equatable`

## struct `TaskInterruptionLedger : Codable, Equatable`

## protocol `TaskInterruptionLedgerPersisting : AnyObject`

### `load()`

### `save(_ ledger: TaskInterruptionLedger)`

## class `TaskInterruptionLedgerDefaults : TaskInterruptionLedgerPersisting`

### `load()`

### `save(_ ledger: TaskInterruptionLedger)`

## class `ProactiveTaskInterruptionGate`

## struct `ProactiveTaskArtifactProposal`

## enum `ProactiveTaskPreparationDenial : String, Equatable`

## enum `ProactiveTaskPreparationPolicy`

## struct `KernelPreparedArtifactReceipt`

## class `KernelPreparedArtifactBridge`

## protocol `TaskContextualResurfacingClient : AnyObject, Sendable`

## extension `APIClient : TaskContextualResurfacingClient`

## extension `Notification .Name`

## class `ContextualTaskNavigationRouter`

### `request(recommendationID: String)`

### `consume(requestedID: String? = nil)`

## actor `TaskContextualResurfacingService`

### `observe(_ event: TaskLocalContextEvent)`

### `pendingWorkstreamCount()`

### `flush()`

### `processOwnerChangeNotificationForTesting()`
