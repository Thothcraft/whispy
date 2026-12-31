# `thoth.radio_evidence`

<small>`thoth/radio_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/radio_evidence.py)</small>

Bounded radio summaries on the existing observation/v1 uplink.

Raw IQ remains local. RSSI and CSI are link evidence, never a position fix.
Each physical receiver remains a separate source even on the same host.

## class `RadioEvidenceBridge`

### `__init__(self, node_id, interval_s = 5.0, capacity = 4096)`

### `consume(self, window, now = None)`
