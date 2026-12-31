# `RealtimeSpawnReceipt.swift`

<small>`FloatingControlBar/RealtimeSpawnReceipt.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeSpawnReceipt.swift)</small>

## struct `RealtimeSpawnJournalReceipt : Equatable`

Kernel-authored proof that a successful realtime `spawn_agent` invocation
already materialized the producing voice exchange in the canonical journal.
The receipt is accepted only when both stable turn IDs match the local
continuity-key derivation; provider text can never substitute for it.

## struct `PillProjection : Equatable`

Canonical child identities returned alongside the kernel-owned journal
receipt. These let the realtime surface create the same immediate pill
projection as typed chat, rather than waiting for a later reconciliation
pass to discover an already-accepted background run.

## enum `RealtimeSpawnAgentToolOutcome : Equatable`

A realtime provider may receive a transport-level success for a control
tool whose semantic result is still a rejection (`{"ok":false,...}`).  A
spawn is accepted only when the kernel returns its canonical journal
receipt.  Keeping this distinction typed prevents the voice parent from
being persisted as successful when no child agent was actually created.

## struct `RealtimeSpawnFailureContinuationPolicy`

Grants at most one open-turn continuation after a failed `spawn_agent` so
the realtime model can relay setup instructions or retry with a different
installed agent. The second failure in a turn terminates it, so a looping
model cannot spin on spawn retries. Tracks the failed provider so a
successful same-turn retry can emit fallback telemetry.
