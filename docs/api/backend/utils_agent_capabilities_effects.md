# `utils.agent_capabilities.effects`

<small>`utils/agent_capabilities/effects.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/effects.py)</small>

Explicit authority boundary for the same guarded, journaled capabilities.

The caller authenticates the owner. User authority means that owner's current
request; Dream authority requires the autonomous coordinator's verifier decision.
Chat mounting is deliberately outside this change.

## Functions

### `apply_staged(uid, item, *, authority, verified = False)`
