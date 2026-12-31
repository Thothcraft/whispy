# `image_utils.dart`

<small>`utils/image/image_utils.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/image/image_utils.dart)</small>

## Functions

### `rotateImage(OrientedImage orientedImage)`

Rotates an image based on its orientation metadata.

This function decodes the image, applies the necessary rotation,
and re-encodes it as a JPEG.

Note: This implementation uses a lossy rotation method (decode, rotate, re-encode).
True lossless JPEG rotation is complex and not supported by the current image library.
This method serves as a reliable fallback for all rotation cases.
