# `utils.task_intelligence.staged_migration`

<small>`utils/task_intelligence/staged_migration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/staged_migration.py)</small>

Historical staged-task projection helpers.

The released migration report remains available for old clients, but universal
task authority never performs account-wide staged-task materialization. A row
is converted only when a user explicitly mutates that row through the released
staged-task routes.

## Functions

### `proposal_from_legacy_staged(row: dict[str, Any]) -> CandidateCreate`

### `migrate_staged_tasks(uid: str, control: TaskWorkflowControl, *, after_id: Optional[str] = None, limit: int = 500) -> CandidateMigrationReport`

Return a bounded compatibility inventory without creating Candidates.

## Internal functions

### `_aware(value: Any) -> Any`
