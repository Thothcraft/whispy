# `whispy.whispy.actuators.home_assistant`

<small>`whispy/whispy/actuators/home_assistant.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/home_assistant.py)</small>

Home Assistant actuator — REST service calls with real confirmation.

## class `HomeAssistantActuator(Actuator)`

Calls a Home Assistant ``/api/services/<domain>/<service>`` endpoint.

Config::

    {
        "base_url": "http://homeassistant.local:8123",
        "token": "<long-lived token>",
        "entity_id": "light.office_desk",
        "action": "turn_on",                 # or full "light.turn_on"
        "data": {"brightness": 255}          # extra service data
    }

``succeeded`` requires an HTTP 2xx from Home Assistant — the service
call was accepted by the provider.

- **`actuator_type`** = `'home_assistant'`

### `execute(self, action: Action, prediction: Prediction) -> ActionResult`
