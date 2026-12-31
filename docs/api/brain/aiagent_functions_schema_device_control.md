# `aiagent.functions.schema.device_control`

<small>`aiagent/functions/schema/device_control.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/functions/schema/device_control.py)</small>

## Functions

### `start_collection(device_id = '')`

`@function_schema('start_collection', "Start minute-based data collection on a user's Thoth device.", [], ['device_id'])`

### `stop_collection(device_id = '')`

`@function_schema('stop_collection', "Stop data collection on a user's Thoth device.", [], ['device_id'])`

### `label_current_chunk(label, device_id = '')`

`@function_schema('label_current_chunk', 'Apply a label to the current and subsequent 10-frame chunks in the active minute.', ['label'], ['device_id'])`

## Internal functions

### `_current_user_id()`

### `_queue(command, device_id = '', label = '')`
