# `routers.phone_calls`

<small>`routers/phone_calls.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/phone_calls.py)</small>

**`E164_PATTERN`** = `re.compile('^\\+[1-9]\\d{1,14}$')`


## class `VerifyPhoneNumberRequest(BaseModel)`

- **`phone_number`** = `str`

## class `VerifyPhoneNumberResponse(BaseModel)`

- **`verification_sid`** = `str`
- **`phone_number`** = `str`
- **`validation_code`** = `str`
- **`status`** = `str`

## class `CheckVerificationRequest(BaseModel)`

- **`phone_number`** = `str`

## class `CheckVerificationResponse(BaseModel)`

- **`verified`** = `bool`
- **`phone_number_id`** = `Optional[str]`

## class `PhoneNumberResponse(BaseModel)`

- **`id`** = `str`
- **`phone_number`** = `str`
- **`friendly_name`** = `Optional[str]`
- **`verified_at`** = `str`
- **`is_primary`** = `bool`

## class `PhoneNumbersResponse(BaseModel)`

- **`numbers`** = `list[PhoneNumberResponse]`

## class `PhoneMutationResponse(BaseModel)`

- **`success`** = `bool`

## class `TokenResponse(BaseModel)`

- **`access_token`** = `str`
- **`ttl`** = `int`
- **`identity`** = `str`

## Functions

### `verify_phone_number(request: VerifyPhoneNumberRequest, uid: str = Depends(auth.get_current_user_uid), _: None = Depends(rate_limit_dependency(endpoint='phone_verify', requests_per_window=5, window_seconds=3600)))`

`@router.post('/v1/phone/numbers/verify', response_model=VerifyPhoneNumberResponse, tags=['phone-calls'])`

Initiate phone number verification via Twilio caller ID validation.

### `check_phone_verification(request: CheckVerificationRequest, uid: str = Depends(auth.get_current_user_uid), _rate_limit: Any = Depends(rate_limit_dependency(endpoint='phone_verify_check', requests_per_window=30, window_seconds=60)))`

`@router.post('/v1/phone/numbers/verify/check', response_model=CheckVerificationResponse, tags=['phone-calls'])`

Check if a phone number has been verified. Poll this endpoint every 2s (60s timeout).

### `list_phone_numbers(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/phone/numbers', response_model=PhoneNumbersResponse, tags=['phone-calls'])`

List all verified phone numbers for the user.

### `remove_phone_number(phone_number_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/phone/numbers/{phone_number_id}', response_model=PhoneMutationResponse, tags=['phone-calls'])`

Remove a verified phone number.

### `get_phone_token(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/phone/token', response_model=TokenResponse, tags=['phone-calls'])`

Generate a Twilio access token for making VoIP calls.

### `async twiml_voice_webhook(request: Request)`

`@router.post('/v1/phone/twiml', tags=['phone-calls'], response_class=Response)`

TwiML webhook called by Twilio when a VoIP call is initiated from the client SDK.

Twilio POSTs form data with params set by ConnectOptions (To, CallId).
The 'From' field is the SDK identity (uid), NOT a phone number.
We look up the user's verified caller ID from the database.

## Internal functions

### `_redact_phone(number: str) -> str`

Redact a phone number for logging, showing only the last 4 digits.

### `_say(response: VoiceResponse, message: str) -> None`

Wrap twilio ``VoiceResponse.say`` — its params are untyped in the SDK.

### `_dial_number(dial: Dial, phone_number: str) -> None`

Wrap twilio ``Dial.number`` — its params are untyped in the SDK.

### `_append_dial(response: VoiceResponse, dial: Dial) -> None`

Wrap twilio ``VoiceResponse.append`` — its params are untyped in the SDK.
