# `ChatProvider.swift`

<small>`Providers/ChatProvider.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider.swift)</small>

## struct `ChatLegacyCompatibilityMetadata : Equatable`

## enum `ChatLegacyPageCollector`

## enum `ChatLegacyImportChronology`

## struct `Entry <Row>`

## struct `ChatRunAccountingPolicy : Equatable`

## struct `OwnerIsolationKernelProbeReceipt : Equatable`

## enum `OwnerIsolationKernelProbe`

## extension `UserDefaults`

## struct `ToolCallInput : Equatable`

Structured tool input for inline display

## struct `AgentTimelineRef : Equatable`

A block of content within an AI message (text or tool call indicator)
Stable identity for opening a background agent from the chat timeline.
Prefer `sessionId` / `runId` for kernel hydrate; `pillId` is the UI cache key.

## struct `AgentTimelineHydratePreference : Equatable`

Pure ordering for open-by-id hydrate (unit-testable without kernel I/O).

## enum `Key : Equatable`

## enum `AgentTimelineOpenFeedback`

Applies timeline open result to card unavailable UI (unit-testable).

## struct `ConversationLinkActionItem : Equatable`

## enum `ChatContentBlock : Identifiable`

## enum `ToolCallStatus : CaseIterable`

## class `ChatResponseMetrics : @unchecked Sendable`

### `markFirstOutputIfNeeded()`

### `markGenerationStartedIfNeeded()`

### `recordToolResult(name: String, result: String)`

### `recordToolRequested(name: String)`

### `snapshot()`

## struct `Snapshot`

## class `ChatToolTraceInputStore : @unchecked Sendable`

### `record(id: String, inputJson: String, started: ContinuousClock.Instant = .now)`

### `take(id: String)`

## struct `Entry`

## struct `ChatMessage : Identifiable`

A single chat message

## struct `ChatQuestionCardSelection : Sendable`

IDs are the only caller-provided inputs for a suggestion selection. The
kernel derives all visible reply content transactionally.

## struct `ChatQuestionCardContinuation : Sendable`

Receipt for resuming an already-admitted question reply after an app crash.

## extension `ChatMessage`

## extension `ChatContentBlock`

## enum `ChatSender : Equatable`

## enum `ChatTurnOwner : Equatable`

### `canInterrupt(_ activeOwner: ChatTurnOwner)`

## extension `ChatMessage`

## struct `Citation : Identifiable`

A citation referencing a source conversation or memory

## enum `CitationSourceType`

## enum `ChatMode : String, CaseIterable`

Controls whether the AI agent can perform write actions (Act) or is restricted to read-only (Ask)

## enum `ChatSystemPromptStyle`

## enum `RealtimeChatLaneError : Error`

## struct `RealtimeChatLaneInvocationGate : Equatable`

### `accepts(_ invocationID: String)`

## struct `RealtimeChatLaneInterruptBinding : Equatable`

Binds a voice companion query to one bridge request id so a delayed interrupt
cannot cancel a later typed chat turn.

## class `ChatProvider : ObservableObject`

### `resetMessagesPagination()`

Reset history-pagination state. Must accompany every clear/replace of
`messages` outside `loadDefaultChatMessages`, which sets both fields from a
fresh fetch.

### `warmupBridge()`

Pre-start the active bridge so the first query doesn't wait for process launch

### `invalidateAgentSurface(surface: AgentSurfaceReference)`

Drop a cached agent surface so the next query recreates it with fresh prompt context.

### `testPlaywrightConnection()`

Test that the Playwright Chrome extension is connected and working.
Ensures the bridge is started (restarting if needed to pick up new token),
then sends a lightweight test query that triggers a browser_snapshot tool call.

### `ensureBridgeStartedForKernel()`

Ensure the shared agent daemon is started (restarts only after process death).

### `mainChatRuntimeChatId()`

### `prepareRealtimeVoiceContextSnapshot()`

Publishes realtime inputs through the same typed kernel source path used
by main chat, then returns the kernel's exact surface renderer. Realtime
never selects, concatenates, or re-renders source material itself.

### `cancelActiveRealtimeChatLaneInvocation()`

Revokes only the exact voice companion query. The gate remains occupied
until that query unwinds, so its interrupt cannot touch a newer typed turn.

### `switchBridgeMode(to mode: BridgeMode)`

Switch between bridge modes (Omi AI via piMono, or user's Claude OAuth)

### `startClaudeAuth()`

Start Claude OAuth authentication (Mode B)
Opens the OAuth URL (provided by the bridge) in the default browser.
The bridge handles the full OAuth flow: local callback server, token exchange,
credential storage, and ACP subprocess restart.

### `connectClaude()`

Settings' Connect Claude. Since the July change that stopped opening the
browser mid-turn, this is the only control that asks the runtime for a
sign-in URL and opens it.

### `handleClaudeAuthRequired(methods: [[String: Any]], authUrl: String?)`

### `handleClaudeAuthSuccess()`

### `markClaudeAuthSucceeded()`

Record the result of an explicit OAuth flow without probing Claude's
Keychain item. The bridge owns that credential and the success event is
the authoritative signal for this process.

### `queryValue(_ name: String)`

### `checkClaudeConnectionStatus()`

Check whether a cached Claude OAuth token exists in the local config.

This is a passive settings refresh. Claude Code's Keychain item belongs to
another application, so probing it with `/usr/bin/security` here can show
a login-keychain password sheet as soon as Settings appears. An explicit
connect flow owns any credential request instead.

### `disconnectClaude()`

Disconnect from Claude: clear OAuth token, switch back to free mode via serialized path

### `loadMoreMessages()`

Load more (older) messages for the main chat

### `labBuildSystemPrompt(floatingPrefix: String, mainTemplate: String)`

Build a system prompt for the Chat Lab using a custom template but real user context.

### `labRunQuestion(question: String, systemPrompt: String, labSessionId: String)`

Run a single question through the agent bridge for Chat Lab evaluation.
Uses a unique session key so it doesn't interfere with the real chat.

### `initialize()`

Initialize chat: load the main chat messages

### `initializeVisibleMessages()`

Load the chat state that is directly visible in Dashboard/Chat without warming prompt-only context.

### `warmupPromptContext()`

Warm local prompt context used by first send / bridge startup.

### `retryLoad()`

Retry loading after a failure — clears error state and re-runs initialize

### `discoverClaudeConfig()`

Discover CLAUDE.md for Settings reference only, plus skills for the compact agent catalog.

### `getDisabledSkillNames()`

Get the set of explicitly disabled skill names from UserDefaults

### `setDisabledSkillNames(_ names: Set<String>)`

Save the set of disabled skill names to UserDefaults

### `loadDefaultChatMessages()`

Load the kernel-owned default-chat journal. The backend is consulted only
by the bounded, checkpointed legacy importer on first migration.

### `stopAgentBridgeIfStarted()`

### `stopAgentBridgeAfterSessionInvalidation()`

### `refreshJournalProjection()`

Activation/notification is only a wakeup. Ordered range replay in
KernelTurnProjection is the sole source of new or updated messages.

### `canInterruptActiveTurn(owner: ChatTurnOwner)`

Stop the running agent, keeping partial response

### `stopAgent(owner: ChatTurnOwner)`

### `mainChatSurfaceReference()`

### `realtimeVoiceSurfaceReference()`

PTT is a realtime projection of the selected main chat, never a second
chat. Retain the exact external reference so the runtime resolves the
canonical main-chat conversation for non-default chats and app scopes.

### `resetJournalProjection(surface: AgentSurfaceReference)`

### `addAttachments(_ attachments: [ChatAttachment])`

Stage attachments for the next message and kick off background upload.
Caps the total at `kMaxChatAttachments` (matches Flutter's 4-file limit).

### `removePendingAttachment(id: String)`

### `stageComposerReference(_ reference: ChatComposerReference)`

Stage a source in the one main-chat composer. Re-selecting the same
source replaces its display metadata rather than creating duplicate
chips, and never changes the current draft or submits a turn.

### `removeComposerReference(id: String)`

### `hasChatFirstMainChatCapability()`

Question-card controls are only live on a completed assistant turn at
the conversation tail. A later user response retires its choices.
Whether the server-owned chat-first capability is currently projected for
main chat. A question card renders its options either way; this decides
whether they are pressable or dimmed (`QuestionCardView.isCapabilityAvailable`).

### `selectQuestionCardOption(questionID: String, optionID: String)`

The click is immediately sent through the normal single-send lock; the
kernel owns validation and derives the persisted user reply.

### `chatFirstMaterializationContext()`

Root-only prompt materialization is inert until this main-chat surface
has a current server capability projection.

### `pendingChatFirstMaterializationReceipts()`

### `runChatFirstFixtureTaskCardProbe()`

Local/offline E2E probe for the ordinary authorized block-rendering path.
It reserves canonical journal rows before invoking the fixture, so a
successful probe proves the real executor and projection paths.

### `presentOnboardingOpener()`

Compose and present the personalized opener the instant the Chat tab
appears after onboarding. Composed synchronously from locally-known
facts (name, listening mode, cached suggestion chips) so it is instant
and never blank; today's calendar, if connected, enriches it a moment
later without ever blocking the first paint.

### `dismissOnboardingOpener()`

Hide the opener once the user sends their first message.

### `restoreComposerAfterFailedTurn(_ prompt: String, turnOwner: ChatTurnOwner)`

Put a failed turn's prompt back in the composer it came from, so the
reader still has what they typed. Never overwrites live typing: a
non-empty composer means they have moved on, and their text wins.

### `appendDiscoveryCard(title: String, summary: String, fullText: String)`

Add a tool call indicator to a streaming message
Append a discovery card block to the last AI message in the chat

### `recoverFromError()`

User tapped the primary CTA on a `ChatErrorCard`. Dispatches to
the matching recovery action and clears `currentError`.

Every `ChatErrorRecoveryAction` case is wired to a concrete
handler. Implementations are deliberately minimal: each one
performs the smallest useful action that points the user at the
fix path.

- `.retry`: re-issue the last failed prompt.
- `.dismiss`: clear without further action.
- `.signIn`: start the same desktop Google OAuth flow used by the
normal sign-in screen, then refresh account-scoped usage gates.
- `.installRuntime`: open `https://nodejs.org/` so the user can
install Node before the bridge can spawn.

