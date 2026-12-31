# `models.conversation_metadata`

<small>`models/conversation_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/conversation_metadata.py)</small>

## class `ConversationMetadataKeys`

- **`PEOPLE`** = `'people'`
- **`TOPICS`** = `'topics'`
- **`ENTITIES`** = `'entities'`
- **`DATES`** = `'dates'`

## class `ConversationMetadata(BaseModel)`

- **`people`** = `list[str]`
- **`topics`** = `list[str]`
- **`entities`** = `list[str]`
- **`dates`** = `list[str]`

### `to_vector_metadata(self) -> dict[str, list[str]]`

## Functions

### `metadata_list(metadata: dict[str, Any], key: str) -> list[str]`
