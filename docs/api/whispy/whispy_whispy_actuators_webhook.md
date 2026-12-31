# `whispy.whispy.actuators.webhook`

<small>`whispy/whispy/actuators/webhook.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/webhook.py)</small>

Webhook actuator — signed HTTP POST to external endpoints.

## class `WebhookActuator(Actuator)`

POSTs a structured payload to a webhook endpoint.

Config::

    {
        "url": "https://hooks.slack.com/services/...",
        "method": "POST",
        "headers": {"X-Custom-Auth": "..."},
        "body": {"text": "Alert at {device_id}: {label}"},
        "hmac_secret": "optional-sha256-signing-key"
    }

``body`` values may reference ``{label}``, ``{confidence}``,
``{device_id}``, ``{timestamp}`` — formatted per prediction.
``succeeded`` requires an HTTP 2xx response.

- **`actuator_type`** = `'webhook'`

### `execute(self, action: Action, prediction: Prediction) -> ActionResult`

**Internal methods**

### `_render(template: Any, fmt: Dict[str, Any]) -> Any`

`@staticmethod`
