# `server.endpoints.webhook_endpoints`

<small>`server/endpoints/webhook_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/webhook_endpoints.py)</small>

Webhook endpoints for external service integrations (Twilio, etc.).

## Functions

### `async handle_twilio_incoming_message(request: Request, db: Session = Depends(get_db)) -> Response`

`@router.post('/incoming-message', summary='Handle Twilio incoming SMS', description='Process incoming SMS messages from Twilio webhook', responses={200: {'description': 'Message processed successfully'}, 400: {'description': 'Invalid message format'}, 401: {'description': 'Unauthorized phone number'}})`

Handle incoming SMS messages from Twilio and forward them to the query endpoint.

Purpose: Process SMS messages and provide AI responses via Twilio

Args:
    request: The incoming HTTP request containing Twilio webhook data
    db: Database session
    
Returns:
    Response: TwiML response for Twilio

### `async handle_twilio_message_status(request: Request, MessageSid: str = Form(...), MessageStatus: str = Form(...), db: Session = Depends(get_db)) -> Dict[str, str]`

`@router.post('/message-status', summary='Handle Twilio message status', description='Process message delivery status updates from Twilio', responses={200: {'description': 'Status update processed'}})`

Handle Twilio message status updates.

Purpose: Track SMS delivery status for monitoring and debugging

Args:
    request: HTTP request
    MessageSid: Twilio message ID
    MessageStatus: Message delivery status
    db: Database session
    
Returns:
    Dict: Status acknowledgment

### `async handle_twilio_incoming_call(request: Request, From: str = Form(None), To: str = Form(None), db: Session = Depends(get_db)) -> Response`

`@router.post('/incoming-call', summary='Handle Twilio incoming calls', description='Process incoming voice calls from Twilio webhook', responses={200: {'description': 'Call handled successfully'}})`

Handle incoming voice calls from Twilio.

Purpose: Provide voice interaction capabilities via Twilio

Args:
    request: HTTP request
    From: Caller's phone number
    To: Called number
    db: Database session
    
Returns:
    Response: TwiML response for call handling

### `async handle_transcription_callback(request: Request, From: str = Form(...), TranscriptionText: str = Form(...), TranscriptionStatus: str = Form(...), db: Session = Depends(get_db)) -> Dict[str, str]`

`@router.post('/transcription-callback', summary='Handle Twilio transcription callback', description='Process voice transcription from Twilio and provide AI response', responses={200: {'description': 'Transcription processed successfully'}})`

Handle voice transcription callback from Twilio.

Purpose: Process voice-to-text transcription and provide AI responses

Args:
    request: HTTP request
    From: Caller's phone number
    TranscriptionText: Transcribed text
    TranscriptionStatus: Transcription status
    db: Database session
    
Returns:
    Dict: Processing acknowledgment
