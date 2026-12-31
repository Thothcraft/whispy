# `utils.enrichment.smart_refresh`

<small>`utils/enrichment/smart_refresh.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/smart_refresh.py)</small>

Load the smart-merge worker only for an owed survivor refresh.

Decode/admission also import the enrichment callback. Those lightweight paths
must not acquire the donor cleanup, task integration and storage dependencies.

## Functions

### `settle_survivor(uid: str, conversation_id: str, *, owner: str, skip_processing: bool = False) -> None`
