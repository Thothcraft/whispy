# `server.thoth.plugins`

<small>`server/thoth/plugins.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/plugins.py)</small>

Read-only workers. Untrusted model proposals never become shell or coding tasks.

**`READ_ONLY`** = `frozenset({'timeline', 'files', 'interests', 'embeddings'})`


## Functions

### `embed(text)`

### `work(plugin, prompt, evidence, interests)`
