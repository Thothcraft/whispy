# Dead-code audit

Platform-wide unused-code analysis, generated with
[vulture](https://github.com/jendrikseipp/vulture) cross-referenced against
each repo's dispatch mechanisms. **The important finding: most statically
"unused" symbols in this codebase are live** — they are reached through
plugin registration, D-Bus, LLM tool dispatch, or SDK interface contracts
that static analysis cannot see. Deleting them would break production.

## Why naive deletion is unsafe here

| Pattern | Example | Why static analysis misses it |
|---|---|---|
| D-Bus interface methods | `thoth/bluetooth/gatt.py`: `ReadValue`, `WriteValue`, `StartNotify`, `GetManagedObjects` | Called by the **system D-Bus daemon**, not Python code. These methods are the BLE GATT service implementation — deleting them removes the watch/commissioning interface entirely. |
| LLM function schemas | `aiagent/functions/schema/*.py`: `read_file`, `list_file`, `start_collection` | Invoked dynamically by the agent's tool-use dispatcher when the LLM emits a function call. |
| SDK protocol methods | `whispy_sensor_*.latest()` | Part of the sensor-handle contract consumed polymorphically by the whispy core and by out-of-tree plugins. The SDK's public surface is intentionally larger than what the in-repo callers use today. |
| FastAPI route handlers | most of `routers/` in the apps backend | Registered by decorator and reached over HTTP. |
| Pydantic schema fields | `TwilioSendMessageResponse.message_sid` | Deserialization targets — populated by the parser, never read as attributes. |

## Verified-dead and fixed

**thothcraft-brain** — branch `devin/dead-code-imports`: 12 unused imports
(90% vulture confidence, each cross-verified unreferenced, compile-checked):
`Parameter`, `OrgMembership`, `IPv4Address`, `PaginatedResponse`,
`create_brain_metadata`, `log_performance`, `log_request_details`, `BinaryIO`,
`unquote`, `ai_query_handler`, `_sp` (×2).

## Candidates needing human review

These look unused but sit near dynamic-dispatch boundaries — each needs a
manual trace before removal:

- **whispy** `whispy-model-occ/features.py`: `FUSION_COLS`, `fusion_window`;
  `whispy-model-occ` `calibrate()` methods (×2); `whispy-model-face`
  `set_basis`; `whispy-sensor-csi` `ports_state`; `whispy-sensor-mmwhat`
  `BGT60TRXX_SPI_*` register constants (reference values for a partially
  implemented driver — probably intentionally kept).
- **brain** `aiagent/context/extractor.py`: `fill_fields`,
  `beautifulJsonPrint`; `aiagent/functions/registry.py`:
  `generate_schema_file`, `get_schema_registry` (check CLI/debug tooling
  first).
- **iot-node** `bluetooth/pinetime.py` / `pinebuds.py`: `detach`,
  `set_event_mask` (lifecycle methods — check whether the subsystem teardown
  path should be calling these rather than deleting them).

## Non-Python code

Dart/Swift/TypeScript dead-code detection needs the language-native analyzers
(`dart analyze` unused-element hints, Swift's index store, `knip` for TS) —
regex-based detection is not trustworthy enough to delete against in those
languages. This pass is tracked as follow-up work.

## Methodology

1. `vulture --min-confidence 60` per repo.
2. Cross-reference each hit against the whole repo textually.
3. Classify: framework-dispatched / interface-required / truly dead.
4. Delete only items passing all three checks, with compile verification.
