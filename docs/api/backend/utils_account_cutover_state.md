# `utils.account_cutover.state`

<small>`utils/account_cutover/state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/account_cutover/state.py)</small>

Legal whole-account cutover transitions.

**`_QUARANTINE_REQUIRED_STATES`** = `frozenset({AccountCutoverState.migrating, AccountCutoverState.new})`

**`_GENERATION_BUMP_STATES`** = `frozenset({AccountCutoverState.migrating, AccountCutoverState.new})`


## class `AccountCutoverTransitionError(ValueError)`

### `__init__(self, message: str, *, code: str = 'illegal_cutover_transition')`

## Functions

### `legal_transitions(state: AccountCutoverState) -> frozenset[AccountCutoverState]`

### `apply_cutover_transition(record: AccountCutoverRecord, request: AccountCutoverTransitionRequest) -> AccountCutoverRecord`

Apply one legal transition, bumping generation when leaving legacy.

## Internal functions

### `_assert_offline_instruction_legal(state: AccountCutoverState, instruction: OfflineQueueInstruction) -> None`

### `_refresh_same_state(record: AccountCutoverRecord, request: AccountCutoverTransitionRequest) -> AccountCutoverRecord`
