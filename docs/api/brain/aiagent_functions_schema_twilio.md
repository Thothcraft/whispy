# `aiagent.functions.schema.twilio`

<small>`aiagent/functions/schema/twilio.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/functions/schema/twilio.py)</small>

## class `TwilioSendMessageResponse(BaseModel)`

- **`message_sid`** = `str`
- **`status`** = `str | None`
- **`to`** = `str | None`
- **`date_created`** = `str | None`

## Functions

### `send_twilio_message(to_phone_number: str, message: str) -> Dict[str, Any]`

`@function_schema(name='send_twilio_message', description='Send an SMS via Twilio to a target phone number. Use E.164 format for the phone number (e.g., +14155552671).', required_params=['to_phone_number', 'message'])`

AI tool: Send an SMS using the server's Twilio integration.

Args:
    to_phone_number: Recipient phone number in E.164 format (e.g., +14155552671)
    message: Text message content

Returns:
    A dictionary with Twilio message metadata (SID, status, etc.)
