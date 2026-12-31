# `server.auth`

<small>`server/auth.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/auth.py)</small>

Authentication Module for LMS Platform.

This module handles all aspects of user authentication including:
- Password hashing and verification
- JWT token generation and validation
- User authentication logic
- Dependency injection for database and current user

**`ALGORITHM`** = `os.getenv('ALGORITHM', 'HS256')`

**`ACCESS_TOKEN_EXPIRE_MINUTES`** = `int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', 1440))`

**`OPENAI_API_KEY`** = `os.getenv('OPENAI_API_KEY')`

**`_ENVIRONMENT`** = `os.getenv('ENVIRONMENT', os.getenv('BRAIN_ENV', 'development')).lower()`

**`_IS_PRODUCTION`** = `_ENVIRONMENT in {'production', 'prod'}`

**`SECRET_KEY`** = `os.getenv('SECRET_KEY')`

**`SESSION_SECRET`** = `os.getenv('SESSION_SECRET') or SECRET_KEY`

**`DEVICE_SECRET`** = `os.getenv('DEVICE_SECRET') or SECRET_KEY`

**`_DOMAIN_SECRETS`** = `{'user': SECRET_KEY, 'session': SESSION_SECRET, 'device': DEVICE_SECRET}`

**`SESSION_COOKIE_NAME`** = `'thoth_session'`

**`SESSION_COOKIE_SECURE`** = `_IS_PRODUCTION`

**`SESSION_EXPIRE_DAYS`** = `int(os.getenv('SESSION_EXPIRE_DAYS', '14'))`

**`AUTOMATION_SCOPES`** = `{'sensor:stream', 'model:deploy', 'capture', 'device:read', 'device:control', 'predictions:read', 'context:write', 'thot`


## class `TokenUser`

Simple class to hold user info from token with attribute access.

### `__init__(self, data: dict)`

### `get(self, key, default = None)`

### `__getitem__(self, key)`

## class `AutomationPrincipal`

A `User`-shaped principal backed by a scoped automation key.

Delegates attribute access to the owning ``User`` so existing handlers
that read ``.userId``/``.username`` keep working, while ``scopes`` and
``is_automation`` expose the credential's restrictions.

### `__init__(self, user: User, key: AutomationKey)`

### `__getattr__(self, name)`

## Functions

### `decode_token_any(token: str) -> tuple`

Verify a token against each credential domain.

Returns ``(payload, domain)``. Raises JWTError if no domain verifies.

### `get_db()`

Create and yield a database session.

This function serves as a FastAPI dependency for database access.
It ensures the database session is properly closed after use.

Yields:
    Session: A SQLAlchemy database session

### `get_password_hash(password: str) -> str`

Hash a password using bcrypt.

Args:
    password: The plain text password to hash
    
Returns:
    str: The hashed password as a string

### `verify_password(plain_password: str, hashed_password: str) -> bool`

Verify a password against a hash.

Args:
    plain_password: The plain text password
    hashed_password: The hashed password to compare against
    
Returns:
    bool: True if password matches, False otherwise

### `create_session_token(user: User) -> str`

Create a browser-session token for the HttpOnly cookie domain.

### `create_access_token(data: dict, expires_delta: Optional[timedelta] = None, domain: str = 'user') -> str`

Create a JWT access token.

Args:
    data: The data to encode in the token, typically includes the 'sub' field
    expires_delta: Optional expiration time, either as timedelta or minutes (int)
    
Returns:
    str: The encoded JWT token
    
Raises:
    HTTPException: If there's an error encoding the JWT token

### `authenticate_user(db: Session, username: str, password: str) -> Optional[User]`

Authenticate a user with username and password.

Args:
    db: Database session
    username: The username to authenticate
    password: The password to verify
    
Returns:
    Optional[User]: The authenticated user object or None if authentication fails

### `async get_user_from_token(token: str) -> TokenUser`

Get user information from a JWT token without requiring a database session.

This is a lighter version of get_current_user that doesn't hit the database.
Use this when you only need basic user info from the token.

Args:
    token: The JWT token to decode
    
Returns:
    dict: User information from the token
    
Raises:
    HTTPException: 401 error if token is invalid

### `get_current_user(request: Request, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User`

Get the current authenticated user from a JWT token.

This function is used as a FastAPI dependency to inject the current user
into route handlers that require authentication.

Args:
    token: The JWT token from the Authorization header
    db: Database session
    
Returns:
    User: The authenticated user object
    
Raises:
    HTTPException: 401 error if token is invalid or user doesn't exist

### `hash_automation_key(raw_key: str) -> str`

SHA-256 the raw key — the plaintext is never stored.

### `generate_automation_key() -> str`

Return a new opaque automation key (shown to the user once).

### `get_scoped_principal(required_scope: Optional[str] = None)`

Dependency factory: authenticate then enforce an operation scope.

``get_current_user`` resolves the caller to a ``User`` (JWT/session) or an
``AutomationPrincipal`` (X-Api-Key). The resolved principal's scopes —
``AutomationPrincipal.scopes`` or the JWT's ``auth_scopes`` claim — must
include ``required_scope``. A principal with no scope claim (``None``)
is an unconstrained user token and retains full access.

## Internal functions

### `_secret_for_domain(domain: str) -> str`
