# `server.schemas.twilio`

<small>`server/schemas/twilio.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/schemas/twilio.py)</small>

Pydantic models for Twilio integration.

## class `MessageStatus(str, Enum)`

Status of a Twilio message.

- **`QUEUED`** = `'queued'`
- **`SENDING`** = `'sending'`
- **`SENT`** = `'sent'`
- **`DELIVERED`** = `'delivered'`
- **`UNDELIVERED`** = `'undelivered'`
- **`FAILED`** = `'failed'`
- **`RECEIVING`** = `'receiving'`
- **`RECEIVED`** = `'received'`
- **`ACCEPTED`** = `'accepted'`
- **`SCHEDULED`** = `'scheduled'`
- **`READ`** = `'read'`
- **`CANCELED`** = `'canceled'`

## class `MessageDirection(str, Enum)`

Direction of a Twilio message.

- **`INBOUND`** = `'inbound'`
- **`OUTBOUND_API`** = `'outbound-api'`
- **`OUTBOUND_CALL`** = `'outbound-call'`
- **`OUTBOUND_REPLY`** = `'outbound-reply'`

## class `MessageType(str, Enum)`

Type of message content.

- **`TEXT`** = `'text'`
- **`MEDIA`** = `'media'`
- **`VOICE`** = `'voice'`

## class `MessageRequest(BaseModel)`

Request model for sending a message via Twilio.

- **`to`** = `str`
- **`body`** = `str`
- **`from_`** = `Optional[str]`
- **`media_url`** = `Optional[List[HttpUrl]]`
- **`status_callback`** = `Optional[HttpUrl]`
- **`max_price`** = `Optional[float]`
- **`validity_period`** = `Optional[int]`

### `validate_phone_number(cls, v)`

`@validator('to', 'from_')`

## class `MessageResponse(BaseModel)`

Response model for a sent message.

- **`sid`** = `str`
- **`status`** = `MessageStatus`
- **`date_created`** = `datetime`
- **`date_sent`** = `Optional[datetime]`
- **`date_updated`** = `datetime`
- **`direction`** = `MessageDirection`
- **`from_`** = `str`
- **`to`** = `str`
- **`body`** = `Optional[str]`
- **`num_media`** = `int`
- **`num_segments`** = `int`
- **`price`** = `Optional[float]`
- **`error_code`** = `Optional[int]`
- **`error_message`** = `Optional[str]`
- **`uri`** = `str`

## class `IncomingMessage(BaseModel)`

Model for incoming Twilio SMS/webhook messages.

- **`message_sid`** = `str`
- **`account_sid`** = `str`
- **`from_`** = `str`
- **`to`** = `str`
- **`body`** = `str`
- **`num_media`** = `str`
- **`media_content_type`** = `Optional[str]`
- **`media_url`** = `Optional[HttpUrl]`
- **`message_status`** = `Optional[MessageStatus]`
- **`error_code`** = `Optional[int]`
- **`error_message`** = `Optional[str]`
- **`date_created`** = `Optional[datetime]`
- **`date_sent`** = `Optional[datetime]`
- **`date_updated`** = `Optional[datetime]`
- **`direction`** = `Optional[MessageDirection]`
- **`price`** = `Optional[float]`
- **`price_unit`** = `Optional[str]`
- **`api_version`** = `Optional[str]`

## class `CallStatus(str, Enum)`

Status of a Twilio call.

- **`QUEUED`** = `'queued'`
- **`RINGING`** = `'ringing'`
- **`IN_PROGRESS`** = `'in-progress'`
- **`COMPLETED`** = `'completed'`
- **`BUSY`** = `'busy'`
- **`FAILED`** = `'failed'`
- **`NO_ANSWER`** = `'no-answer'`
- **`CANCELED`** = `'canceled'`

## class `CallRequest(BaseModel)`

Request model for making a call via Twilio.

- **`to`** = `str`
- **`from_`** = `Optional[str]`
- **`url`** = `HttpUrl`
- **`method`** = `str`
- **`status_callback`** = `Optional[HttpUrl]`
- **`status_callback_event`** = `Optional[List[str]]`
- **`status_callback_method`** = `Optional[str]`
- **`timeout`** = `Optional[int]`
- **`record`** = `bool`
- **`recording_status_callback`** = `Optional[HttpUrl]`
- **`recording_status_callback_method`** = `Optional[str]`
- **`machine_detection`** = `Optional[str]`
- **`machine_detection_timeout`** = `Optional[int]`

### `validate_phone_number(cls, v)`

`@validator('to', 'from_')`

## class `CallResponse(BaseModel)`

Response model for a call.

- **`sid`** = `str`
- **`status`** = `CallStatus`
- **`from_`** = `str`
- **`to`** = `str`
- **`date_created`** = `datetime`
- **`date_updated`** = `datetime`
- **`start_time`** = `Optional[datetime]`
- **`end_time`** = `Optional[datetime]`
- **`duration`** = `Optional[int]`
- **`price`** = `Optional[float]`
- **`price_unit`** = `Optional[str]`
- **`direction`** = `str`
- **`answered_by`** = `Optional[str]`
- **`forwarded_from`** = `Optional[str]`
- **`caller_name`** = `Optional[str]`
- **`uri`** = `str`

## class `TranscriptionStatus(str, Enum)`

Status of a transcription.

- **`IN_PROGRESS`** = `'in-progress'`
- **`COMPLETED`** = `'completed'`
- **`FAILED`** = `'failed'`

## class `TranscriptionResponse(BaseModel)`

Response model for a transcription.

- **`sid`** = `str`
- **`status`** = `TranscriptionStatus`
- **`transcription_text`** = `str`
- **`recording_sid`** = `Optional[str]`
- **`call_sid`** = `Optional[str]`
- **`date_created`** = `datetime`
- **`date_updated`** = `datetime`
- **`duration`** = `Optional[int]`
- **`price`** = `Optional[float]`
- **`price_unit`** = `Optional[str]`
- **`language`** = `Optional[str]`
- **`uri`** = `str`
