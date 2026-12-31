# `utils.social`

<small>`utils/social.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/social.py)</small>

## class `SocialCredentialsError(Exception)`

RapidAPI credentials are unset. Non-retryable by nature: no amount of
retrying fixes a missing RAPID_API_KEY/RAPID_API_HOST, and the retry loop
would otherwise burn its full backoff budget on a guaranteed failure.

## class `TwitterTweet(BaseModel)`

- **`text`** = `str`
- **`created_at`** = `str`
- **`id`** = `str`

## class `TwitterTimeline(BaseModel)`

- **`timeline`** = `List[TwitterTweet]`

## class `TwitterProfile(BaseModel)`

- **`name`** = `str`
- **`profile`** = `str`
- **`rest_id`** = `str`
- **`avatar`** = `str`
- **`desc`** = `str`
- **`friends`** = `int`
- **`sub_count`** = `int`
- **`id`** = `str`
- **`status`** = `str`

### `from_dict(cls, data: Dict[str, Any]) -> 'TwitterProfile'`

`@classmethod`

Create a TwitterProfile instance from API response dictionary

## Functions

### `is_rapid_api_configured() -> bool`

### `async async_with_retry(operation_name: str, func: Callable[[], Awaitable[Any]]) -> Any`

### `async get_twitter_profile(handle: str) -> TwitterProfile`

Fetch Twitter profile for a user and return structured data

### `create_memories_from_twitter_tweets(uid: str, persona_id: str, tweets: List[TwitterTweet]) -> None`

Create individual memories from tweets for more detailed persona information

### `async get_twitter_timeline(handle: str) -> TwitterTimeline`

Fetch Twitter timeline for a user and return structured data

### `async verify_latest_tweet(username: str, handle: str) -> Dict[str, Any]`

Verify if the latest tweet contains verification text

### `async upsert_persona_from_twitter_profile(username: str, handle: str, uid: str) -> Dict[str, Any]`

Create or update a persona based on Twitter profile and generate memories

### `async add_twitter_to_persona(handle: str, persona_id: str) -> Dict[str, Any]`

Add Twitter account to an existing persona

## Internal functions

### `_require_rapid_api_credentials() -> None`

### `_create_or_update_persona(profile: TwitterProfile, username: str, uid: str, handle: str) -> Dict[str, Any]`

Create a new persona or update an existing one
