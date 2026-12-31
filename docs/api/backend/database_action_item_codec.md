# `database.action_item_codec`

<small>`database/action_item_codec.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_codec.py)</small>

Shared task row normalization for ordinary writes and conditional inverses.

## Functions

### `prepare_action_item_for_write(action_item_data: Dict[str, Any], *, partial: bool = False) -> Dict[str, Any]`

Prepare action item data for writing to database

### `prepare_action_item_for_read(action_item_data: Dict[str, Any]) -> Dict[str, Any]`

Prepare action item data for reading from database
