# `server.endpoints.dataset_endpoints`

<small>`server/endpoints/dataset_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/dataset_endpoints.py)</small>

Dataset and Model Registry Endpoints.

This module handles:
- Dataset creation and management
- File labeling for datasets
- Model artifact registry, upload, and deployment

**`PROCESSOR_TYPES`** = `{'rule', 'classical', 'torchscript', 'fusion'}`

**`VISIBILITIES`** = `{'private', 'community', 'official'}`


## class `CreateDatasetRequest(BaseModel)`

Request to create a new training dataset.

- **`name`** = `str`
- **`description`** = `Optional[str]`

## class `AddFilesToDatasetRequest(BaseModel)`

Request to add files with labels to a dataset.

- **`files`** = `List[Dict[str, Any]]`

## class `UpdateFileLabelRequest(BaseModel)`

Request to update a file's label.

- **`label`** = `str`

## class `RenameModelRequest(BaseModel)`

Request to rename a trained model.

- **`name`** = `str`

## class `DeployModelRequest(BaseModel)`

Request to deploy a trained model to a device.

- **`model_id`** = `int`
- **`device_id`** = `str`
- **`config`** = `Optional[Dict[str, Any]]`

## class `PretrainedDeployRequest(BaseModel)`

Request to deploy a built-in pretrained model to a device.

- **`device_id`** = `str`
- **`model_key`** = `str`
- **`config`** = `Optional[Dict[str, Any]]`

## Functions

### `async create_dataset(request: CreateDatasetRequest, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/create', response_model=Dict[str, Any])`

Create a new training dataset.

### `async list_datasets(db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/list', response_model=Dict[str, Any])`

List all datasets for the current user.

### `async get_file_line_count(file_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/files/{file_id}/line-count', response_model=Dict[str, Any])`

Get the number of data lines in a file (excluding header).

### `async list_trained_models(db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/models', response_model=Dict[str, Any])`

List all trained models for the current user.

### `async upload_torchscript_model(model: UploadFile = FormFile(...), metadata: str = Form(...), db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/upload', response_model=Dict[str, Any])`

Validate and store a self-contained user TorchScript classifier.

### `async list_model_registry(sensor: Optional[str] = None, task: Optional[str] = None, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/models/registry', response_model=Dict[str, Any])`

Public processor catalog: official + community models, plus the
caller's own private models. Filterable by sensor modality and task.

### `async resolve_registry_model(registry_name: str, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/models/registry/{registry_name:path}', response_model=Dict[str, Any])`

Resolve a registry name ('thothcraft/radar-occupancy-v2') to a model.

### `async create_rule_model(body: Dict[str, Any] = Body(...), db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/rule', response_model=Dict[str, Any], status_code=201)`

Register a config-only rule processor — no artifact upload.

Body: {name, rules: [{when, label, confidence?}], else?, params?,
       sensor?, task?, registry_name?, config_schema?}

### `async publish_model(model_id: int, visibility: str = 'community', registry_name: Optional[str] = None, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/{model_id}/publish', response_model=Dict[str, Any])`

Publish a model to the community registry (or set official — admin only).

### `async get_model_metadata(model_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/models/{model_id}/metadata', response_model=Dict[str, Any])`

Return the validated contract for one model owned by the account.

### `async delete_model(model_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.delete('/models/{model_id}', response_model=StandardResponse)`

Delete a trained model.

### `async pin_model(model_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/{model_id}/pin', response_model=StandardResponse)`

Pin a trained model to prevent auto-deletion.

### `async unpin_model(model_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/{model_id}/unpin', response_model=StandardResponse)`

Unpin a trained model to allow auto-deletion.

### `async rename_model(model_id: int, request: RenameModelRequest, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.put('/models/{model_id}/rename', response_model=StandardResponse)`

Rename a trained model.

### `async download_model(model_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/models/{model_id}/download')`

Download a trained model.

### `async deploy_model_to_device(model_id: int, request: DeployModelRequest, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/{model_id}/deploy')`

Queue a trained model for deployment to a specific device.

Uses a pull-based model: the deployment payload is stored in the DB and
the device picks it up on its next register/heartbeat cycle.  This works
correctly even when the device is behind NAT or a private network.

### `async deploy_pretrained_model_to_device(request: PretrainedDeployRequest, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/pretrained/deploy')`

Built-in semantic detectors were removed in favor of user models.

### `async list_deployments(db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/models/deployments')`

List all model deployments for the current user.

### `async set_deployment_activation(deployment_id: str, body: Dict[str, Any] = Body(...), db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/models/deployments/{deployment_id}/activation', response_model=Dict[str, Any])`

Queue remote enable/disable for a delivered user model.

### `async list_pending_deployments(current_user = Depends(get_current_user))`

`@router.get('/models/pending-deployments')`

Return pending model deployment requests for the current user.

Deployments are pushed directly to devices; no async queue exists yet.
This endpoint returns an empty list so the portal stops 405-erroring.

### `async cancel_deployment(deployment_id: str, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.delete('/models/deployments/{deployment_id}')`

Cancel a pending deployment.

### `async confirm_deployment(deployment_id: str, body: Dict[str, Any] = Body(default={}), current_user = Depends(get_current_user))`

`@router.post('/models/deployments/{deployment_id}/confirm')`

Confirm (accept/decline) a pending model deployment request.

### `async download_dataset(dataset_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/{dataset_id}/download')`

Download a full dataset as one zip archive grouped by label.

### `async get_dataset(dataset_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.get('/{dataset_id}', response_model=Dict[str, Any])`

Get dataset details including all files and labels.

### `async add_files_to_dataset(dataset_id: int, request: AddFilesToDatasetRequest, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.post('/{dataset_id}/files', response_model=Dict[str, Any])`

Add files with labels to a dataset.

### `async remove_file_from_dataset(dataset_id: int, file_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.delete('/{dataset_id}/files/{file_id}', response_model=StandardResponse)`

Remove a file from a dataset.

### `async update_file_label(dataset_id: int, file_id: int, request: UpdateFileLabelRequest, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.put('/{dataset_id}/files/{file_id}/label', response_model=StandardResponse)`

Update a file's label in a dataset.

### `async delete_dataset(dataset_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user))`

`@router.delete('/{dataset_id}', response_model=StandardResponse)`

Delete a dataset.

## Internal functions

### `_original_filename(stored_filename: str) -> str`

### `_file_content(file_record: File) -> Optional[bytes]`

### `_deployment_requests_allowed_for_device(device) -> bool`

### `_require_ai_model_plan(user) -> None`

Private model deployment is a Research-tier capability.
