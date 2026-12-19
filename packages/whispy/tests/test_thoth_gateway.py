from types import SimpleNamespace
from whispy.cloud.thoth import Thoth


def test_thoth_ask_reuses_shared_turn(monkeypatch):
    thoth = Thoth(SimpleNamespace(token="wk_test", base_url="https://brain.example", timeout=10))
    calls = []
    monkeypatch.setattr(thoth, "_call", lambda method, path, body=None:
        calls.append((method,path,body)) or {"turn_id":body["turn_id"]})
    def events(after, turn_id):
        assert after == 0
        assert turn_id == "same-turn"
        yield {"type":"turn.delta", "data":{"text":"shared"}}
        yield {"type":"turn.done", "data":{"text":"shared"}}
    monkeypatch.setattr(thoth, "subscribe", events)
    assert thoth.ask("Continue", turn_id="same-turn") == "shared"
    assert calls[0][2]["thread_id"] == "main"
    assert calls[0][2]["source"] == "sdk"
    assert thoth._headers("text/event-stream")["X-Api-Key"] == "wk_test"
