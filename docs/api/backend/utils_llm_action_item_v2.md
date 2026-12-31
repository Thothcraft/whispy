# `utils.llm.action_item_v2`

<small>`utils/llm/action_item_v2.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/action_item_v2.py)</small>

Owner-involved commitments, conservative social-intent admission and contradiction policy.

The notes packet remains the sole extractor. This module supplies its task rules
and deterministic post-extraction policy; it never calls another model.

**`FLAG_ENV`** = `'ACTION_ITEMS_V2_MODE'`

**`FLAG`** = `FLAG_ENV`

**`RULES`** = `'ACTION ITEM EXTRACTION RULES (owner-involved commitments)\n- Write a self-contained description of the action and objec`


## Functions

### `rules_for(uid, legacy_rules)`

### `field(item, key)`

### `explicit_offer_to_owner(item, profile_name)`

### `vague_social(item)`

### `select_items(uid, items, legacy, profile_name)`

### `contradicted_capture(item, conversation)`

Exact evidence binding, never fuzzy matching a call title or person name.

capture_gap_conversation_id is an optional producer assertion about WHICH
recording was reported missing. Without it, stale detection abstains.

### `instructions_for(uid, instructions)`

Swap only the task block on the existing notes mount; no second extractor.
