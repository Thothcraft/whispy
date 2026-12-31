# `server.v1.faces`

<small>`server/v1/faces.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/faces.py)</small>

Brain v1 face assets API — the eigenface asset store.

Implements the pipeline from gadm21/Face-recognition-using-PCA-and-SVD
as a service: a per-user PCA basis (mean face + eigenvectors) fitted
from enrolled photos and/or a face dataset, and a ``person_asset``
gallery of enrolled photos with their stored projections.

Edge devices pull ``GET /faces/basis`` (npz) + ``GET /faces/gallery``
and run ``pca-face-recognizer`` (whispy-model-face) locally: crop →
project → nearest gallery projection → ``person:<name>`` when the
distance is under ``max_distance`` ("very close"), else
``person:unknown``.

All rows are user-scoped — tenant isolation everywhere.

**`DEFAULT_IMAGE_SIZE`** = `64`

**`DEFAULT_COMPONENTS`** = `40`

**`DEFAULT_THRESHOLD_SIGMA`** = `2.0`


## class `BasisIn(BaseModel)`

- **`name`** = `str`
- **`image_size`** = `int`
- **`n_components`** = `int`
- **`npz_b64`** = `Optional[str]`
- **`images`** = `List[str]`
- **`max_distance`** = `float`

## class `PersonIn(BaseModel)`

- **`name`** = `str`
- **`photo_b64`** = `str`
- **`photo_mime`** = `str`
- **`basis_id`** = `Optional[int]`

## Functions

### `async upsert_basis(body: BasisIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/basis', status_code=201)`

Store a PCA basis: upload pre-fitted .npz or fit from images.

### `async get_basis(name: str = 'default', current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Response`

`@router.get('/basis')`

Latest basis as .npz bytes — the recognizer's model artifact.

### `async enroll_person(body: PersonIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/persons', status_code=201)`

Enroll a photo of a known person → stored PCA projection.

### `async list_persons(name: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/persons')`

### `async delete_person_asset(asset_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/persons/{asset_id}')`

### `async get_gallery(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/gallery')`

Latest basis metadata + all enrolled projections.

## Internal functions

### `_basis_math()`

### `_decode_image_b64(data_b64: str, image_size: int)`

base64 image → flattened float32 vector via the shared pipeline.

Decodes with PIL (lossless formats decode identically to cv2 on the
edge), then delegates gray/resize/normalize to
``whispy_model_face.basis.normalize_image`` — the exact preprocessing
the edge recognizer applies.

### `_fit_basis(vectors: List[np.ndarray], n_components: int, image_size: int = DEFAULT_IMAGE_SIZE) -> Dict[str, Any]`

SVD on the centered data matrix — shared implementation.

### `_serialize_basis(mean, eigenvectors, image_size, max_distance) -> bytes`

### `_load_basis(row: FaceBasis) -> Dict[str, Any]`

### `_project(basis: Dict[str, Any], vec: np.ndarray) -> List[float]`

### `_calibrate(gallery: Dict[str, List[List[float]]], sigma: float = DEFAULT_THRESHOLD_SIGMA) -> float`

Per-person calibrated ``max_distance`` — the shared
``whispy_model_face.basis.calibrate_threshold`` (mean + sigma·std of
each enrolled projection's distance to *its own person's* centroid).

A one-sample gallery calibrates to 0.0 → exact-match-only on the
edge; rejection can never be silently disabled.

### `_get_basis_row(db: Session, user_id: int, basis_id: Optional[int] = None) -> FaceBasis`
