# `FloatingControlBarWindow.swift`

<small>`FloatingControlBar/FloatingControlBarWindow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingControlBarWindow.swift)</small>

## extension `Duration`

## class `FloatingControlBarWindow : NSPanel, NSWindowDelegate`

NSPanel subclass for the floating control bar.

Using a non-activating panel lets the Ask Omi shortcut focus the floating bar
without surfacing the main Omi window when the app is already running.

### `applySurfaceLevel()`

Reasserts the bar's always-on-top overlay chrome, yielding only the
window *level* while one of our own menus is open (menus render at
.popUpMenu and must stay clickable). hidesOnDeactivate is written every
pass so a later AppKit/default restore cannot hide the notch on deactivate.

### `handleEscapeKey()`

### `performSpacesTransitionGrowIn()`

### `closedSurfaceSize(usesNotchIsland: Bool, screen: NSScreen? = nil)`

The whole closed-conversation surface: the notification card, the PTT
status banner, and the idle/listening/thinking island *composed*, never
substituted for one another. The banner stacks under the chrome and above
the card, so a card that is up while a "too short" hint fires needs both
budgets — returning the bare hint surface both narrowed the card to
`notchExpandedWidth` and clipped its body off the bottom.

### `automationSimulateNotchPointer(inside: Bool)`

### `updateNotchPointerFromGlobalMouse()`

### `openNotchHoverMenuUntilExit()`

### `automationAcceptsMouseHit(inContentPoint point: NSPoint)`

Non-production diagnostics seam for the `debug_hit_probe` bridge action.

### `acceptsMouseHit(inContentPoint point: NSPoint)`

### `settlePendingSurfaceFloorReconcile()`

Run the queued reconcile now instead of on the next turn. Tests use it
to assert the settle-point contract without waiting on the main queue.

### `surfaceFloorWindowSize()`

The glow-inflated window size the live closed state requires.

### `enforceSurfaceFloor(reason: String)`

### `focusInputField()`

### `findTextView(in view: NSView)`

### `closeAIConversation(intent: FloatingConversationCloseIntent = .userDismissal)`

### `updateRecordingState(isRecording: Bool, duration: Int, isInitialising: Bool)`

### `showAIConversation()`

### `leaveAgentConversation()`

### `clearVisibleConversationFromUI()`

### `cancelInputHeightObserver()`

### `updateAIResponse(type: String, text: String)`

### `resizeForHover(expanded: Bool)`

### `resizeForAgentSwitcher(visible: Bool)`

Gives the subagent switcher enough room to unfurl into a centered
stacked list without opening the full chat surface.

### `settleNotchAgentSwitcherCollapse()`

### `setPillAgentListVisible(_ visible: Bool)`

Hover-driven agent list open/close for displays without a notch —
the pill-mode analog of the notch hover menu. Opens when the pointer
enters the pill, collapses when it leaves (see
`schedulePillAgentListCollapse`), and also closes on esc, click-away,
selecting an agent, or the last agent ending.

### `schedulePillAgentListCollapse()`

Collapse the pill agent list shortly after the pointer leaves it.
Delayed with a global-mouse recheck because SwiftUI hover events
flicker while the window resizes underneath the cursor.

### `resizeForPTTState(expanded: Bool)`

Resize window for PTT state (expanded when listening, compact circle when idle)

Keep a mounted notification visible while the voice surface changes size.

### `pushToTalkSurfaceSize(expanded: Bool)`

The closed surface a Push-to-Talk transition should take: the bare voice
island, grown to keep any mounted notification card whole.

### `syncActiveIsland()`

Size the notch to fit the "thinking" indicator (active width) while a PTT
query is being processed, then collapse it back once the response takes
over. Voice listening and the open conversation surface own sizing while
they are active, so this defers to them.
Single authority for the pill ↔ notch-island morph across the active PTT
lifecycle (idle pill → listening → thinking → answering → idle pill).
Called whenever any active flag changes. Because notchModeEnabled is
active-aware, this engages the island on external monitors too.

### `playNotchRevealAnimation()`

Pop the notch in from a near-zero scale the first time it is revealed via
Push-to-Talk (it stays hidden at launch on notched displays).

### `retractIntoNotch(then completion: @escaping () -> Void)`

Mirror of the reveal: shrink the island back into the camera housing,
then order the window out. Non-notch surfaces (and Reduce Motion) skip
straight to the completion.

### `showNotification(_ notification: FloatingBarNotification, animated: Bool = true)`

### `dismissNotification(animated: Bool = true, resize: Bool = true)`

### `resizeToClosedSurface(animated: Bool = true)`

Resize to the composed closed surface without touching presentation
state. Escape hatch for callers that mutate notification or conversation
state directly (replacement swaps, owner resets) and must land the window
on the surface the new state implies.

### `normalizeForTemporaryShow()`

Restore the compact pill size when we temporarily surface the bar outside
of an active hover, notification, voice session, or AI conversation.

### `resetPosition()`

### `restoreDurableBarIfAppKitOrderedItOut()`

### `windowDidChangeScreen(_ notification: Notification)`

A floating panel can move between displays when macOS changes Spaces or
reassigns windows, without emitting a display-configuration change. Keep
the SwiftUI presentation flag and frame in lockstep with the panel's
actual screen so an idle bar cannot render as the legacy pill inside a
notch-sized window (which is visually hidden by the camera housing).

### `windowDidResignKey(_ notification: Notification)`

### `windowWillResize(_ sender: NSWindow, to frameSize: NSSize)`

### `windowDidResize(_ notification: Notification)`

### `finishUserResponseResize()`

## enum `VoiceOwnerBoundDispatch <Value: Sendable>: Sendable`

## enum `TypedOwnerBoundDispatch <Value: Sendable>: Sendable`

## enum `OwnerBoundNotificationPresentationResult : Equatable`

## class `FloatingControlBarManager`

### `openAgentChatFromTimeline(agentID: UUID, completion: ((Bool) -> Void)? = nil)`

### `leaveActiveAgentSurfaceFromPillDismiss()`

Called when a pill is dismissed while it is the one shown in the Ask Omi
surface. Leaves the agent surface so conversationSurface resets instead
of dangling as .agent(id) for a removed pill. (Codex P2 — clear active
chat when dismissing a pill.)

### `snooze(for duration: TimeInterval)`

Hide the bar for the given duration. This is a statement about the BAR only:
notifications keep flowing and present via the temp-show path (card pops over the
hidden bar, then the bar re-hides). It used to also drop the queue and gate all
proactive delivery, which silently muted an hour of movie-watching after one
right-click on "Disable for 2 hours".

### `endSnooze()`

Clear snooze state; the bar becomes visible again if the user preference is enabled.

### `resetOwnerProjection()`

### `setup(appState: AppState, chatProvider: ChatProvider)`

Create the floating bar window and wire up AppState bindings.

### `retryReachError()`

### `dismissReachError()`

### `closeAskOmiForAutomation(wait: Bool = true)`

### `automationFloatingBarChatSnapshot(limit: Int)`

### `seedSubagentsForAutomation(count: Int)`

### `openSeededSubagentForAutomation(index: Int, wait: Bool = true)`

### `backFromSubagentForAutomation(wait: Bool = true)`

### `presentForLaunch(context: FloatingBarLaunchContext)`

Apply the product-level launch presentation policy.

Normal signed-in Desktop launch must show the floating bar when enabled;
deferred reveal is reserved for explicit opt-in contexts such as onboarding
or a future minimal mode.

### `showDeferredUntilFirstPushToTalk()`

Opt-in presentation for contexts where the notch should stay hidden until
the user's first Push-to-Talk press (which calls `show()`).

### `show()`

Show the floating bar and persist the preference.

### `hide()`

Hide the floating bar and persist the preference.

### `showTemporarily()`

Show the floating bar temporarily without changing the user's persisted preference.
Used when browser tools activate so the bar stays visible above Chrome.

### `isCurrentNotification(_ notificationID: UUID)`

A feedback task may outlive the card that launched it. Callers use this
main-actor check before entering the asynchronous mutation and again before
dismissal; the feedback actor remains the owner and generation authority.

### `focusBarWindowForTextEntry()`

### `dismissCurrentNotification()`

### `notificationBarHoverChanged(_ hovering: Bool)`

### `feedbackIdentity(forContinuityKey key: String?)`

### `notificationDetail(forContinuityKey key: String?)`

### `flushQueuedNotificationsIfPossible()`

### `cancelChat(keepVoiceAlive: Bool = false, stopProvider: Bool = false)`

Detach the floating UI from any in-flight chat streaming.

### `reobserveStreamingTurnIfNeeded(in barWindow: FloatingControlBarWindow)`

After mid-stream close → restore, re-bind the floating viewport to the
still-streaming provider turn so answer text/blocks keep updating.

### `toggle()`

Toggle visibility.

### `toggleAIInput()`

Toggle for the retired typed-input panel: collapsing an open
conversation still works, but opening now routes to the main app —
the floating bar no longer offers typing.

### `openAIInput()`

Open the floating conversation surface. Harness/automation-only entry:
every user-facing typed-input path now opens the main app instead.
"Ask Omi" lands in the main chat. The notch is not a text surface: it shows answers,
notifications and agent pills, and typed conversation belongs to the main window. This used to
open a composer inside the notch.

### `submitSpokenCommand(_ command: String, request: HandsFreeRequest? = nil)`

Send a follow-up query in the existing AI conversation (used by PTT follow-up).
Submit a hands-free spoken command: the answer is rendered in the bar *and* spoken,
and a second command continues the same conversation instead of opening a new one.

Separate from push-to-talk, which presents `.voiceOnly` and owns a `VoiceTurnID` for
the whole recording lifecycle. A wake word owns no turn — the words were already
transcribed by the time it fires — so it uses the visible surface.

### `submitHandsFreeCommand(_ command: String, request: HandsFreeRequest)`

### `openNotificationAsChat(_ notification: FloatingBarNotification)`

### `notificationDidRender(_ notification: FloatingBarNotification)`

### `mainChatSurfaceReference()`

### `realtimeVoiceSurfaceReference()`

### `kernelVoiceContextSnapshot()`

### `cancelActiveRealtimeChatLaneInvocation()`

### `refreshKernelJournal(surface: AgentSurfaceReference)`

### `hasMaterializedAgentCompletion(pillID: UUID, runID: String?)`

Read the projected journal receipt for one pill/run without exposing its
prompt or final output. AgentPills uses this as the durable half of the
completion invariant; its local terminal message alone is not enough to
prove that the next PTT turn can retrieve the child result.

### `recentNotchCardVoiceContext()`

Provenance for the most recent notch card, for a voice turn that did not come from
tapping it.

Speaking right after a card appears is a follow-up about that card — "what did you
mean by that?" — but the voice path never armed `pendingNotificationContext` because
that is only set by an explicit tap. This reads the same owner-scoped, TTL-bounded
store without consuming it, so a later tap still behaves normally.

Whether the utterance is actually about the card is the model's call, not ours —
deciding that in Swift would be a second classifier.

### `resizeForPTT(expanded: Bool)`

Resize the floating bar for PTT state changes.

### `clearPendingNotificationContext()`

## struct `NotificationProjectionSnapshot : Equatable`

## struct `AutomationState`

## extension `FloatingControlBarWindow`

### `resizeToResponseHeightPublic(animated: Bool = false)`

### `resizeForActiveAgentChatPublic(pillID: UUID? = nil, animated: Bool = false)`

### `resizeForMainInputAfterAgentExit()`

Resize the window to the normal Ask Omi input height after exiting an
agent surface to `.mainInput`. Cancels the response-height observer and
installs the input-height observer so non-Notch displays preserve the
pill-mode "back to Omi chat" behavior instead of using Notch row navigation.

### `savePreChatCenterIfNeeded()`

Save the current center point so closeAIConversation can restore position.
Only saves if preChatCenter is not already set (avoids overwriting during follow-ups).
If a close/restore animation is in flight (pendingRestoreFrame is set), snaps the
window to that target first so the saved center reflects the true pill position,
not an intermediate animation frame.
In non-draggable mode, always snaps to the fixed default position so the saved
center is always the canonical top-center default, never a drifted value.

### `cancelPendingDismiss()`

Invalidates any in-flight windowDidResignKey dismiss animation so a new PTT
query won't be immediately closed by a stale completion block.
