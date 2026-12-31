# `ChatFirstRoute.swift`

<small>`MainWindow/ChatFirst/ChatFirstRoute.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/ChatFirstRoute.swift)</small>

## enum `ChatFirstRoute : Hashable, Codable, Sendable`

Chat-first navigation deliberately does not reuse the legacy sidebar's raw
integer values. The legacy adapter below is the only compatibility boundary
while both shells are live.

## extension `ChatFirstRoute`

## struct `DailyRecapRouteRef : Hashable, Codable, Sendable`

Identity for a recap route: which record, which day. Both are stable wire
values, so the persisted route survives a relaunch and the page it opens
can re-fetch (or fall back) from them alone.

## enum `ChatFirstMorePage : String, CaseIterable, Codable, Hashable, Sendable`

## enum `ChatFirstPendingFocus : Equatable, Sendable`

## enum `ChatFirstDiscussionContext : Equatable, Sendable`

A route-safe, strongly typed origin for the one normal user turn created
by a page's "Discuss in Chat" affordance. Pages never construct model
prompts from display strings or pass raw URLs into Chat.

## class `ChatFirstShellNavigation : ObservableObject`

### `handleEscapeNavigation()`

### `closeGoals()`

Goals' Back, and Esc on it: to the page that opened Goals, or Chat when there was none.

### `selectMore(_ page: ChatFirstMorePage)`

### `closeMorePage()`

Settings' Back, and Esc on it: to the page that opened it, or Chat when there was none.

### `open(focus: ChatFirstPendingFocus)`

Used by a typed rich-Chat link. Unlike direct navigation it carries the
focus until the destination calls `acknowledgeFocus` after visible load.

### `openDailyRecap(_ ref: DailyRecapRouteRef)`

Opens the day's recap page from a recap row (Chat transcript or Activity).
The route records the primary surface the reader came from, so the page's
back chevron returns there instead of always bouncing to Chat.

### `closeDailyRecap()`

The recap page's back chevron, and Escape while on it: back to the surface
that opened the recap, or Chat when that surface is gone.

### `beginGoalLinkResolution()`

A Goal link validates asynchronously before it opens a typed focus. The
root navigation owner fences overlapping link validations so a late result
cannot replace the route selected by a newer link request.

### `isCurrentGoalLinkResolution(_ generation: UInt)`

### `completeGoalLinkResolution(goalID: String, generation: UInt)`

### `beginConversationLinkResolution()`

A conversation detail fetch can outlive the user's current route. The
generation belongs to the root navigation owner so a late response
cannot pull the user back to Conversations after a newer selection.

### `isCurrentConversationLinkResolution(_ generation: UInt)`

### `discuss(_ context: ChatFirstDiscussionContext, using chatProvider: ChatProvider)`

Routes first, then records exactly one ordinary main-Chat user turn.
`ChatProvider` remains the single journal owner; navigation stores no
transcript copy or separate session identity.

### `acknowledgeFocus(_ focus: ChatFirstPendingFocus)`

### `markRouteVisible(_ destination: ChatFirstRoute)`

Called by the mounted destination, never by the navigation command. This
gives the non-production bridge an exact-target-visible acknowledgement
without persisting a second navigation state or emitting entity data.

### `toggleSidebar()`

### `setSidebarCollapsed(_ isCollapsed: Bool)`

### `selectLegacyDestination(_ item: SidebarNavItem)`

Compatibility boundary for existing automation names and page callbacks.
No Chat-first route is represented by a legacy raw index internally.

## struct `ChatFirstCapabilitySample : Equatable`

An immutable per-root sampling result for the server-owned chat-first
capability. It never selects a shell — there is exactly one — and only says
whether the capability-gated kernel features may engage this launch. A
failed, missing, stale, or owner-mismatched control response resolves to
capability-off; content blocks still render either way.

## struct `ChatFirstMainChatProjectionGate : Equatable`

The provider owns this tiny bridge handoff. It contains no persistence and
only projects an enabled sample to the exact main-Chat surface and owner.

### `isConfigured(for ownerID: String?)`
