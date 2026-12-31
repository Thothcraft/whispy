# `aiagent.memory.saver`

<small>`aiagent/memory/saver.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/memory/saver.py)</small>

Memory Saving Module

This module handles saving memory data to storage files.
It provides functions to safely persist memory data and handle errors.

## Functions

### `save_memory(memory: Dict[str, Any], filepath: str) -> bool`

Save memory (short-term or long-term) to a JSON file.

Ensures proper formatting and error handling when saving memory data.

Args:
    memory (Dict[str, Any]): Memory data to save.
    filepath (str): Path to the file where memory should be saved.

Returns:
    bool: True if save was successful, False otherwise

Example:
    >>> memory_data = {"conversations": [{"query": "Hello", "response": "Hi there!"}]}
    >>> success = save_memory(memory_data, "short-term")
    >>> print(f"Memory saved successfully: {success}")

:noindex:
