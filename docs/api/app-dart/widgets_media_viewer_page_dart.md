# `media_viewer_page.dart`

<small>`widgets/media_viewer_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/media_viewer_page.dart)</small>

## class `MediaViewerItem`

Full-screen photo viewer that replaces `FullScreenImageViewer` (a single network image, e.g.
app store thumbnails) and `PhotoViewerPage` (a paged gallery of base64 conversation photos).
Both did the same job — black background, `PhotoView` zoom/pan, a way to close — and differed
only in image source and whether a caption strip sat under the image, so they are one widget
now, configured per call site via [MediaViewerItem].

The one thing neither had: a share action. On macOS the equivalent viewer is the OS's own
Quick Look panel, which gives share / save / open-with for free because it's the system's
viewer, not ours. Mobile has no such panel, so this AppBar carries an explicit share button
instead — the one capability the OS handed macOS that mobile has to be given by hand.

## class `MediaViewerPage extends StatefulWidget`

## class `_MediaViewerPageState extends State<MediaViewerPage>`

### `_providerFor(int index)`

### `_bytesFor(int index)`

### `initState()`

### `dispose()`

### `_onPageChanged(int index) => setState(()`

### `_onDragUpdate(DragUpdateDetails details)`

### `_onDragEnd(DragEndDetails details)`

### `_share()`

### `_imageMimeType(String? header)`

Narrow a `Content-Type` header to an image type we are willing to name, or null when the
server said something we should not repeat to the share sheet.

### `_buildCaptionStrip(MediaViewerItem item)`

### `build(BuildContext context)`
