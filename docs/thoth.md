# Personal Edge Brain API

```python
from whispy import Client
client = Client(base_url="https://your-edge-brain", api_key="YOUR_SCOPED_KEY")
thoth = client.thoth
print(thoth.ask("What have I been working on?"))
print(thoth.context())
print(thoth.interests())
run = thoth.delegate("Review my research notes", plugin="files")
print(thoth.runs())
for event in thoth.subscribe():
    print(event["seq"], event["type"])
```

All interactions address the same owner thread; this SDK holds no persona or
local model. Use a trusted Edge endpoint instead of the default hosted URL.
Scopes: thoth:read, thoth:chat, thoth:observe, thoth:delegate, as required.
Use `turn_id` and `run_id` for retries. Preserve the last consumed sequence
and supply `subscribe(after=seq)` when reconnecting. Use `interrupt(turn_id)`
to cancel a particular turn. Owner sessions can edit persona with configure().
