# `server.config`

<small>`server/config.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/config.py)</small>

Application configuration settings.

## class `Settings(BaseSettings)`

- **`DEBUG`** = `bool`
- **`PROJECT_NAME`** = `str`
- **`VERSION`** = `str`
- **`API_V1_STR`** = `str`
- **`SECRET_KEY`** = `str`
- **`ALGORITHM`** = `str`
- **`ACCESS_TOKEN_EXPIRE_MINUTES`** = `int`
- **`DATABASE_URL`** = `str`
- **`SUPABASE_URL`** = `str`
- **`SUPABASE_SERVICE_KEY`** = `str`
- **`SUPABASE_ANON_KEY`** = `str`
- **`OPENAI_API_KEY`** = `str`
- **`TWILIO_ACCOUNT_SID`** = `str`
- **`TWILIO_AUTH_TOKEN`** = `str`
- **`TWILIO_PHONE_NUMBER`** = `str`
- **`CORS_ORIGINS`** = `list[str]`

Nested classes: `Config`

## Functions

### `get_settings() -> Settings`

`@lru_cache()`

Get cached settings.
