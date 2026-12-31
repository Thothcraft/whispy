# `server.endpoints.ai_endpoints`

<small>`server/endpoints/ai_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/ai_endpoints.py)</small>

AI query processing endpoints.

## class `QueryRequest(BaseModel)`

- **`query`** = `str`
- **`chat_id`** = `Optional[str]`
- **`context`** = `Optional[Dict[str, Any]]`

### `validate_query(cls, v)`

`@validator('query')`

## class `QueryResponse(BaseModel)`

- **`success`** = `bool`
- **`query_id`** = `int`
- **`response`** = `str`
- **`chat_id`** = `str`
- **`timestamp`** = `str`

## Functions

### `async process_ai_query(request: Request, query_data: QueryRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/query', response_model=QueryResponse, status_code=status.HTTP_200_OK, summary='Process AI query', description='Process a query using AI and return the response', responses={200: {'description': 'Query processed successfully'}, 400: {'description': 'Invalid query'}, 401: {'description': 'Not authenticated'}, 500: {'description': 'AI processing error'}})`

Process an AI query and return the response.

Purpose: Handle AI query processing with memory management and conversation tracking

Args:
    request: HTTP request object
    query_data: Query text and optional context
    current_user: Authenticated user
    db: Database session
    
Returns:
    QueryResponse: AI response and query metadata
