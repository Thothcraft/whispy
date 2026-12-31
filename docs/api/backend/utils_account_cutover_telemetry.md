# `utils.account_cutover.telemetry`

<small>`utils/account_cutover/telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/account_cutover/telemetry.py)</small>

Privacy-safe telemetry for account cutover decisions.

Never logs raw user content, prompts, transcripts, or PII beyond uid-free
enums and generations.

**`ACCOUNT_CUTOVER_TRANSITIONS_TOTAL`** = `Counter('omi_account_cutover_transitions_total', 'Whole-account cutover state transitions', ['from_state', 'to_state', '`

**`ACCOUNT_CUTOVER_ACCESS_TOTAL`** = `Counter('omi_account_cutover_access_total', 'Account cutover product-traffic access decisions', ['state', 'decision', 'c`

**`_KNOWN_TRANSITION_REASONS`** = `frozenset({'prepare_offline_drain', 'begin_forward_migration', 'complete_forward_migration', 'lossy_rollback', 'other'})`

**`_KNOWN_ACCESS_DECISIONS`** = `frozenset({'allow', 'deny', 'other'})`

**`_KNOWN_CLIENT_ACTIONS`** = `frozenset({'none', 'force_upgrade', 'migration_maintenance', 'other'})`

**`_KNOWN_STATES`** = `frozenset({'legacy', 'migrating', 'migrated', 'new', 'rolled_back_stranded', 'other'})`


## Functions

### `record_cutover_transition(*, from_state: str, to_state: str, reason: str) -> None`

### `record_cutover_access_decision(*, state: str, decision: str, client_action: str) -> None`

## Internal functions

### `_safe(value: str, *, default: str = 'other', max_len: int = 64) -> str`

### `_bounded(value: str, allowed: frozenset[str], *, default: str = 'other') -> str`
