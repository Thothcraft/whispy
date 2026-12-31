# `server.lab_grader`

<small>`server/lab_grader.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/lab_grader.py)</small>

Lab grading abstraction.

Notebook execution and LLM grading are deferred behind this interface;
no untrusted notebook is executed by Brain or the Hub in the initial
release. A future backend (isolated Docker workers, Modal, JupyterHub)
implements ``LabGrader`` and is swapped in via ``get_grader()``.

**`MAX_NOTEBOOK_BYTES`** = `20 * 1024 * 1024`


## class `GradeResult`

Decorators: `dataclass`

- **`score`** = `Optional[float]`
- **`max_score`** = `Optional[float]`
- **`passed`** = `Optional[bool]`
- **`feedback`** = `List[str]`
- **`artifacts`** = `List[Dict[str, Any]]`
- **`execution_status`** = `str`

## class `NotebookValidationError(ValueError)`

Raised when an uploaded .ipynb fails structural validation.

## class `LabGrader(ABC)`

Grades a lab submission. Implementations must be sandboxed if they
execute notebook code; Brain itself never executes submissions.

### `grade(self, notebook_path: str, lab_spec: Dict[str, Any], rubric: Optional[Dict[str, Any]], nb_meta: Dict[str, Any]) -> GradeResult`

`@abstractmethod`

## class `StructuralGrader(LabGrader)`

Initial adapter: structural checks only, no execution, no LLM.

Produces a provisional result and leaves ``status`` for a human or a
future execution backend to finalize. Missing required artifacts are
reported as feedback; score stays None so the submission remains
'pending' rather than auto-passed.

### `grade(self, notebook_path: str, lab_spec: Dict[str, Any], rubric: Optional[Dict[str, Any]], nb_meta: Dict[str, Any]) -> GradeResult`

## Functions

### `validate_notebook(raw: bytes) -> Dict[str, Any]`

Parse and structurally validate a .ipynb upload.

Returns extracted metadata: nbformat, cell counts, kernelspec,
whether outputs are present, and the lab metadata block if the
template embedded one (``metadata.thothcraft``).

### `check_required_artifacts(nb_meta: Dict[str, Any], required: List[str]) -> List[str]`

Return the list of required artifacts missing from the notebook.

Recognized artifacts: ``notebook``, ``outputs``, ``metrics``,
``figures``, ``conclusions``. ``metrics``/``figures``/``conclusions``
are detected heuristically from cell content until the execution
backend can extract real artifacts.

### `get_grader() -> LabGrader`

Return the active grader backend.

Swap point for a future sandboxed executor (Docker worker VM, Modal,
JupyterHub). Selected via LAB_GRADER env var; only 'structural' and
'manual' exist today.
