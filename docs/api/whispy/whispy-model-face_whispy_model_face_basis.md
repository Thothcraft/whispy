# `whispy-model-face.whispy_model_face.basis`

<small>`whispy-model-face/whispy_model_face/basis.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-face/whispy_model_face/basis.py)</small>

Eigenface basis math — pure numpy, shared by Brain and edge devices.

Ported from gadm21/Face-recognition-using-PCA-and-SVD (reference impl,
Python 2.7): images are flattened to rows of a data matrix ``A``, the
mean face is subtracted, and PCA eigenvectors form the projection basis.
A face is recognized by projecting it into the basis and finding the
nearest stored projection by Euclidean distance.

The reference repo always returns the closest image — it has no
unknown-rejection. Here ``max_distance`` provides the "very close"
cutoff: distances above it yield ``person:unknown``.

Basis serialization is ``.npz`` bytes (mean, eigenvectors, image_size,
max_distance) so a basis trained anywhere — Brain ``/v1/faces/basis``
or a local dataset — travels as one artifact.

**`DEFAULT_IMAGE_SIZE`** = `64`

**`DEFAULT_COMPONENTS`** = `40`

**`DEFAULT_THRESHOLD_SIGMA`** = `2.0`


## Functions

### `normalize_image(image: Any, image_size: int = DEFAULT_IMAGE_SIZE) -> Optional[np.ndarray]`

Any grayscale/BGR/RGB ndarray → flattened float32 vector in [0,1].

Returns ``None`` for undecodable input. Color is averaged to gray —
the reference repo used BGR channels directly, but gray keeps the
basis small (image_size² dims) and is what face datasets provide.

### `fit_basis(images: Sequence[np.ndarray], image_size: int = DEFAULT_IMAGE_SIZE, n_components: int = DEFAULT_COMPONENTS) -> Dict[str, Any]`

Fit an eigenface basis from flattened/normalizable images.

Returns ``{mean, eigenvectors, image_size, n_components}`` where
``eigenvectors`` is (n_components, image_size²). Uses SVD on the
centered data matrix — same math as ``cv2.PCACompute`` in the
reference repo, without the OpenCV dependency.

### `fit_basis_normalized(vectors: Sequence[np.ndarray], image_size: int = DEFAULT_IMAGE_SIZE, n_components: int = DEFAULT_COMPONENTS) -> Dict[str, Any]`

Fit a basis from already-normalized vectors (``normalize_image``
output). Shared by Brain's enrollment path so the SVD math lives in
exactly one place.

### `project(basis: Dict[str, Any], image: Any) -> Optional[np.ndarray]`

Project an image into the basis → weight vector (n_components,).

### `distance(w1: Sequence[float], w2: Sequence[float]) -> float`

Euclidean distance between projections — the repo's find_distance.

### `nearest(gallery: Dict[str, List[Sequence[float]]], projection: Sequence[float]) -> Tuple[Optional[str], float]`

Nearest gallery projection → (name, distance). None if empty.

### `calibrate_threshold(gallery: Dict[str, List[Sequence[float]]], sigma: float = DEFAULT_THRESHOLD_SIGMA) -> float`

Default ``max_distance``: mean + sigma·std of each enrolled
projection's distance to its own person's centroid.

The reference repo has no threshold; this is the calibrated stand-in
for "very close". Tighten/loosen via the ``max_distance`` config.

### `serialize_basis(basis: Dict[str, Any]) -> bytes`

Basis dict → .npz bytes for storage/transport.

### `deserialize_basis(data: bytes) -> Dict[str, Any]`

.npz bytes → basis dict.

### `gallery_from_persons(persons: Iterable[Dict[str, Any]]) -> Dict[str, List[List[float]]]`

Brain ``/v1/faces/gallery`` person rows → {name: [projection]}.
