# `utils.llm.conversation_folder`

<small>`utils/llm/conversation_folder.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_folder.py)</small>

Conversation folder assignment LLM route.

Folder assignment has route-specific safety semantics: returned folder IDs must
exist in the user's folder list, and low-confidence assignments fall back to the
user's default folder. Keeping that logic in one small module makes it safe to
change providers/models through ``get_llm('conv_folder')`` without duplicating
validation in each experiment or callsite.

## class `FolderAssignment(BaseModel)`

Model for AI folder assignment response.

- **`folder_id`** = `str`
- **`confidence`** = `float`
- **`reasoning`** = `str`

## class `FolderAssignmentResult`

Decorators: `dataclass(frozen=True)`

- **`folder_id`** = `Optional[str]`
- **`confidence`** = `float`
- **`reasoning`** = `str`
- **`validation_status`** = `str`

## Functions

### `build_folders_context(folders: Sequence[FolderRecord]) -> str`

Build context string for LLM folder assignment using natural language descriptions.

Each folder's description explains what conversations belong in it,
allowing the AI to match based on intent rather than keywords.

### `build_conversation_folder_context(title: str, overview: str, category: str) -> str`

### `get_default_folder_id(user_folders: Sequence[FolderRecord]) -> Optional[str]`

### `validate_folder_assignment(response: FolderAssignment, user_folders: Sequence[FolderRecord], default_folder_id: Optional[str], category_folder_id: Optional[str] = None, confidence_threshold: float = 0.7) -> FolderAssignmentResult`

Apply route-specific safety checks to a parsed folder assignment.

When the model returns an invalid folder or is below the confidence threshold, prefer
the category-aligned folder (the system folder that owns the conversation's category)
over the catch-all default, so an uncertain "finance" conversation still lands in Work
rather than the default folder (issue #4043). Falls back to the default when there is
no category-aligned folder.

### `assign_conversation_to_folder(title: str, overview: str, category: str, user_folders: Sequence[FolderRecord], category_folder_id: Optional[str] = None) -> Tuple[Optional[str], float, str]`

Use AI to assign a conversation to the most appropriate folder.

Args:
    title: The conversation title
    overview: The conversation overview/summary
    category: The conversation category
    user_folders: List of user's folders with id, name, description, is_default
    category_folder_id: The system folder that owns this conversation's category
        (see database.folders.resolve_category_folder_id). Used as the preferred
        fallback over the default folder when the model is unsure (issue #4043).

Returns:
    Tuple of (folder_id, confidence, reasoning)
    Returns (None, 0.0, reason) if assignment fails or confidence is too low

## Internal functions

### `_optional_str(value: object) -> Optional[str]`

### `_str_or_empty(value: object) -> str`

### `_bool_or_false(value: object) -> bool`
