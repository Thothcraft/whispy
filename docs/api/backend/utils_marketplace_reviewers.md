# `utils.marketplace_reviewers`

<small>`utils/marketplace_reviewers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/marketplace_reviewers.py)</small>

Marketplace reviewer configuration parsing and validation.

## Functions

### `parse_marketplace_reviewers(raw: Optional[str] = None) -> List[str]`

Parse MARKETPLACE_APP_REVIEWERS into a list of non-empty, trimmed UIDs.

Drops blank entries, trims surrounding whitespace and newlines, and preserves order.

### `is_marketplace_reviewer(uid: str, raw: Optional[str] = None) -> bool`

Check whether a given uid is a configured marketplace reviewer.
