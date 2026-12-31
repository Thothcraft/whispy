# `utils.llm.fair_use_classifier`

<small>`utils/llm/fair_use_classifier.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/fair_use_classifier.py)</small>

LLM-based purpose detection for fair-use fair-use.

Classifies whether a user's recent conversations indicate non-personal-use
patterns (audiobook transcription, podcast transcription, pre-recorded content).

**`CLASSIFIER_ROUTE`** = `f"{get_provider('fair_use')}/{get_model('fair_use')}"`

**`CLASSIFIER_LOOKBACK_DAYS`** = `int(os.getenv('FAIR_USE_CLASSIFIER_LOOKBACK_DAYS', '7'))`

**`CLASSIFIER_MAX_CONVERSATIONS`** = `30`

**`SYSTEM_PROMPT`** = `'You are a fair-use cost-protection analyst for Omi, a personal AI wearable device.\n\nOBJECTIVE: Protect against abuse `

**`RECIPE_AUDIOBOOK`** = `'ADDITIONAL FOCUS: Audiobook Detection\nLook specifically for:\n- Titles containing book names, chapter numbers, author `

**`RECIPE_PODCAST`** = `'ADDITIONAL FOCUS: Podcast Detection\nLook specifically for:\n- Titles matching known podcast formats ("Episode XX", "EP`

**`RECIPE_PRERECORDED`** = `'ADDITIONAL FOCUS: Pre-recorded Content Detection\nLook specifically for:\n- Highly uniform session durations (low varia`

**`RECIPE_COMMERCIAL`** = `'ADDITIONAL FOCUS: Commercial Use Detection\nLook specifically for:\n- Extremely high conversation count with very few m`


## Functions

### `async classify_user_purpose(uid: str) -> Dict[str, Any]`

Run LLM classification on a user's recent conversations.

Returns a dict matching the ClassifierResult model:
  {misuse_score, usage_type, confidence, evidence, model, prompt_version}

## Internal functions

### `_select_recipes(conversation_summaries: List[Dict[str, Any]]) -> str`

Select which additional detection recipes to apply based on conversation patterns.

### `_prepare_conversation_summaries(uid: str) -> List[Dict[str, Any]]`

Fetch recent conversations and extract metadata for classification.
