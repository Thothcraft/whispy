# `utils.memory_ingestion.source_routing`

<small>`utils/memory_ingestion/source_routing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/source_routing.py)</small>

Source routing scaffold for memory ingestion.

V8-3 introduces explicit route provenance without changing behavior. Future
source-specific tickets can make effective_source_type or route implementation
selectable here, but this scaffold is intentionally passthrough.

**`SOURCE_ROUTER_VERSION`** = `'source_router.v1'`


## class `SourceRouteDecision`

Decorators: `dataclass(frozen=True)`

- **`route_version`** = `str`
- **`declared_source_type`** = `str`
- **`effective_source_type`** = `str`
- **`reason`** = `str`
- **`metadata`** = `dict[str, Any]`

### `model_dump(self) -> dict[str, Any]`

## Functions

### `route_source(source: SourceDescriptor, *, route_family: str = 'current') -> SourceRouteDecision`

Return a route decision for V8 source routing.

V8-4 freezes the current strict chat behavior under route_family='v7a'.
Effective source type remains unchanged; future tickets may add behavior-changing
voice/OCR route families.
