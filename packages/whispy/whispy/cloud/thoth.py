"""Thin client for a personal Edge Brain. Holds no persona, history or model."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from typing import Iterator, Optional

from ..errors import AuthError


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Thoth:
    def __init__(self, http, source: str = "sdk"):
        self.http = http
        self.source = source

    def _headers(self, accept):
        credential = self.http.token
        if not credential:
            raise AuthError("Sign in to your Edge Brain")
        headers = {"Accept": accept}
        if credential.startswith(("wk_", "tc_")):
            headers["X-Api-Key"] = credential
        else:
            headers["Authorization"] = "Bearer " + credential
        return headers

    def _call(self, method, path, body=None):
        url = self.http.base_url + "/v1/thoth/" + path
        headers = self._headers("application/json")
        raw = json.dumps(body).encode() if body is not None else None
        if raw is not None:
            headers["Content-Type"] = "application/json"
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())
        request = urllib.request.Request(url, data=raw, method=method, headers=headers)
        with opener.open(request, timeout=self.http.timeout) as response:
            return json.loads(response.read())

    def state(self):
        return self._call("GET", "state")

    def context(self):
        return self.state()["working_context"]

    def interests(self):
        return self._call("GET", "interests")["interests"]

    def runs(self):
        return self._call("GET", "runs")["runs"]

    def configure(self, **changes):
        persona = self.state()["persona"]
        return self._call("PUT", "persona", dict(persona, **changes))

    def delegate(self, prompt, *, plugin="coding", run_id=None):
        return self._call("POST", "runs", {"source": self.source, "prompt": prompt,
            "plugin": plugin, "run_id": run_id or uuid.uuid4().hex})

    def observe(self, kind, content, *, significant=False, event_id=None):
        return self._call("POST", "observations", {"id": event_id or uuid.uuid4().hex,
            "source": self.source, "kind": kind, "content": content, "significant": significant})

    def interrupt(self, turn_id=None):
        return self._call("POST", "interrupt", {"turn_id": turn_id})

    def turn(self, text, *, turn_id=None, complex=False):
        return self._call("POST", "turns", {"source": self.source, "thread_id": "main",
            "turn_id": turn_id or uuid.uuid4().hex, "text": text, "complex": complex})

    def ask(self, text, *, turn_id=None, complex=False):
        accepted = self.turn(text, turn_id=turn_id, complex=complex)
        for event in self.subscribe(after=0, turn_id=accepted["turn_id"]):
            if event["type"] == "turn.done":
                return event["data"]["text"]
            if event["type"] in {"turn.interrupted", "turn.error"}:
                raise RuntimeError(event["type"])
        raise ConnectionError("Thoth disconnected before the terminal event")

    def subscribe(self, after: Optional[int] = None, *, turn_id=None) -> Iterator[dict]:
        """SSE with bounded reconnects. Save seq and pass it as after to resume."""
        cursor = self.state()["seq"] if after is None else after
        headers = self._headers("text/event-stream")
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())
        for retry in range(4):
            params = {"after": str(cursor)}
            if turn_id:
                params["turn_id"] = turn_id
            url = self.http.base_url + "/v1/thoth/events?" + urllib.parse.urlencode(params)
            try:
                with opener.open(urllib.request.Request(url, headers=headers),
                                 timeout=max(30, self.http.timeout)) as response:
                    for line in response:
                        if not line.startswith(b"data: "):
                            continue
                        event = json.loads(line[6:])
                        if event["seq"] <= cursor:
                            continue
                        cursor = event["seq"]
                        yield event
                        if turn_id and event["type"] in ("turn.done", "turn.error", "turn.interrupted"):
                            return
            except urllib.error.HTTPError:
                raise
            except OSError:
                if retry == 3:
                    raise
            time.sleep(0.25 * (2 ** retry))
        raise ConnectionError("Thoth event stream disconnected")
