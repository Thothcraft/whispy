# `utils.task_intelligence.contracts`

<small>`utils/task_intelligence/contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/contracts.py)</small>

Load and validate checked-in task-intelligence contract artifacts.

**`BACKEND_ROOT`** = `Path(__file__).resolve().parents[2]`

**`REPOSITORY_ROOT`** = `BACKEND_ROOT.parent`

**`CONTRACT_MANIFEST_PATH`** = `BACKEND_ROOT / 'config' / 'task_intelligence_contract_v1.json'`

**`SOURCE_MANIFEST_PATH`** = `BACKEND_ROOT / 'config' / 'task_intelligence_sources_v1.json'`

**`FIXTURE_ROOT`** = `BACKEND_ROOT / 'tests' / 'unit' / 'fixtures' / 'task_intelligence'`

**`REQUIRED_CONTRACT_DOMAINS`** = `{'task', 'candidate', 'goal', 'workstream', 'workstream_event', 'evidence_ref', 'feedback', 'recommendation', 'decision_`

**`REQUIRED_SOURCE_IDS`** = `{'mobile_manual', 'desktop_manual', 'chat_voice_tools', 'mcp_tools', 'developer_api', 'backend_conversation_extraction',`

**`ALLOWED_POLICY_CLASSES`** = `{'direct_command', 'shared_capture_policy', 'compatibility_migration'}`

**`BACKEND_WRITER_METHODS`** = `{'action_items_db': {'create_action_item', 'create_action_items_batch', 'delete_action_item', 'delete_action_items_batch`

**`CLIENT_WRITER_METHODS`** = `{'createActionItem', 'updateActionItem', 'deleteActionItem', 'markActionItemCompleted', 'createTask', 'updateTask', 'del`

**`CLIENT_CALL_PATTERN`** = `re.compile('\\.\\s*(' + '|'.join(sorted(CLIENT_WRITER_METHODS)) + ')\\s*\\(')`

**`_BACKEND_SOURCE_EXCLUDED_DIR_NAMES`** = `frozenset({'__pycache__', '.venv', 'venv', 'env', '.env', 'site-packages', '.openapi-venv', 'node_modules', 'build', 'di`


## Functions

### `load_contract_manifest(path: Path = CONTRACT_MANIFEST_PATH) -> dict[str, Any]`

### `load_source_manifest(path: Path = SOURCE_MANIFEST_PATH) -> dict[str, Any]`

### `load_fixture(name: str) -> dict[str, Any]`

### `validate_contract_manifest(payload: dict[str, Any]) -> None`

### `discover_backend_writer_anchors(*, repository_root: Path = REPOSITORY_ROOT) -> set[tuple[str, str]]`

Discover task/goal mutation call sites across backend, Swift, and Dart.

### `validate_source_manifest(payload: dict[str, Any], *, repository_root: Path = REPOSITORY_ROOT, discovered_anchors: set[tuple[str, str]] | None = None) -> None`

## Internal functions

### `_read_json(path: Path) -> object`

### `_python_writer_anchors(path: Path, *, repository_root: Path) -> set[tuple[str, str]]`

### `_registered_discoverable_anchors(sources: list[dict[str, Any]]) -> set[tuple[str, str]]`
