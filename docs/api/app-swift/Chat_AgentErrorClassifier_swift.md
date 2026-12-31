# `AgentErrorClassifier.swift`

<small>`Chat/AgentErrorClassifier.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentErrorClassifier.swift)</small>

## enum `AgentErrorCode : String, CaseIterable, Sendable`

Bounded classification for free-form agent error strings.

PostHog telemetry may only carry bounded dimensions (never raw exception
text), and users may only be told "try again" when retrying can actually
help. This classifier is the single source for both: the 30-day
`chat_agent_error` corpus showed the opaque "Something went wrong. Please
try again." bucket was dominated by unretryable causes (exhausted provider
credits alone produced retry storms of 30+ events/day from single users).

## struct `ClassifiedAgentError : Equatable, Sendable`

## enum `AgentErrorClassifier`
