"""MQTT telemetry envelope contract (WSP-F1a).

``contracts/schemas/mqtt-envelope.schema.json`` is a byte-identical copy of the
frozen coordination schema; ``contracts/fixtures/mqtt/<subject>.json`` carries
one representative envelope per published subject. The room-node daemon and the
edge ingest both validate against this shape, so fixture drift fails here first.
"""

import json
import re
from pathlib import Path

import pytest

CONTRACTS = Path(__file__).resolve().parents[3] / "contracts"
SCHEMA_PATH = CONTRACTS / "schemas" / "mqtt-envelope.schema.json"
FIXTURE_DIR = CONTRACTS / "fixtures" / "mqtt"

SUBJECTS = [
    "occupancy.v1",
    "radar.features.v1",
    "csi.frame.v1",
    "radio.ble.v1",
    "audio.level.v1",
    "imu.window.v1",
    "actuator.status.v1",
]

_SUBJECT_RE = re.compile(r"^[a-z0-9_.]+\.v[0-9]+$")
_NODE_RE = re.compile(r"^[a-zA-Z0-9_-]+$")


def _envelope_errors(env):
    """Minimal structural check mirroring mqtt-envelope.schema.json (draft
    2020-12 validation lives in the edge acceptance lane; whispy itself stays
    dependency-free)."""
    errs = []
    if env.get("v") != 1:
        errs.append("v must be integer const 1")
    if not isinstance(env.get("ts"), (int, float)):
        errs.append("ts must be a unix-seconds number")
    if not isinstance(env.get("node_id"), str) or not _NODE_RE.match(env["node_id"]):
        errs.append("node_id must match ^[a-zA-Z0-9_-]+$")
    if not isinstance(env.get("subject"), str) or not _SUBJECT_RE.match(env["subject"]):
        errs.append("subject must match ^[a-z0-9_.]+\\.v[0-9]+$")
    if not isinstance(env.get("data"), dict):
        errs.append("data must be an object")
    extra = set(env) - {"v", "ts", "node_id", "subject", "data"}
    if extra:
        errs.append(f"additionalProperties violated: {sorted(extra)}")
    return errs


def test_mqtt_envelope_schema_vendored():
    schema = json.loads(SCHEMA_PATH.read_text())
    assert {"v", "ts", "node_id", "subject", "data"} <= set(schema["required"])
    assert schema["properties"]["v"]["const"] == 1
    assert schema["additionalProperties"] is False


@pytest.mark.parametrize("subject", SUBJECTS)
def test_mqtt_envelope_fixture_validates(subject):
    path = FIXTURE_DIR / f"{subject}.json"
    assert path.exists(), f"missing fixture {path}"
    env = json.loads(path.read_text())
    assert env["subject"] == subject
    assert _envelope_errors(env) == []


@pytest.mark.parametrize("subject", SUBJECTS)
def test_mqtt_envelope_fixture_jsonschema(subject):
    jsonschema = pytest.importorskip("jsonschema")
    schema = json.loads(SCHEMA_PATH.read_text())
    env = json.loads((FIXTURE_DIR / f"{subject}.json").read_text())
    jsonschema.Draft202012Validator(schema).validate(env)
