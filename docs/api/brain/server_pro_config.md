# `server.pro_config`

<small>`server/pro_config.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/pro_config.py)</small>

Supabase Pro Plan optimized configuration.

This module contains settings optimized for Supabase Pro Plan performance.

## class `SupabaseProConfig`

Configuration optimized for Supabase Pro Plan.

- **`DATABASE_SSLMODE`** = `os.getenv('DB_SSLMODE', 'require')`
- **`DATABASE_POOL_SIZE`** = `int(os.getenv('DATABASE_POOL_SIZE', '5'))`
- **`DATABASE_MAX_OVERFLOW`** = `int(os.getenv('DATABASE_MAX_OVERFLOW', '10'))`
- **`DATABASE_POOL_TIMEOUT`** = `int(os.getenv('DATABASE_POOL_TIMEOUT', '10'))`
- **`DATABASE_POOL_RECYCLE`** = `int(os.getenv('DATABASE_POOL_RECYCLE', '300'))`
- **`DATABASE_CONNECT_TIMEOUT`** = `int(os.getenv('DATABASE_CONNECT_TIMEOUT', '10'))`
- **`STATEMENT_TIMEOUT`** = `int(os.getenv('DATABASE_STATEMENT_TIMEOUT_MS', '15000'))`
- **`IDLE_TRANSACTION_TIMEOUT`** = `int(os.getenv('DATABASE_IDLE_TRANSACTION_TIMEOUT_MS', '30000'))`
- **`CONNECTION_PRE_PING`** = `True`
- **`APPLICATION_NAME`** = `'thoth_pro'`
- **`ENABLE_QUERY_LOGGING`** = `True`
- **`SLOW_QUERY_THRESHOLD`** = `1000`
- **`ENABLE_RESULT_CACHING`** = `True`
- **`CACHE_TTL`** = `300`

### `get_database_url(cls) -> str`

`@classmethod`

Get optimized database URL for Pro Plan.

### `get_connect_args(cls) -> Dict[str, Any]`

`@classmethod`

Get optimized connection arguments for Pro Plan.

### `get_engine_kwargs(cls) -> Dict[str, Any]`

`@classmethod`

Get optimized engine kwargs for Pro Plan.
