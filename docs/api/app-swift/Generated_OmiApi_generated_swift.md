# `OmiApi.generated.swift`

<small>`Generated/OmiApi.generated.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Generated/OmiApi.generated.swift)</small>

## struct `OmiAnyCodable : Codable, Equatable`

Type-erased Codable for opaque backend JSON values (open maps, anyOf unions
the generator does not narrow further). Round-trips through JSONSerialization.

## enum `OmiAPI`

Namespace for generated backend REST wire DTOs. Domain models in
APIClient.swift adapt from `OmiAPI.*` types; consumers should not construct
these directly outside the adapter layer.

## enum `CandidateTaskChange : Codable`

## enum `CandidateCreate : Codable`

## enum `OmiPatchField <Value: Codable>: Codable`

## struct `ActionItem : Codable`

## struct `ActionItemCreateRequest : Codable`

## struct `ActionItemResponse : Codable`

## struct `ActionItemUpdateRequest : Codable`

## struct `ActionItemsResponse : Codable`

## struct `AppResult : Codable`

## struct `ArtifactDescriptor : Codable`

## struct `ArtifactDescriptorCreate : Codable`

## enum `ArtifactStatus : String, Codable, CaseIterable`

## struct `ArtifactStatusTransitionRequest : Codable`

## struct `AudioFile : Codable`

## struct `AudioTimelineProvenance : Codable`

## struct `BudgetChoiceRecord : Codable`

## struct `BudgetChoiceRequest : Codable`

## struct `BudgetChoiceResponse : Codable`

## struct `BudgetChoiceWriteResponse : Codable`

## struct `CalendarEventLink : Codable`

## struct `CandidateAcceptanceRequest : Codable, Sendable`

## enum `CandidateAction : String, Codable, CaseIterable`

## struct `CandidateCompatibilityMetadata : Codable`

## struct `CandidateListResponse : Codable`

## struct `CandidateRecord : Codable`

## struct `CandidateResolutionReceipt : Codable`

## struct `CandidateResolutionRequest : Codable`

## enum `CandidateStatus : String, Codable, CaseIterable`

## enum `CandidateSubjectKind : String, Codable, CaseIterable`

## struct `CaptureGroup : Codable`

## struct `CaptureGroupMember : Codable`

## enum `CategoryEnum : String, Codable, CaseIterable`

## struct `ChatAtCap : Codable`

## struct `ChunkSpan : Codable`

## struct `ClientFlag : Codable`

## struct `ClientFlagsResponse : Codable`

## struct `ClientProcessing : Codable`

## struct `ConnectorAccess : Codable`

## enum `ContextMatchSignal : String, Codable, CaseIterable`

## struct `ContinuationCheckpoint : Codable`

## struct `ContinuationCheckpointUpsert : Codable`

## struct `Conversation : Codable`

## struct `ConversationAudio : Codable`

## struct `ConversationAudioSpan : Codable`

## struct `ConversationPhoto : Codable`

## enum `ConversationProcessingState : String, Codable, CaseIterable`

## enum `ConversationSource : String, Codable, CaseIterable`

## struct `ConversationSpeakers : Codable`

## enum `ConversationStatus : String, Codable, CaseIterable`

## enum `ConversationVisibility : String, Codable, CaseIterable`

## struct `CreateFrameRequest : Codable`

## struct `DecisionDebugProjection : Codable`

## struct `DecisionRecord : Codable`

## struct `DeterministicFacts : Codable`

## struct `EvaluationRequest : Codable`

## struct `Event : Codable`

## struct `Evidence : Codable`

## enum `EvidenceKind : String, Codable, CaseIterable`

## struct `EvidenceRef : Codable`

## enum `EvidenceScope : String, Codable, CaseIterable`

## struct `FeedbackCreate : Codable`

## struct `FeedbackRecord : Codable`

## enum `FeedbackSubjectKind : String, Codable, CaseIterable`

## struct `FrameRequest : Codable`

## struct `FrameRequestBatch : Codable`

## enum `FrameRequestCleanupState : String, Codable, CaseIterable`

## struct `FrameRequestDelivery : Codable`

## struct `FrameRequestEnvelope : Codable`

## struct `FrameRequestPromotion : Codable`

## enum `FrameRequestState : String, Codable, CaseIterable`

## struct `FrameRequestStateUpdate : Codable`

## struct `Geolocation : Codable`

## struct `GoalDetailProjection : Codable`

## struct `GoalMetric : Codable`

## struct `GoalOriginWorkIntent : Codable`

## struct `GoalProgressEvent : Codable`

## enum `GoalProgressEventKind : String, Codable, CaseIterable`

## struct `GoalResponse : Codable`

## enum `GoalSource : String, Codable, CaseIterable`

## enum `GoalStatus : String, Codable, CaseIterable`

## enum `GoalType : String, Codable, CaseIterable`

## struct `GoalUpdate : Codable`

## struct `Insight : Codable`

## struct `InterventionCreate : Codable`

## struct `InterventionRecord : Codable`

## enum `InterventionSurface : String, Codable, CaseIterable`

## enum `LedgerWriteReason : String, Codable, CaseIterable`

## struct `LiveSummaryPreview : Codable`

## struct `McpApiKeyCreated : Codable`

## struct `McpOauthGrantsResponse : Codable`

## struct `MemoryCaptureContext : Codable`

## enum `MemoryCategory : String, Codable, CaseIterable`

## struct `MemoryDB : Codable`

## struct `MemoryEditResponse : Codable`

## enum `MemoryItemStatus : String, Codable, CaseIterable`

## enum `MemoryKind : String, Codable, CaseIterable`

## enum `MemoryLayer : String, Codable, CaseIterable`

## struct `MemoryRevertRequest : Codable`

## enum `MemorySubjectScope : String, Codable, CaseIterable`

## struct `NormalizedContextMatch : Codable`

## struct `NormalizedContextSnapshot : Codable`

## struct `NoteClaim : Codable`

## struct `NoteEvidenceRef : Codable`

## struct `OpenLoopDescriptor : Codable`

## enum `OpenLoopKind : String, Codable, CaseIterable`

## struct `OpenLoopSnapshot : Codable`

## enum `OpenLoopStatus : String, Codable, CaseIterable`

## struct `OutcomeCreate : Codable`

## struct `OutcomeRecord : Codable`

## struct `Participant : Codable`

## struct `PluginResult : Codable`

## struct `ProactivityFeedItem : Codable`

## struct `ProactivityFeedResponse : Codable`

## struct `ProactivityOutcomeRequest : Codable`

## struct `ProactivityOutcomeResponse : Codable`

## struct `ProactivityTarget : Codable`

## struct `ProjectedActionItem : Codable`

## struct `ProjectedEvent : Codable`

## struct `ProjectedSection : Codable`

## struct `ProjectedStructure : Codable`

## struct `ProjectionProvenance : Codable`

## struct `Recommendation : Codable`

## enum `RecommendationSubjectKind : String, Codable, CaseIterable`

## struct `RecordAudioPartial : Codable`

## enum `RecordedClock : String, Codable, CaseIterable`

## struct `RecordingPiece : Codable`

## struct `ReminderIntent : Codable`

## struct `ReminderOrigin : Codable`

## struct `ScreenActivityRow : Codable`

## struct `ScreenActivitySyncRequest : Codable`

## struct `ScreenActivitySyncResponse : Codable`

## struct `ScreenTaskGateRequest : Codable`

## struct `ScreenTaskGateResponse : Codable`

## struct `Section : Codable`

## struct `ShortlistEligibility : Codable`

## struct `SnapshotReceipt : Codable`

## struct `StorefrontCapChoice : Codable`

## struct `StorefrontCurrent : Codable`

## struct `StorefrontPrice : Codable`

## struct `StorefrontResponse : Codable`

## struct `StorefrontTier : Codable`

## struct `StorefrontUsage : Codable`

## struct `Structured : Codable`

## enum `SubjectAttribution : String, Codable, CaseIterable`

## struct `SummaryTaskReference : Codable, Sendable`

## struct `TaskCancelCandidate : Codable`

## struct `TaskChangePayload : Codable`

## struct `TaskCompleteCandidate : Codable`

## struct `TaskCreateCandidate : Codable`

## struct `TaskCreatePayload : Codable`

## struct `TaskDue : Codable`

## enum `TaskIntelligenceFeedbackAction : String, Codable, CaseIterable`

## enum `TaskIntelligenceFeedbackReason : String, Codable, CaseIterable`

## enum `TaskIntelligenceOutcomeCode : String, Codable, CaseIterable`

## struct `TaskOriginWorkIntent : Codable`

## enum `TaskOwner : String, Codable, CaseIterable`

## enum `TaskPriority : String, Codable, CaseIterable`

## enum `TaskStatus : String, Codable, CaseIterable`

## struct `TaskSupersedeCandidate : Codable`

## struct `TaskUpdateCandidate : Codable`

## struct `TaskWorkflowControl : Codable`

## enum `TaskWorkflowMode : String, Codable, CaseIterable`

## struct `TranscriptSegment : Codable`

## struct `Translation : Codable`

## struct `WhatMattersNowProjection : Codable`

## struct `WorkIntentReceipt : Codable`

## struct `Workstream : Codable`

## struct `WorkstreamCreateCandidate : Codable`

## struct `WorkstreamDetailProjection : Codable`

## struct `WorkstreamEvent : Codable`

## struct `WorkstreamEventCreate : Codable`

## enum `WorkstreamEventKind : String, Codable, CaseIterable`

## struct `WorkstreamProposal : Codable`

## struct `WorkstreamProposalOutput : Codable`

## enum `WorkstreamSensitivity : String, Codable, CaseIterable`

## enum `WorkstreamStatus : String, Codable, CaseIterable`

## struct `WorkstreamUpdate : Codable`

## struct `OmiApiClient`

Shared client configuration for the generated async API funcs.

## enum `OmiApiError : Error`

Errors thrown by the generated client funcs.
