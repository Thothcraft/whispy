"""Request/response driver for the dedicated Thothcraft ESP32-C6 coordinator.

A passive ZB_DATA sighting is never an enrolled device. Only the matching
request's binding-table response may be used to address an endpoint.
"""
import json
import re
import secrets
import threading
import time


class CoordinatorError(Exception):
    pass


def valid_target(value):
    return (isinstance(value, str) and
            bool(re.fullmatch(r"[0-9a-f]{16}:[1-9][0-9]{0,2}", value)) and
            int(value.split(":")[1]) <= 240 and not value.startswith("0000000000000000"))


class Coordinator:
    def __init__(self, port, *, factory=None, timeout=6):
        self.port, self.factory, self.timeout = port, factory, timeout
        self.serial = None
        self.lock = threading.Lock()

    def _connect(self):
        if self.factory:
            return self.factory()
        import serial
        stream = serial.Serial(baudrate=115200, timeout=.25, write_timeout=1, exclusive=True)
        stream.dtr = stream.rts = False
        stream.port = self.port
        stream.open()
        return stream

    def request(self, action="list", target=None, value=None):
        if action in ("open", "close", "list"):
            if target is not None or value is not None:
                raise ValueError("Unexpected field")
            cmd = action
        elif action in ("power", "read", "level", "remove") and valid_target(target):
            cmd = action + " " + target
            if action == "power" and isinstance(value, bool):
                cmd += " " + str(int(value))
            elif action == "level" and type(value) is int and 1 <= value <= 100:
                cmd += " " + str(value)
            elif action not in ("remove", "read") or value is not None:
                raise ValueError("Invalid value")
        else:
            raise ValueError("Invalid coordinator command or address")
        with self.lock:
            try:
                if self.serial is None:
                    self.serial = self._connect()
                prefix = ("TC1 " + secrets.token_hex(6) + " ").encode("ascii")
                self.serial.write(prefix + cmd.encode("ascii") + b"\n")
                until = time.monotonic() + self.timeout
                while time.monotonic() < until:
                    line = self.serial.read_until(b"\n", 4096)
                    if not line.startswith(prefix) or not line.endswith(b"\n"):
                        continue
                    data = json.loads(line[len(prefix):])
                    if not isinstance(data, dict) or data.get("ok") is not True:
                        raise CoordinatorError("Coordinator refused or could not confirm the command")
                    if action == "list":
                        ids = data.get("devices")
                        if not isinstance(ids, list) or not all(map(valid_target, ids)):
                            raise CoordinatorError("Invalid endpoint list")
                        data["devices"] = sorted(set(ids))
                    if target is not None and data.get("id") != target:
                        raise CoordinatorError("Wrong device response")
                    if action in ("power", "read") and type(data.get("power")) is not bool:
                        raise CoordinatorError("Missing switch reading")
                    if action == "power" and data["power"] is not value:
                        raise CoordinatorError("Power change not confirmed")
                    if action == "level" and data.get("level") != value:
                        raise CoordinatorError("Level change not confirmed")
                    return data
                raise CoordinatorError("No reply from the coordinator")
            except (OSError, ValueError, ImportError) as exc:
                if self.serial is not None:
                    self.serial.close()
                self.serial = None
                raise CoordinatorError("Coordinator serial connection failed") from exc

