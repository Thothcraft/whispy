# `whispy.whispy.actuators.notification`

<small>`whispy/whispy/actuators/notification.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/notification.py)</small>

Notification actuator — publish a user-visible notification event.

Produces a normalized ``notification`` payload; the daemon's executor
bridge emits it as a Brain ``event`` frame → ``node_event`` row → SSE
stream/webhook subscribers → the mobile app's notification feed.

``succeeded`` means the payload was accepted onto the node's event
channel (the only delivery path the actuator can confirm locally); the
Brain event id travels in ``response.event_id`` when the frame is acked.

Config::

    {
        "title": "Thoth — {label}",
        "body":  "Room is now {label} ({confidence:.0%})",
        "severity": "info"               # info | warning | alert
    }

``title``/``body`` may reference ``{label}``, ``{confidence}``,
``{device_id}``, ``{timestamp}`` — formatted per prediction.

## class `NotificationActuator(Actuator)`

Emit a platform notification (Brain event channel).

- **`actuator_type`** = `'notification'`

### `execute(self, action: Action, prediction: Prediction) -> ActionResult`
