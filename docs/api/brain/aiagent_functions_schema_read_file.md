# `aiagent.functions.schema.read_file`

<small>`aiagent/functions/schema/read_file.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/functions/schema/read_file.py)</small>

## Functions

### `read_file(filename: str, user_id: int)`

`@function_schema(name='read_file', description='Read the content of a user file stored in the database and return it as text.', required_params=['filename', 'user_id'], optional_params=[])`

Retrieve the content of a file belonging to the specified user.

:param filename: Logical filename (e.g. `notes.md`).
:param user_id: Owning user's database ID.
:returns: A dictionary containing the file metadata and its UTF-8 decoded content.
