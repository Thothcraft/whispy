# `utils.screen_frames.palette`

<small>`utils/screen_frames/palette.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/palette.py)</small>

Server-side banner ground (palette) extraction.

Port of desktop/macos/Desktop/Sources/MeetingScreenshots/MeetingBannerPalette.swift
— read that file's header for the full reasoning. Short version: both the
macOS and web clients render the banner gradient from
ConversationScreenFrame.ground; neither samples pixels itself. A signed,
cross-origin GCS URL cannot reliably be read back via canvas.getImageData in
a browser, and two independent extractions (Swift on macOS, JS on web) would
drift from each other anyway. This module is the ONE extraction, run once
over the canonical bytes at approval time and persisted to Firestore —
never recomputed per read.

Two things a naive implementation gets wrong, both guarded against here:

1. A mean over hues returns mud — averaging a diff's reds and greens lands
   on a color that was never in the picture. This takes the *mode* (the
   heaviest bin of a 24-bin hue histogram), then refines only within that
   bin via a circular mean of its members.
2. Most screenshots have no hue at all. A terminal, a plain document: those
   are achromatic, and a mean over their noise still yields *some* angle.
   Below a weight floor this returns the neutral ground instead of
   inventing a confident but arbitrary color.

**`BIN_COUNT`** = `24`

**`CHROMA_FLOOR_PER_SAMPLE`** = `0.045`

**`MINIMUM_CONTRAST_FOR_WHITE`** = `4.5`

**`_SAMPLE_GRID`** = `16`

**`_NEUTRAL_HUE`** = `0.62`

**`_STOP_HUE_OFFSET`** = `0.06`

**`_STOP_SATURATION`** = `0.42`

**`_STOP_SATURATION_STEP`** = `0.13`

**`_STOP_BRIGHTNESS_START`** = `0.46`

**`_STOP_BRIGHTNESS_FLOOR`** = `0.16`

**`_STOP_BRIGHTNESS_STEP`** = `0.02`

**`_SECOND_STOP_BRIGHTNESS_DROP`** = `0.18`

**`_SECOND_STOP_BRIGHTNESS_FLOOR`** = `0.12`


## Functions

### `ground_from_rgb_samples(samples: List[Tuple[int, int, int]]) -> ScreenFrameGround`

Pure core, ported 1:1 from MeetingBannerPalette.ground(fromRGBA:).

### `compute_ground(canonical_jpeg_bytes: bytes) -> ScreenFrameGround`

Downsample the canonical JPEG to 16x16 RGB and derive its ground.

Called exactly once, at approval time, over the canonical bytes — see
module docstring. Never raises: any decode failure here falls back to
the neutral ground rather than blocking approval over a cosmetic field.

## Internal functions

### `_relative_luminance(r: float, g: float, b: float) -> float`

### `_contrast_with_white(hue: float, saturation: float, brightness: float) -> float`

### `_hex(hue: float, saturation: float, brightness: float) -> str`

### `_neutral_ground() -> ScreenFrameGround`

### `_stops_for_hue(hue: float) -> List[str]`

Two stops at a fixed saturation, darkened until white text clears AA
contrast on the lighter one. Yellows and cyans are much brighter than
blues at identical HSB brightness, so a constant isn't good enough —
this measures rather than assumes.