### `dismissCurrentError()`

User tapped the dismiss "x" on a `ChatErrorCard`. Clears the
card without firing any recovery action. Used when the user
wants to acknowledge the error and move on without retrying.

### `clearChat()`

Clear the main chat's messages

### `selectApp(_ appId: String?)`

Select a chat app and load its main chat

### `automationSwapTestOwner(ownerBId: String, probeQuery: String)`

Test-bundle-only owner swap: clear kernel state for owner A, apply a synthetic
owner-B override (without rewriting Firebase `auth_userId` / tokens), and run
one main-chat probe turn under a QueryTracer context.

### `automationRestoreTestOwner()`

Undo automationSwapTestOwner: clear the owner override (and heal a legacy
synthetic auth_userId if an older build left one). Safe no-op when no swap
is active. Harnesses must call this after the owner suite (and may call it
defensively pre-run).

### `automationClearOwnerSurfaceState(chatId: String = "default")`

Clear kernel `main_chat` turns for the active owner (continuity harness hygiene).

### `clearOwnerSurfaceStateForAuthorizedHarness(chatId: String = "default")`

Performs the owner-scoped control clear after a non-production automation
entrypoint has established eligibility.

### `automationKernelTurnTail(limit: Int = 8)`

Read-only kernel `main_chat` turn tail for continuity harness evidence.

## enum `BridgeMode : String`

## struct `ClaudeConfigResult : Sendable`

Results from background Claude config discovery

## struct `SpawnedAgentPillProjection : Equatable, Sendable`

## enum `ClearedChatProviderMove`
