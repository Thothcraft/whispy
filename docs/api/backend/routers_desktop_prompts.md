# `routers.desktop_prompts`

<small>`routers/desktop_prompts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_prompts.py)</small>

**`PROMPTS_COLLECTION`** = `'desktop_prompts'`

**`ALLOWED_TYPES`** = `{'stars', 'nps', 'choice', 'banner'}`


## class `DesktopPromptSpec(BaseModel)`

- **`id`** = `str`
- **`type`** = `str`
- **`question`** = `str`
- **`options`** = `List[str]`
- **`cta_label`** = `Optional[str]`
- **`cta_url`** = `Optional[str]`
- **`trigger_kind`** = `str`
- **`trigger_count`** = `int`
- **`max_per_day`** = `int`

## class `DesktopPromptsResponse(BaseModel)`

- **`prompts`** = `List[DesktopPromptSpec]`

## Functions

### `rollout_bucket(uid: str, prompt_id: str) -> int`

Stable 0-99 bucket per (user, prompt): percentage rollouts hold steady
across polls instead of re-rolling, and a user lands in different buckets
for different prompts.

### `prompt_matches_audience(doc: Dict[str, Any], uid: str, channel: str, build: int) -> bool`

### `spec_from_doc(doc: Dict[str, Any]) -> Optional[DesktopPromptSpec]`

### `get_desktop_prompts(channel: str = 'stable', build: int = 0, uid: str = Depends(auth.get_current_user_uid)) -> DesktopPromptsResponse`

`@router.get('/v2/desktop/prompts', response_model=DesktopPromptsResponse)`
