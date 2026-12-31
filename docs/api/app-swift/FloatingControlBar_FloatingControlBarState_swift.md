# `FloatingControlBarState.swift`

<small>`FloatingControlBar/FloatingControlBarState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingControlBarState.swift)</small>

## struct `FloatingChatExchangePair : Equatable`

Message-id pair for one archived floating-bar exchange.
Content always resolves from `ChatProvider.messages` — these are viewport anchors only.

## struct `FloatingChatViewport : Equatable`

Session cursor over the shared chat timeline. Chrome + anchors live here;
transcript text lives in `ChatProvider.messages`.

## struct `FloatingChatExchange : Identifiable`

Thin view-model derived from provider messages for `AIResponseView`.
Not stored as source of truth on floating-bar state.

## enum `FloatingConversationSurface : Equatable`

## enum `FloatingConversationCloseIntent : Equatable`

Closing a visible surface is usually a user cancellation. A voice handoff is
different: it only collapses the typed surface before routing the already
admitted voice turn, so it must leave that turn's physical drivers and
reducer-owned lifecycle intact.

## enum `NotchHoverSurfacePolicy`

Hover is an idle-only notch presentation. Voice owns the same top-anchored
surface while recording, thinking, waiting, or speaking, so the two must
never animate their geometry or affordances at the same time.

## enum `NotchAgentMenuPresentation`

The compact idle notch has an explicit route to the main chat. Its expanded hover
surface shows actionable subagents when there are any, and always shows the shortcut
legend and capture controls — so hovering the notch is never a no-op.

The surface was previously agent-only because the rows it carried were duplicate entry
points into chat and settings (`FC-split-mutation-authority`). The legend is a
read-only reference and the capture toggles route through the single
`SystemCaptureControls` owner, so neither reintroduces a second authority.

## struct `FloatingBarNotificationContext : Equatable`

Hidden provenance carried with a floating-bar notification so follow-up
questions can explain where the notification came from without guessing.

## enum `FloatingBarNotificationQueuePolicy`

Pure decision for how a persistent card interacts with the notification
queue: a newcomer displaces it (the persistent card returns right after)
rather than queueing behind a card that has no timeout — otherwise one
un-acted persistent card would starve every later proactive notification.

## enum `FloatingBarNotchOnlyCardPolicy`

Decides whether a proactive card is delivered by the notch alone.

The bar grows to a 508pt panel to show a card. That panel is the right surface for
something the user has to act on, and the wrong one for a remark: it covers the top of
the screen unasked, for a sentence that could have simply been said.

So a card that is *actually spoken* keeps the notch collapsed and rides the response
glow instead. The panel stays the fallback for everything else, which is what makes
this safe to turn on — a card that would be silent is still shown, so nothing is
delivered to nobody.

Two cards always take the panel regardless: one carrying an action has buttons that
have to be reachable, and a persistent card is waiting on an explicit decision. Neither
can be answered by a glow.

## enum `FloatingBarNotificationAction : Equatable`

## enum `NotificationInteraction : String`

## struct `FloatingBarNotification : Identifiable, Equatable`

A custom in-app notification rendered directly below the floating bar.

## class `FloatingControlBarState : NSObject, ObservableObject`

### `switchAIDraft(to key: ChatDraftKey)`

Onboarding demos reuse the real floating window but must not overwrite the
user's normal notch draft. Switching scopes restores each independently.

### `markAIDraftSubmitted(_ text: String)`

### `clearSubmittedAIDraftIfUnchanged(_ text: String)`

### `setNotchHoverMenuOpen(_ open: Bool)`

### `dismissNotchHoverForVoicePresentation()`

Voice presentation owns the notch from recording through response playback.
Retaining hover state across that handoff leaves a stale morph underneath it.

### `currentAIMessage(from provider: ChatProvider?)`

Resolve the current answer from the shared provider timeline (or local override).
Provider-bound answers always win over `localAnswerOverride` so the shared
timeline remains source of truth once an answer id is anchored.

### `aiResponseText(from provider: ChatProvider?)`

### `hasProviderBackedAnswerContent(from provider: ChatProvider?)`

Provider-bound answer with visible content (text, contentBlocks, or resources).

### `shouldPresentEmptyResponseFailure(from provider: ChatProvider?)`

Post-send empty-response path: only fail when there is no provider-backed
answer and no visible content. Never treat a bound provider answer as a
failure (calling `setLocalAnswerOverride` would clear the answer id).

### `viewportDisplayResources(from provider: ChatProvider?)`

Resources visible in the floating/notch viewport — only those owned by
viewport-anchored message ids (INV-6: no orphan historical artifacts).

### `derivedChatHistory(from provider: ChatProvider?)`

Build archived exchanges as a thin view-model from ids + provider messages.

### `syncedShareMessageIds(from provider: ChatProvider?)`

Synced message ids for share/rate, in chat order.

### `beginTurn(clientTurnId: String)`

### `clearCurrentAnswerAnchors()`

Clear the current answer/question cursor without archiving or wiping prior exchanges.

### `bindAnswerMessage(_ message: ChatMessage)`

### `bindQuestionMessageId(_ messageId: String?)`

### `setLocalAnswerOverride(_ message: ChatMessage?)`

Ephemeral UI-only answer (usage limit, busy, synthetic errors with no
provider message). Not for provider-backed answers — those must
`bindAnswerMessage` instead. Setting a non-nil override drops the answer
id so the ephemeral message is visible; if an answer id is later bound
while an override remains, `currentAIMessage` prefers the provider.

### `appendLocalAnswerText(_ text: String)`

### `replaceLocalAnswerText(_ text: String)`

### `archiveCurrentExchange(using provider: ChatProvider?)`

Archive the current exchange as message-id anchors (not ChatMessage copies).

### `clearViewport()`

### `markConversationActivity(at date: Date = Date())`

### `present(_ surface: FloatingConversationSurface)`

### `leaveAgentSurface()`

### `hideConversationSurface()`

### `reportContentHeight(_ height: CGFloat, for surface: FloatingConversationSurface)`

### `measuredContentHeight(for surface: FloatingConversationSurface)`

### `resetMeasuredContentHeight(for surface: FloatingConversationSurface)`

### `clearVisibleConversation(cancelInFlightWork: Bool = true)`

## class `PTTBarPresenter`

### `apply(_ projection: VoiceTurnUIProjection)`

## extension `ChatContentBlock`
