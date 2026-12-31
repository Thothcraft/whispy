# `utils.conversations.layer`

<small>`utils/conversations/layer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/layer.py)</small>

Product by-id guard shared by readers outside the conversations router.

The supplied reader stays the owning database API, including injected test and
transaction clients. Recordings remain available to explicitly raw pipelines.

## Functions

### `read_product(reader, *args, **kwargs)`
