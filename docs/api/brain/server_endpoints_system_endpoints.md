# `server.endpoints.system_endpoints`

<small>`server/endpoints/system_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/system_endpoints.py)</small>

System endpoints for health checks and system status.

## class `HealthCheckResponse(BaseModel)`

- **`status`** = `str`
- **`timestamp`** = `str`
- **`version`** = `str`
- **`environment`** = `str`

## Functions

### `async health_check() -> Dict[str, Any]`

`@router.get('/health', response_model=HealthCheckResponse, status_code=status.HTTP_200_OK, summary='Health check endpoint', description='Returns the health status of the API', responses={200: {'description': 'API is healthy'}, 503: {'description': 'API is unhealthy'}})`

Health check endpoint to verify API status.

Purpose: Provide system health status for monitoring and load balancers

Returns:
    HealthCheckResponse: System health information

### `async root() -> Dict[str, Any]`

`@router.get('/', summary='Root endpoint', description='Welcome message and API information', tags=['system'])`

Root endpoint providing API information.

Purpose: Provide basic API information and welcome message

Returns:
    Dict: API information and available endpoints

### `async database_health_check(force_refresh: bool = False) -> Dict[str, Any]`

`@router.get('/database/health', summary='Database health check', description='Detailed database connectivity and performance status', tags=['database', 'system'])`

Detailed database health check endpoint.

Purpose: Provide comprehensive database health information for monitoring

Args:
    force_refresh: Force a new health check instead of returning cached status

Returns:
    Dict: Detailed database health information

### `async account_entitlements(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/account/entitlements', summary='Current plan entitlements', description="Returns the caller's plan and its full entitlement set", tags=['account'])`

Single endpoint the Hub/CLI/app use to render plan-gated UI.

Returns the normalized plan (aliases like ``researcher`` → ``research``)
plus the account identity so CLI ``whoami`` can show exactly which
account and backend the token belongs to.

### `async storage_usage(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/storage/usage', summary='Cloud storage usage', description='Server-computed storage usage vs. plan quota', tags=['account'])`

Usage is computed from owned objects, never client-reported.
