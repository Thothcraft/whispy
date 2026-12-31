# `utils.media.video_frames`

<small>`utils/media/video_frames.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/media/video_frames.py)</small>

Video as stills: one sandboxed FFmpeg decode, then images the vision lane already reads.

A clip is never sent to a model as video. One FFmpeg pass samples a bounded set of
candidate frames (at most ``MAX_CANDIDATES``, at most ``MAX_CANDIDATE_FPS``). From those:

- the overview: up to ``MAX_SHEET_FRAMES`` frames chosen for visual change, tiled into one
  numbered contact sheet, so a clip costs about one image regardless of its length;
- the filmstrip: every candidate in one grid, kept so a later question about a time window
  can be answered with denser frames without keeping the original video.

The audio track stays on the existing voice-note transcription path.

**`MAX_SHEET_FRAMES`** = `6`

**`MAX_CANDIDATES`** = `48`

**`MAX_CANDIDATE_FPS`** = `4.0`

**`CELL_EDGE`** = `384`

**`STRIP_COLUMNS`** = `8`

**`KEYFRAME_SAMPLING_SECONDS`** = `120`

**`KEYFRAME_PASS_SECONDS`** = `25`

**`SEEK_PASS_SECONDS`** = `30`

**`_MAX_KEPT_LINES`** = `256`

**`_MAX_LINE_BYTES`** = `64 * 1024`

**`DECODE_TIMEOUT_SECONDS`** = `60`

**`MIN_FRAME_CHANGE`** = `6.0`

**`MAX_CLIENT_FRAME_PIXELS`** = `2048 * 2048`

**`END_MARGIN_SECONDS`** = `0.1`

**`_VIDEO_FORMATS`** = `'mov,matroska,webm,avi'`

**`_DURATION`** = `re.compile(b'Duration: (\\d+):(\\d\\d):(\\d\\d(?:\\.\\d+)?)')`

**`_VIDEO_STREAM`** = `re.compile(b'Stream #\\d+:\\d+[^\\n]*: Video: ')`

**`_PROBE_LINE`** = `re.compile(b'Duration: |Stream #')`

**`_PTS_TIME`** = `re.compile(b'Parsed_showinfo[^\\n]*? pts_time:\\s*(-?[0-9.]+)')`

**`_SCALE`** = `f'scale={CELL_EDGE}:{CELL_EDGE}:force_original_aspect_ratio=decrease:flags=bilinear'`


## class `VideoFramesError(ValueError)`

The clip has no decodable picture; the caller falls back to its audio alone.

## class `Filmstrip`

Decorators: `dataclass(frozen=True)`

- **`jpeg`** = `bytes`
- **`times`** = `tuple[float, ...]`
- **`columns`** = `int`
- **`cell_width`** = `int`
- **`cell_height`** = `int`

## class `VideoDigest`

Decorators: `dataclass(frozen=True)`

- **`duration`** = `float`
- **`sheet`** = `bytes`
- **`sheet_times`** = `tuple[float, ...]`
- **`strip`** = `Filmstrip`

## Functions

### `clock(seconds: float, tenths: bool = False) -> str`

m:ss, or m:ss.s for a short clip where frames are fractions of a second apart.

### `candidate_count(duration: float) -> int`

Frames from 0 to just before the end, at most 4 per second, at most MAX_CANDIDATES.

### `select_keyframes(frames: Sequence[Image.Image], limit: int = MAX_SHEET_FRAMES) -> list[int]`

First and last frame, then the frames most unlike those already chosen.

Farthest-point selection on a 16x16 luma signature. A near-static clip (a talking
head, a video note) stops at three frames instead of six copies of one picture.

### `contact_sheet(frames: Sequence[Image.Image], times: Sequence[float]) -> bytes`

Tile frames into one numbered JPEG; each cell is labelled with its number and time.

### `filmstrip(frames: Sequence[Image.Image], times: Sequence[float]) -> Filmstrip`

### `window_sheet(strip_jpeg: bytes, times: Sequence[float], columns: int, cell_width: int, cell_height: int, start: float, end: float, limit: int = MAX_SHEET_FRAMES) -> tuple[bytes, tuple[float, ...]]`

A contact sheet of up to ``limit`` filmstrip frames, evenly spaced inside [start, end].

### `digest_video(data: bytes, duration_hint: float = 0, executable: Optional[str] = None) -> VideoDigest`

Decode an untrusted clip to an overview sheet and filmstrip, or raise VideoFramesError.

File-only protocols and a demuxer allowlist keep a hostile container from fetching
remote resources; the decode is single-threaded and time-bounded.

### `digest_frames(images: Sequence[bytes], times: Sequence[float], duration: float) -> VideoDigest`

The same digest from frames a client already sampled (no video upload).

Untrusted images are decoded with Pillow's size guard, downscaled to the candidate edge,
and capped at ``MAX_CANDIDATES``; times are clamped to the clip and must ascend.

### `describe(duration: float, sheet_times: Sequence[float], transcript: str = '', tool_hint: bool = True) -> str`

The note the chat model sees for a video: length, frame times, and what was said.

## Internal functions

### `_decoder() -> str`

### `_run_keeping(command: list[str], keep: re.Pattern, timeout: float, check: bool = True) -> list[bytes]`

Run FFmpeg, draining stderr line by line and keeping only lines that match ``keep``.

Memory stays bounded however much a hostile or metadata-heavy file makes FFmpeg print:
non-matching lines are discarded as read and at most _MAX_KEPT_LINES are retained.
Raises subprocess.TimeoutExpired / CalledProcessError like subprocess.run.

### `_probe(executable: str, source: Path) -> tuple[float, bool]`

Container duration and whether a picture stream exists (FFmpeg banner, no output).

### `_base_command(executable: str) -> list[str]`

### `_load(paths: Sequence[Path]) -> list[Image.Image]`

### `_candidates(executable: str, source: Path, duration: float, directory: Path) -> tuple[list[Image.Image], list[float]]`

Up to MAX_CANDIDATES frames from 0 to just before the end, each with its real time.

One pass; the select filter decides which frames are scaled, logged and written, so the
output is bounded however the clip is encoded, and showinfo reports each written
frame's own presentation time.

- Up to KEYFRAME_SAMPLING_SECONDS: every frame is decoded and the first frame at or
  after each of ``count`` evenly spaced targets (0 … duration - 0.05) is taken.
- Longer: only keyframes are decoded (fast for a ten-minute clip), taking a keyframe
  once ``step`` seconds have passed since the last one taken; the tail can fall short
  of the end by up to one step plus one keyframe interval.

### `_seek_candidates(executable: str, source: Path, duration: float, directory: Path) -> tuple[list[Image.Image], list[float]]`

One accurate seek per target, inside a shared budget; for clips where every frame is a keyframe.

### `_seek_one(executable: str, source: Path, at: float, output: Path, deadline: float) -> Optional[float]`

Write the first frame at or after ``at`` seconds to ``output`` and return its real time.

``-copyts`` keeps the source timestamps through the seek, so showinfo reports the decoded
frame's own time (a 2 fps clip asked for 2.76 s answers with its 3.0 s frame).
None when nothing decoded there in time.

### `_signature(image: Image.Image) -> bytes`

### `_distance(a: bytes, b: bytes) -> float`

### `_font(size: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont`

### `_pad(frame: Image.Image, width: int, height: int) -> Image.Image`
