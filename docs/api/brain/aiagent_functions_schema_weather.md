# `aiagent.functions.schema.weather`

<small>`aiagent/functions/schema/weather.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/functions/schema/weather.py)</small>

## class `WeatherResponse(BaseModel)`

- **`location`** = `str`
- **`forecast`** = `str`
- **`success`** = `bool`
- **`error`** = `str`

## Functions

### `get_weather_forecast(location: str) -> Dict[str, Any]`

`@function_schema(name='get_weather_forecast', description="Finds information the forecast of a specific location and provides a simple interpretation like, is going to rain, it's hot, it's super hot instead of warmer", required_params=['location'])`

Get weather forecast for a specific location.

Args:
    location: The location to get the weather forecast for
    
Returns:
    Dict containing the weather forecast information
