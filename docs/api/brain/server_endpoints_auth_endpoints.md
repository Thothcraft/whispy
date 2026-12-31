# `server.endpoints.auth_endpoints`

<small>`server/endpoints/auth_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/auth_endpoints.py)</small>

Authentication endpoints for user login, registration, and token management.

## class `LoginRequest(BaseModel)`

- **`username`** = `str`
- **`password`** = `str`
- **`remember`** = `bool`

### `validate_username(cls, v)`

`@validator('username')`

### `validate_password(cls, v)`

`@validator('password')`

## class `RegisterRequest(BaseModel)`

- **`username`** = `str`
- **`email`** = `str`
- **`password`** = `str`
- **`phone_number`** = `Optional[int]`

### `validate_username(cls, v)`

`@validator('username')`

### `validate_password(cls, v)`

`@validator('password')`

### `validate_email(cls, v)`

`@validator('email')`

## class `TokenResponse(BaseModel)`

- **`access_token`** = `str`
- **`token_type`** = `str`
- **`expires_in`** = `int`
- **`user_id`** = `int`
- **`username`** = `str`
- **`role`** = `int`
- **`plan`** = `str`

## class `RegisterResponse(BaseModel)`

- **`success`** = `bool`
- **`user_id`** = `int`
- **`username`** = `str`
- **`message`** = `str`
- **`verification_required`** = `bool`
- **`email_verification_available`** = `bool`

## class `UserResponse(BaseModel)`

- **`userId`** = `int`
- **`username`** = `str`
- **`email`** = `Optional[str]`
- **`email_verified`** = `bool`
- **`phone_number`** = `Optional[int]`
- **`role`** = `int`
- **`plan`** = `str`
- **`org_name`** = `Optional[str]`
- **`created_at`** = `Optional[str]`

## class `ProfileUpdateRequest(BaseModel)`

- **`username`** = `Optional[str]`
- **`phone_number`** = `Optional[int]`
- **`org_name`** = `Optional[str]`

### `validate_optional_username(cls, value)`

`@validator('username')`

## class `ResendVerificationRequest(BaseModel)`

- **`email`** = `str`

### `validate_resend_email(cls, value)`

`@validator('email')`

## Functions

### `async registration_status() -> Dict[str, Any]`

`@router.get('/registration-status', summary='Email registration capability')`

### `async login_for_access_token(login_data: LoginRequest, response: Response, db: Session = Depends(get_db), _rate = Depends(rate_limit('auth', 10, 60))) -> Dict[str, Any]`

`@router.post('/token', response_model=TokenResponse, status_code=status.HTTP_200_OK, summary='User login', description='Authenticate user and return access token', responses={200: {'description': 'Login successful'}, 401: {'description': 'Invalid credentials'}, 422: {'description': 'Invalid request format'}})`

Authenticate user and return JWT access token.

Purpose: Authenticate users and provide access tokens for API access

Args:
    login_data: Username and password credentials
    db: Database session
    
Returns:
    TokenResponse: Access token and user information
    
Raises:
    HTTPException: 401 if credentials are invalid

### `async register_user(register_data: RegisterRequest, _rate = Depends(rate_limit('auth', 5, 60)), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/register', response_model=RegisterResponse, status_code=status.HTTP_201_CREATED, summary='User registration', description='Register a new user account', responses={201: {'description': 'Registration successful'}, 400: {'description': 'User already exists or invalid data'}, 422: {'description': 'Invalid request format'}})`

Register a new user account.

Purpose: Create new user accounts with validation

Args:
    register_data: User registration information
    db: Database session
    
Returns:
    RegisterResponse: Registration confirmation and user info
    
Raises:
    HTTPException: 400 if user already exists

### `async logout(request: Request, response: Response, current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.post('/logout', summary='User logout', description='Logout the current user (client should clear token)', responses={200: {'description': 'Logout successful'}, 401: {'description': 'Not authenticated'}})`

Logout endpoint - clears the HttpOnly session cookie. Bearer-token
clients additionally discard their token client-side.

### `async resend_verification(payload: ResendVerificationRequest) -> Dict[str, Any]`

`@router.post('/resend-verification', summary='Resend signup verification email')`

### `async get_user_profile(request: Request, current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/profile', response_model=UserResponse, summary='Get user profile', description='Get profile information for the authenticated user', responses={200: {'description': 'Profile retrieved successfully'}, 401: {'description': 'Not authenticated'}})`

Get profile information for the currently authenticated user.

Purpose: Retrieve user profile data for authenticated users

Args:
    current_user: Authenticated user from JWT token
    
Returns:
    UserResponse: User profile information

### `async update_user_profile(payload: ProfileUpdateRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/profile', response_model=UserResponse, summary='Update user profile')`

## Internal functions

### `_supabase_signup_key() -> str`

Resolve the server-side key across legacy and current Supabase names.

### `_local_registration_fallback_enabled() -> bool`

Keep username registration available when email verification is down.

### `_supabase_error(response: requests.Response) -> tuple[str, str]`

Extract a loggable provider error code and a safe client message.

### `_google_only() -> None`

Independent username/password auth was removed — Google sign-in only.

### `_legacy_registration_status() -> Dict[str, Any]`
