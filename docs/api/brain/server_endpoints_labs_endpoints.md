# `server.endpoints.labs_endpoints`

<small>`server/endpoints/labs_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/labs_endpoints.py)</small>

Research Labs endpoints — gated by the ``labs`` plan entitlement.

A Lab is a reproducible computational experiment: the researcher
downloads a notebook template, works through it with thothcraft-sdk,
and submits the completed .ipynb. Grading goes through the LabGrader
abstraction; no untrusted notebook is executed by Brain.

**`SUBMISSION_DIR`** = `Path(os.getenv('LAB_SUBMISSION_DIR', 'data/lab_submissions'))`

**`TEMPLATE_DIR`** = `Path(os.getenv('LAB_TEMPLATE_DIR', 'lab-templates'))`


## Functions

### `async list_tracks(current_user: User = Depends(require_entitlement('labs')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/tracks')`

Track catalog with per-track lab counts and user progress.

### `async list_labs(current_user: User = Depends(require_entitlement('labs')), db: Session = Depends(get_db), track: Optional[str] = Query(None)) -> Dict[str, Any]`

`@router.get('')`

### `async get_lab(lab_id: int, current_user: User = Depends(require_entitlement('labs')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{lab_id}')`

### `async get_template(lab_id: int, current_user: User = Depends(require_entitlement('labs')), db: Session = Depends(get_db))`

`@router.get('/{lab_id}/template')`

Download the lab's notebook template.

### `async submit_lab(lab_id: int, notebook: UploadFile = FormFile(...), current_user: User = Depends(require_entitlement('labs')), db: Session = Depends(get_db), _rate = Depends(rate_limit('lab_submit', 10, 60))) -> Dict[str, Any]`

`@router.post('/{lab_id}/submit')`

Submit a completed .ipynb for grading.

Validates notebook structure, extracts metadata, persists the file,
then runs the configured LabGrader (structural checks only — no
execution). Resubmission replaces the previous attempt.

### `async get_submission(lab_id: int, current_user: User = Depends(require_entitlement('labs')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{lab_id}/submission')`

## Internal functions

### `_lab_dict(lab: Lab) -> Dict[str, Any]`

### `_submission_dict(sub: LabSubmission) -> Dict[str, Any]`

### `_my_submission(lab_id: int, user_id: int, db: Session) -> Optional[LabSubmission]`
