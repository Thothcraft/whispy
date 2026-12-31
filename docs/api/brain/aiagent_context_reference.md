# `aiagent.context.reference`

<small>`aiagent/context/reference.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/context/reference.py)</small>

Reference Materials Processing Module

This module handles reading and processing reference materials for the AI Agent.
It supports various file formats including text files, PDFs, CSVs, PowerPoint presentations, and images.

## Functions

### `read_references(limit: int = 12000, file_paths: Optional[List[str]] = None) -> Dict[str, Any]`

Read and process reference files.

Args:
    limit: Maximum number of characters to process per file
    file_paths: Optional list of file paths to process. If provided, only these files will be processed and returned.

Returns:
    Dictionary containing processed reference data

:noindex:
