# `utils.multipart`

<small>`utils/multipart.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/multipart.py)</small>

**`MULTIPART_MAX_PART_SIZE_ATTR`** = `'_multipart_max_part_size'`

**`MULTIPART_LIMITS_ATTR`** = `'_multipart_limits'`

**`MB`** = `1024 * 1024`

**`APP_IMAGE_MAX_PART_SIZE`** = `10 * MB`

**`CHAT_FILE_MAX_PART_SIZE`** = `50 * MB`

**`IMPORT_MAX_PART_SIZE`** = `100 * MB`

**`PHONE_CALL_MAX_PART_SIZE`** = `5 * MB`

**`SPEECH_PROFILE_MAX_PART_SIZE`** = `50 * MB`

**`SYNC_AUDIO_MAX_PART_SIZE`** = `200 * MB`

**`VOICE_MESSAGE_MAX_PART_SIZE`** = `200 * MB`

**`MULTIPART_OVERHEAD_BYTES`** = `64 * 1024`


## class `MultipartLimits`

Whole-request limits for a multipart route, enforced while the body is parsed.

A route that declares them accepts only a multipart body (415 otherwise).

The route parses the form before its dependencies (auth, rate limits) run, and the
per-part cap bounds each part alone, so these bound what any request, signed in or
not, can make the server read and spool: file parts, other fields, and total bytes.

Decorators: `dataclass(frozen=True)`

- **`max_files`** = `int`
- **`max_fields`** = `int`
- **`max_body_size`** = `int`

## class `MultipartMaxPartSizeRoute(APIRoute)`

### `__init__(self, *args, **kwargs)`

### `get_route_handler(self) -> Callable`

## class `FileSizeLimitedMultiPartParser(MultiPartParser)`

### `async parse(self) -> FormData`

### `on_part_begin(self) -> None`

### `on_part_data(self, data: bytes, start: int, end: int) -> None`

## Functions

### `single_file_limits(part_size: int) -> MultipartLimits`

One file part, no other fields, and a body no larger than that file allows.

### `max_part_size(bytes_size: int)`

### `multipart_limits(limits: MultipartLimits) -> Callable[[_Endpoint], _Endpoint]`

Whole-request limits for a route that also declares ``max_part_size``.

### `async parse_multipart_form(request: Request, *, max_part_size: int, limits: MultipartLimits | None = None) -> FormData`

## Internal functions

### `_get_cached_form(request: Request) -> FormData | None`

### `_set_cached_form(request: Request, form: FormData) -> None`

### `_is_multipart(request: Request) -> bool`

### `_is_urlencoded(request: Request) -> bool`

### `_bad_form_request(detail: str) -> Exception`

### `async _size_limited_stream(request: Request, *, max_size: int, error: Callable[[str], Exception] = _bad_form_request)`

The request body, refused with ``error(detail)`` once it is, or declares it will be, over ``max_size``.
