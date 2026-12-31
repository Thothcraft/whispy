# `utils.dream_judge`

<small>`utils/dream_judge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_judge.py)</small>

Edit-level value judge: is the owner better off for this applied Dream change?

The verifier asks whether an edit is supported; the judge asks whether it was
worth making, on the owner-visible change view (kind, before/after, cited speech
context, referenced record labels), never the proposer's reason or the verifier's
votes. Sampling is stratified and owner-independent: every applied edit of a rare,
high-stakes kind, and a salted share of the common cleanup kinds. Judgments run on
Dream's reserved verifier lane and emit only content-free ``dream_judge`` records.
The weekly operator calibration export judges the same projection of the same
journaled change, so the judge's agreement with owner labels is measured on exactly
the input it scores in production.

**`MODE_ENV`** = `'DREAM_VALUE_JUDGE_MODE'`

**`COMMON_PERCENT_ENV`** = `'DREAM_JUDGE_COMMON_PERCENT'`

**`TOKENS_ENV`** = `'DREAM_JUDGE_TOKENS_PER_PASS'`

**`MAX_ITEMS`** = `25`

**`CALLS_PER_SWEEP_ENV`** = `'DREAM_JUDGE_MAX_CALLS_PER_SWEEP'`

**`SALT`** = `'dream-judge-v1'`

**`ALWAYS`** = `frozenset({'merge_people', 'merge_conversations', 'merge_memories', 'resolve_required_memory', 'memory', 'retire_memory'`

**`INSTRUCTIONS`** = `"You judge changes an assistant already applied to its owner's personal records (conversations, memories, tasks, people)`

**`_TRACKED_SWEEPS`** = `16`


## class `Judgment(Strict)`

- **`id`** = `str`
- **`grounded`** = `int`
- **`owner_appropriate`** = `int`
- **`useful`** = `int`
- **`verdict`** = `Literal['good', 'neutral', 'harmful']`

## class `JudgmentBatch(Strict)`

- **`decisions`** = `list[Judgment]`

## Functions

### `mode() -> str`

### `common_percent() -> float`

### `token_allowance() -> int`

### `take_call(sweep_id: str | None) -> bool`

Spend one of this sweep's judge calls (DREAM_JUDGE_MAX_CALLS_PER_SWEEP, default 4).

Bounds judge spend per 30-minute sweep: 4 calls x 60k tokens is at most about
1% of the reserved daily draw, and sampled passes are far fewer.

### `stratum(kind: str, key: str, *, percent: float | None = None) -> str | None`

'always', 'sampled' or None. A salted hash of the edit key, never the owner, selects.

### `projection(change: Any) -> dict[str, Any]`

The owner-visible change, blind to the proposer's reason and verifier votes.

### `async judge(rows: list[tuple[str, dict[str, Any]]], model_turn, *, tokens: int, deadline_seconds: float)`

One call over ``(id, projection)`` rows; ``{id: Judgment}`` or {} on any failure.

### `record(kind: str, stratum_label: str, judgment: Judgment | None) -> None`

Content-free ``dream_judge`` record; never raises.
