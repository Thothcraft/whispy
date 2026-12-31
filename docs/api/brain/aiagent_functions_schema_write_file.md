# `aiagent.functions.schema.write_file`

<small>`aiagent/functions/schema/write_file.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/functions/schema/write_file.py)</small>

## Functions

### `write_file(filename: str, content: str, user_id: int, mode: str = 'overwrite') -> Dict[str, Any]`

`@function_schema(name='write_file', description='Create or update a user file, storing its content on the database.', required_params=['filename', 'content', 'user_id'], optional_params=['mode'])`

Write content to a file, create if it doesn't exist.

Args:
    filename (str): Logical filename to create or update for the given user.
    content (str): The content to write.
    mode (str, optional): Either "overwrite" (default) or "append". Determines the write behaviour.
    user_id (int): The owning user's ID.

Returns:
    dict: Details about the written file.
