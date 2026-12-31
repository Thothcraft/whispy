# `utils.llm.notes_refactor_metrics`

<small>`utils/llm/notes_refactor_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_refactor_metrics.py)</small>

Privacy-safe, bounded L3 comparison receipts; never record packet contents.

**`SHADOW`** = `_counter('omi_notes_refactor_shadow_total', 'L3 deterministic shadow comparisons')`

**`RESULTS`** = `_counter('omi_notes_refactor_results_total', 'L3 serving results')`


## class `NotesRefactorOutcome(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`AGREE`** = `'agree'`
- **`DISAGREE`** = `'disagree'`
- **`ERROR`** = `'error'`
- **`MINIMUM`** = `'minimum'`
- **`REPAIRED`** = `'repaired'`
- **`PASSED`** = `'passed'`
- **`ACCEPTED_WITH_PROBLEMS`** = `'accepted_with_problems'`

## Functions

### `shadow(check: str, outcome: str, **sizes: int) -> None`

### `result(check: str, outcome: str) -> None`

## Internal functions

### `_counter(name: str, documentation: str) -> Counter`
