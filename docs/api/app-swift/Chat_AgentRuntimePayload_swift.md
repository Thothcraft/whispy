# `AgentRuntimePayload.swift`

<small>`Chat/AgentRuntimePayload.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimePayload.swift)</small>

## enum `AgentRuntimePayload`

The packaged files the agent runtime resolves *after* the bridge script, and
therefore the ones no existing startup check can see.

`AgentRuntimeProcess` spawns `agent/dist/index.js`; the pi-mono adapter inside
it then resolves `../../../pi-mono-extension/index.ts` from its own module URL.
That extension is what registers the `omi` provider, so a bundle that shipped
without it makes pi-mono exit 1 with `Unknown provider "omi"` on *every* turn —
after the app has already accepted the message. Checking node + bridge script
alone is not enough: they were both present in the bundle that failed.

This is a startup contract, not a diagnostic. A runtime that cannot answer a
turn must refuse the turn with a stated reason instead of accepting it.

## struct `Component : Equatable, Sendable`

## enum `Kind : Equatable, Sendable`

## extension `AgentRuntimePayload`

## struct `StartRefusal`

Why a start must be refused, and what to say about it — one value so the coordinator neither
decides nor phrases it.

This lives here rather than at the call site because the convergence ratchet bounds
`AgentRuntimeProcess`: the two historic coordinator files are meant to shrink toward deletion,
so a policy that can live beside the thing it describes belongs beside it.
