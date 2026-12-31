# `types.ts`

<small>`shared/types.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/shared/types.ts)</small>

## type `SignGloss =`

## type `TranslationResult =`

## type `CaptureSource =`

## type `TranscriptSegment =`

## type `BackendSegment =`

## type `ListenEvent =`

## type `TranscriptLine =`

## type `ConversationPayload =`

## type `ChatCitation =`

## type `ChatAttachment =`

## type `ChatMessage =`

## type `SyncSegment =`

## type `ConversationSyncPatch =`

Outbox transition persisted via updateLocalConversationSync.

## type `LocalConversation =`

## type `ListenStartArgs =`

## type `WaveformSource =`

## type `OmiOverlayApi =`

## type `OverlayVisibility =`

Overlay window state broadcast to all renderers. `active` = visible & focused.

## type `BarChatMessage =`

## type `BarChatState =`

## type `BarShowPayload =`

## type `BarUsageLimitPayload =`

## type `VoiceHubBarState =`

## type `OmiBarApi =`

Renderer bridge for the top-edge bar window (see main/bar/window.ts).

## type `GlowPaint =`

## type `GlowShowPayload =`

## type `OmiGlowApi =`

Renderer bridge for the halo window (see main/glow/glowWindow.ts).

## type `RecordHotkeyState =`

## type `UpdateCheckResult =`

## type `PickedChatFile =`

## type `OmiBridgeApi =`

## type `CodingAgentInfo =`

## type `CodingAgentRunArgs =`

## type `CodingAgentTestResult =`

## type `CodingAgentAuthStatus =`

Whether the built-in Claude Code agent has usable credentials.

## type `CodingAgentStartAuthResult =`

Outcome of the Claude Code sign-in flow.

## type `CodingAgentResult =`

## type `AgentCliDetection =`

Whether an external agent's CLI is on PATH (Settings → Agents status).

## type `CodexKeyStatus =`

Per-agent detection for the three external CLIs (Claude Code is built in).
Whether a Codex OpenAI API key is stored (never carries the key itself).

## type `CodexKeyResult =`

## type `MainChatSendArgs =`

## type `VoiceHubRecordTurnArgs =`

## type `VoiceHubRecordTurnResult =`

## type `VoiceHubSeedContextArgs =`

## type `VoiceHubSeedContext =`

## type `VoiceToolDeclaration =`

## type `VoiceToolExecuteArgs =`

## type `MainChatResult =`

## type `AgentThreadCardMsg =`

## type `ScreenFrameLite =`

## type `ScreenSynthState =`

## type `ScreenSynthRun =`

## type `ExportMemory =`

## type `MemoryExportResult =`

## type `IndexedFileRecord =`

## type `FileIndexStatus =`

## type `IndexedAppRecord =`

## type `AppUsageRecord =`

## type `UsageSettings =`

## type `KGNode =`

## type `KGEdge =`

## type `KnowledgeGraph =`

## type `RebuildResult =`

## type `LocalKGNode =`

## type `LocalKGEdge =`

## type `LocalKnowledgeGraph =`

## type `OnboardingGraphNode =`

## type `OnboardingGraphEdge =`

## type `KgSqlResult =`

## type `LocalKGStatus =`

## type `FileIndexDigest =`

## type `StickyNote =`

One readable Sticky Note (cleaned). `text` is never empty for returned notes.

## type `StickyNotesReadResult =`

## type `GmailSessionEmail =`

One email from the Gmail session reader — mirrors macOS `GmailEmail`.

## type `GmailSessionStatus =`

Connection status for the Gmail session connector, surfaced to Settings.

## type `GmailSessionFetchResult =`

Result of a Gmail session fetch. `ok:false` carries a reason in `error`.

## type `GoogleAccountInfo =`

## type `GoogleAccountConnectResult =`

## type `DriveFileInfo =`

## type `DriveSearchResult =`

## type `DriveDownloadResult =`

## type `XConnectorSession =`

{ apiBase, token } the renderer passes with each X IPC call (main has neither).

## type `XStatus =`

## type `XSyncResult =`

## type `XRunState =`

Live state of the (single) X import run, streamed over integrations:x:progress.

## type `OcrLine =`

## type `WindowInfo =`

Foreground window info from the Win32 side of the helper.

## type `RewindFrame =`

## type `RewindSearchGroup =`

## type `RewindSettings =`

## type `RewindCaptureDiagnostics =`

## type `RewindCaptureDirective =`

## type `RewindEmbeddingRow =`

## type `RewindEmbeddingVectorRow =`

## type `ConversationFolder =`

## type `ConversationSpeakerName =`

Per-conversation speaker naming (conversation_speaker_names row).

## type `LiveNote =`

A live meeting note (live_notes row) — AI-generated or manually authored.

## type `RescueSegment =`

## type `DbRecoveryStatus =`

## type `AssistantSettingsView =`

## type `InsightPayload =`

## type `InsightRecord = InsightPayload &`

## type `AiUserProfile =`

## type `AiProfileResult <T> =`

## type `FocusSessionRecord =`

## type `FocusSessionInput =`

## type `MemoryRecord =`

## type `MemoryInput =`

## type `ActionItemRecord =`

Who deleted a task. Mac stores free text; these are the values it emits.
One local action item (to-do/task). Every column except `embedding` is mapped.

## type `ActionItemInput =`

## type `StagedTaskRecord =`

## type `StagedTaskInput =`

Insert input for a staged task. `backendSynced` forced false by insertLocalStagedTask.

## type `SyncActionItem =`

## type `MarkSyncedResult =`

## type `TaskEmbeddingRow =`

{localId, embedding} pair for loading an in-memory embedding index.

## type `TaskRerank =`

One (backendId, newPosition) re-rank instruction from the scoring service.

## type `TaskOpFailure =`

## type `TaskCreateFields =`

## type `TaskUpdateFields =`

## type `TaskDashboardSlices =`

## type `MeetingSettings =`

## type `MeetingToastPayload =`

Payload for the meeting toast (rendered by the shared acrylic toast window).

## type `WhatsNewPayload =`

## type `GoalSuggestionCandidate =`

## type `GoalCandidate =`

## type `InsightSettings =`

Shared toast presentation and screen privacy preferences.

## interface `UiaNode`

## interface `UiSnapshotWindow`

## interface `AutomationPlan`

## interface `StepResult`

## interface `PlanRunResult`

## interface `VoiceTurnOutboxInput`

## interface `VoiceTurnOutboxEntry`

A durable voice_turn_outbox row (the shape listPendingVoiceTurns returns).
