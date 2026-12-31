# `server.schemas.auth`

<small>`server/schemas/auth.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/schemas/auth.py)</small>

Pydantic models for authentication and user management.

## class `RegisterRequest(BaseModel)`

Request model for user registration.

- **`username`** = `str`
- **`password`** = `str`
- **`phone_number`** = `Optional[str]`
- **`email`** = `Optional[EmailStr]`
- **`full_name`** = `Optional[str]`

Nested classes: `Config`

## class `LoginRequest(BaseModel)`

Request model for user login.

- **`username`** = `str`
- **`password`** = `str`
- **`device_id`** = `Optional[str]`
- **`device_name`** = `Optional[str]`
- **`device_type`** = `Optional[str]`

## class `TokenResponse(BaseModel)`

Authentication token response model.

- **`access_token`** = `str`
- **`token_type`** = `str`
- **`expires_in`** = `int`
- **`user_id`** = `int`
- **`username`** = `str`
- **`role`** = `str`

## class `UserResponse(BaseModel)`

User profile response model.

- **`id`** = `int`
- **`username`** = `str`
- **`email`** = `Optional[str]`
- **`phone_number`** = `Optional[str]`
- **`full_name`** = `Optional[str]`
- **`is_active`** = `bool`
- **`role`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `Optional[datetime]`

Nested classes: `Config`

## class `RegisterResponse(BaseModel)`

Registration response model.

- **`user_id`** = `int`
- **`username`** = `str`
- **`message`** = `str`

## class `PasswordResetRequest(BaseModel)`

Request model for password reset.

- **`email`** = `EmailStr`

## class `PasswordResetConfirm(BaseModel)`

Request model for confirming password reset.

- **`token`** = `str`
- **`new_password`** = `str`

## class `ChangePasswordRequest(BaseModel)`

Request model for changing password.

- **`current_password`** = `str`
- **`new_password`** = `str`

## class `UpdateProfileRequest(BaseModel)`

Request model for updating user profile.

- **`email`** = `Optional[EmailStr]`
- **`phone_number`** = `Optional[str]`
- **`full_name`** = `Optional[str]`

### `validate_phone_number(cls, v)`

`@validator('phone_number')`

## class `TokenData(BaseModel)`

Token data model.

- **`username`** = `Optional[str]`
- **`user_id`** = `Optional[int]`
- **`scopes`** = `List[str]`

## class `ErrorResponse(BaseModel)`

Standard error response model.

- **`detail`** = `str`
