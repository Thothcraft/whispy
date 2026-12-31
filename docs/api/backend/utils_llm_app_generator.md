# `utils.llm.app_generator`

<small>`utils/llm/app_generator.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/app_generator.py)</small>

AI App Generator utility
Generates app configuration from a natural language prompt using LLM

**`APP_CATEGORIES`** = `[{'title': 'Conversation Analysis', 'id': 'conversation-analysis'}, {'title': 'Personality Clone', 'id': 'personality-em`

**`SYSTEM_PROMPT`** = `'You are an expert app designer for Omi, an AI-powered wearable device that records conversations and provides intellige`


## class `GeneratedAppData(BaseModel)`

Structure for AI-generated app data

- **`name`** = `str`
- **`description`** = `str`
- **`category`** = `str`
- **`capabilities`** = `list[str]`
- **`chat_prompt`** = `Optional[str]`
- **`memory_prompt`** = `Optional[str]`

## Functions

### `async generate_app_from_prompt(user_prompt: str) -> GeneratedAppData`

Generate app configuration from a natural language prompt using LLM.

Args:
    user_prompt: The user's description of what kind of app they want

Returns:
    GeneratedAppData with all the app configuration

### `async generate_app_icon(app_name: str, app_description: str, category: str) -> bytes`

Generate an app icon through the internal LLM gateway.

Args:
    app_name: Name of the app
    app_description: Description of the app
    category: Category of the app

Returns:
    PNG image bytes of the generated icon

### `async download_image_from_url(url: str) -> bytes`

Download image from URL and return bytes.

### `generate_description(app_name: str, description: str) -> str`

Generate an improved app description from a basic one.
Used by the app submission flow.

### `generate_description_and_emoji(app_name: str, prompt: str) -> Dict[str, str]`

Generate an app description and a representative emoji for the app.
Used by the quick template creator feature.

## Internal functions

### `_content_str(response: Any) -> str`

Extract string content from an LLM response (langchain content is typed as a union).
