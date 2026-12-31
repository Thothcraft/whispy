# `utils.review`

<small>`utils/review.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/review.py)</small>

Unified Review orchestration; source lifecycles retain their existing owners.

## Functions

### `dream_visible(uid: str) -> bool`

### `one_line(text: str | None, limit: int = 180) -> str | None`

### `rank_review_items(items: Sequence[ReviewItem | ReviewItemV2], remaining: int) -> list[ReviewItem | ReviewItemV2]`

Phase 1 heuristic: identity resolution wins by number of conversations unlocked.

Speaker: 4 × affected conversations, identity merge: 3 × combined conversations,
spelling: 2, task: 1. Stable oldest-first/id tie break. No LLM or paid computation.

### `get_items(uid: str, *, include_agent_proposals: bool = False)`

### `answer_item(uid: str, item_id: str, answer: ReviewAnswer | ReviewAnswerV2, *, schedule = None) -> ReviewAnswerReceipt`

## Internal functions

### `_speaker_item(uid: str, prompt: SpeakerTagPrompt) -> ReviewItem | None`

### `_task_item(uid: str, candidate) -> ReviewItem`

### `_sources(uid: str) -> list[tuple[ReviewItem | ReviewItemV2, dict, str]]`

### `_answer_same_person(uid: str, item_id: str, pair: SamePersonItem, decision: str) -> bool`
