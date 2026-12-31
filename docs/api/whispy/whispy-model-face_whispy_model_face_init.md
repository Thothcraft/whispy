# `whispy-model-face.whispy_model_face`

<small>`whispy-model-face/whispy_model_face/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-face/whispy_model_face/__init__.py)</small>

whispy-model-face — face detection + eigenface recognition plugins.

Two ``Processor`` plugins:

- ``opencv-haar-face`` (:class:`HaarFaceModel`) — builtin OpenCV
  frontal-face detector. Emits ``face``/``no_face`` with boxes and
  base64 JPEG crops in ``detections`` so downstream models can consume
  the crop without re-detecting.

- ``pca-face-recognizer`` (:class:`EigenfaceRecognizer`) — eigenface
  recognition ported from gadm21/Face-recognition-using-PCA-and-SVD:
  crop → normalize → project into a PCA basis → nearest gallery
  projection by Euclidean distance → ``person:<name>`` when the
  distance is under ``max_distance`` ("very close"), else
  ``person:unknown``.

  The basis (mean + eigenvectors) and the gallery (name → projections)
  come from Brain's face asset store — ``GET /v1/faces/basis`` and
  ``GET /v1/faces/gallery`` — typically via
  :class:`whispy.cloud.faces.FaceGallery`. A basis can also be fitted
  locally from a face dataset (e.g. Olivetti) with
  :func:`whispy_model_face.basis.fit_basis` and pushed to Brain.

## class `HaarFaceModel(Processor)`

Builtin OpenCV frontal-face detector.

Emits ``face``/``no_face``; ``metadata.detections`` carries
``{box, crop_jpeg}`` per face so a downstream recognizer can consume
crops directly (the reference repo's detect→crop→recognize chain).

Config::

    {"scale_factor": 1.1, "min_neighbors": 5, "min_size": [50, 50],
     "input": "video", "emit_crops": true}

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `metadata(self) -> ProcessorMeta`

### `health(self) -> Dict[str, Any]`

### `predict(self, window: SensorWindow) -> Prediction`

## class `EigenfaceRecognizer(Processor)`

Eigenface recognizer — PCA projection + nearest-gallery match.

Config::

    {
        "basis": <npz bytes | dict>,        # mean + eigenvectors
        "gallery": {"name": [[weights]]},   # enrolled projections
        "max_distance": 12.0,               # "very close" cutoff;
                                            # 0 → calibrate_threshold
        "input": "video",
        "detect": true                      # haar-detect when no
                                            # upstream crop is given
    }

Crop sources, in order: ``window.metadata["face_crop"]`` (upstream
detector), ``window.metadata["detections"][0]["box"]``, own Haar
detection (``detect: true``), else the whole frame.

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `set_gallery(self, gallery: Dict[str, List[List[float]]], max_distance: Optional[float] = None) -> None`

Hot-swap the enrolled gallery (e.g. after FaceGallery pull).

``max_distance=None`` recalibrates from the new gallery; an
explicit value (including 0.0) is used verbatim.

### `set_basis(self, basis: Dict[str, Any]) -> None`

### `metadata(self) -> ProcessorMeta`

### `health(self) -> Dict[str, Any]`

### `predict(self, window: SensorWindow) -> Prediction`

**Internal methods**

### `_threshold(self) -> tuple`

Resolve the rejection cutoff → (value, state).

States: ``explicit`` (operator-set, used verbatim — 0.0 means
exact-match-only), ``calibrated`` (derived from the enrolled
gallery), ``uncalibrated`` (no gallery to calibrate from → 0.0,
fail-closed). The value is always a real number; rejection can
never be disabled by a missing/false-like threshold.

### `_crop(self, window: SensorWindow, frame) -> Optional[Any]`

## Internal functions

### `_decode_frame(sample) -> Optional[Any]`

SensorSample payload → ndarray (jpeg/png/rgb8/gray8/ndarray).

### `_latest_frame(window: SensorWindow, input_name: str)`

Bound input → latest decodable frame, else any camera sample.
