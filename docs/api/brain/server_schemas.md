# `server.schemas`

<small>`server/schemas.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/schemas.py)</small>

Pydantic Schemas Module for LMS Platform.

This module defines data models used for request validation and response
serialization throughout the application. All models extend from Pydantic's
BaseModel to provide automatic validation, serialization, and documentation.

## class `RegisterRequest(BaseModel)`

Schema for user registration request.

Validates incoming registration requests, ensuring they contain
the required username and password fields.

- **`username`** = `str`
- **`password`** = `str`
- **`role`** = `Optional[int]`
- **`phone_number`** = `Optional[int]`

## class `UserResponse(BaseModel)`

Schema for returning user information.

Excludes sensitive data like passwords.

- **`userId`** = `int`
- **`username`** = `str`
- **`max_file_size`** = `int`
- **`role`** = `int`
- **`phone_number`** = `Optional[int]`
- **`model_config`** = `ConfigDict(from_attributes=True)`
