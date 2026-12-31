# `database.memory_collections`

<small>`database/memory_collections.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_collections.py)</small>

Canonical Firestore collection path helpers for memory storage (WS-G7).

Neutral ``MemoryCollections`` is the source of truth. Legacy ``MemoryCollections`` remains
an importable alias. Collection path strings are frozen — only Python symbol names change.

**`RELEASED_MEMORY_CHANGE_HEAD`** = `'released_memory_changes_v1'`

**`RELEASED_MEMORY_CHANGE_SCHEMA`** = `2`


## class `MemoryCollections`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`

### `user_root(self) -> str`

`@property`

### `memory_items(self) -> str`

`@property`

### `memory_operations(self) -> str`

`@property`

### `memory_deletion_receipts(self) -> str`

`@property`

Content-free, 30-day anti-resurrection receipts.

### `memory_source_replacements(self) -> str`

`@property`

### `memory_ledger_reopens(self) -> str`

`@property`

Immutable source-to-tail receipts for standalone ledger reopening.

### `jit_trigger_feedback(self) -> str`

`@property`

Content-free idempotency receipts for explicit trigger feedback.

### `jit_proactivity_events(self) -> str`

`@property`

### `jit_proactivity_daily_budgets(self) -> str`

`@property`

### `jit_proactivity_candidate_turns(self) -> str`

`@property`

### `memory_outbox(self) -> str`

`@property`

### `memory_control_state(self) -> str`

`@property`

### `legacy_canonical_backfill_checkpoint(self) -> str`

`@property`

### `knowledge_ledger_migration_state(self) -> str`

`@property`

Per-user cutover proof; never a second memory authority.

### `knowledge_ledger_prompt_projection(self) -> str`

`@property`

Bounded prompt receipt produced by the canonical migration sweep.

### `knowledge_ledger_writer_transition_receipt(self) -> str`

`@property`

Content-free proof for the latest writer-mode transition.

### `historical_graph_enrichment_cursor(self) -> str`

`@property`

### `memory_apply_control_state(self) -> str`

`@property`

### `memory_lineage(self) -> str`

`@property`

### `memory_historical_overrides(self) -> str`

`@property`

Canonical suppression records for legacy public memory identities.

### `memory_evidence(self) -> str`

`@property`

### `memory_graph_assertions(self) -> str`

`@property`

### `memory_review_queue(self) -> str`

`@property`

### `memory_runs(self) -> str`

`@property`

### `memory_import_runs(self) -> str`

`@property`

### `memory_import_artifacts(self) -> str`

`@property`

### `memory_import_candidates(self) -> str`

`@property`

### `daily_memory_sweep_receipts(self) -> str`

`@property`

Content-free per-source receipts for the dark daily memory sweep.

### `daily_memory_sweep_sources(self) -> str`

`@property`

Backend-produced, deletion-scoped daily sweep staging packets.

### `daily_memory_sweep_onboarding_sources(self) -> str`

`@property`

### `daily_memory_sweep_daily_summary_staged(self) -> str`

`@property`

### `daily_memory_sweep_onboarding_staged(self) -> str`

`@property`

### `daily_memory_sweep_model_invocations(self) -> str`

`@property`

### `non_active_memory_routes(self) -> str`

`@property`

### `short_term_lifecycle_transitions(self) -> str`

`@property`

### `legacy_fallback(self) -> str`

`@property`

### `memory_commits(self) -> str`

`@property`

### `memory_state(self) -> str`

`@property`

### `memory_state_head(self) -> str`

`@property`

### `all_collection_paths(self) -> list[str]`
