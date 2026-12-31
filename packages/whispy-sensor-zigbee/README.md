# Room1 Zigbee

To use the USB coordinator, install `pip install '.[coordinator]'` in this package.
Keep the ESP32-C6 flashed with `room_coordinator` on its own port. The existing
passive capture driver does not participate in pairing.

```python
from whispy_sensor_zigbee.coordinator import Coordinator

radio = Coordinator("/dev/serial/by-id/<coordinator>")
inventory = radio.request()
for endpoint in inventory["devices"]:
    print(endpoint, radio.request("read", endpoint)["power"])
```

Only an explicit `radio.request("open")` allows new bindings for 60 seconds.
Use `close` to end joining early. IDs combine the IEEE address and endpoint.
Power and level writes require a matching reading. Treat an error or timeout
as uncertain state and read again before retrying.
