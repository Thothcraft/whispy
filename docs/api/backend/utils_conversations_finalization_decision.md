# `utils.conversations.finalization_decision`

<small>`utils/conversations/finalization_decision.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/finalization_decision.py)</small>

Pure, deterministic decisions for a conversation finalization generation.

The lifecycle service is the runtime owner.  This reducer deliberately has no
Firestore, clock, or queue dependency so its ordering contract can be fuzzed
before the runtime callers are migrated.

**`TERMINAL_PHASES`** = `frozenset({LifecyclePhase.COMPLETED, LifecyclePhase.FAILED, LifecyclePhase.DISCARDED})`


## class `LifecyclePhase(str, Enum)`

- **`IN_PROGRESS`** = `'in_progress'`
- **`PROCESSING`** = `'processing'`
- **`MERGING`** = `'merging'`
- **`COMPLETED`** = `'completed'`
- **`FAILED`** = `'failed'`
- **`DISCARDED`** = `'discarded'`

## class `FinalizationEvent(str, Enum)`

- **`DISCONNECT`** = `'disconnect'`
- **`FINALIZE`** = `'finalize'`
- **`REPROCESS`** = `'reprocess'`
- **`MERGE`** = `'merge'`
- **`MERGE_COMPLETED`** = `'merge_completed'`
- **`PROCESSING_COMPLETED`** = `'processing_completed'`
- **`DISCARD`** = `'discard'`
- **`RESTART`** = `'restart'`

## class `FinalizationDecisionState`

The complete reducer state for one immutable lifecycle generation.

Decorators: `dataclass(frozen=True)`

- **`phase`** = `LifecyclePhase`
- **`terminal_outcome`** = `LifecyclePhase | None`
- **`emitted_fanout_keys`** = `frozenset[str]`

### `is_terminal(self) -> bool`

`@property`

## class `FinalizationDecision`

Decorators: `dataclass(frozen=True)`

- **`state`** = `FinalizationDecisionState`
- **`fanout_key`** = `str | None`
- **`reason`** = `str`

## Functions

### `decide_finalization(state: FinalizationDecisionState, event: FinalizationEvent, *, conversation_id: str, fanout_key: str | None = None) -> FinalizationDecision`

Return the one allowed transition and, at most, one durable fanout key.

A ``FinalizationDecisionState`` represents exactly one lifecycle
generation. Reprocessing therefore needs a new generation rather than an
escape hatch out of a terminal state. This is what lets duplicate events
and reclaimed workers share a single idempotency key.

## Internal functions

### `_terminal(state: FinalizationDecisionState, phase: LifecyclePhase) -> FinalizationDecisionState`

### `_admit_finalization(state: FinalizationDecisionState, conversation_id: str, fanout_key: str | None) -> FinalizationDecision`
