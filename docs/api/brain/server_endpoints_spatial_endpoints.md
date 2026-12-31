# `server.endpoints.spatial_endpoints`

<small>`server/endpoints/spatial_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/spatial_endpoints.py)</small>

Spatial endpoints — spaces, zones, device placement, live spatial state.

A Space is a named physical area with an optional floor plan. Zones are
polygonal regions inside it. DevicePlacement positions a node's sensor
field-of-view on the plan so predictions (occupancy labels, radar XY
points) can be evaluated per-zone.

Occupancy rule v1 is deliberately simple: a zone is occupied when the
latest device predictions report occupancy, or when radar XY points
(transformed into plan coordinates) fall inside the zone polygon.

**`OCCUPIED_LABELS`** = `{'occupied', 'person', 'presence', 'moving', 'activity'}`

**`EMPTY_LABELS`** = `{'empty', 'unoccupied', 'no_person', 'vacant'}`


## class `SpaceIn(BaseModel)`

- **`name`** = `str`
- **`parent_id`** = `Optional[int]`
- **`floor_plan_file_id`** = `Optional[int]`
- **`width_m`** = `Optional[float]`
- **`height_m`** = `Optional[float]`

## class `ZoneIn(BaseModel)`

- **`name`** = `str`
- **`polygon`** = `List[List[float]]`

## class `PlacementIn(BaseModel)`

- **`space_id`** = `int`
- **`x`** = `float`
- **`y`** = `float`
- **`rotation_deg`** = `float`
- **`fov_deg`** = `float`
- **`range_m`** = `float`

## Functions

### `async list_spaces(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('', response_model=Dict[str, Any])`

### `async create_space(body: SpaceIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('', response_model=Dict[str, Any], status_code=201)`

### `async all_spaces_state(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/state', response_model=Dict[str, Any])`

Live spatial state for every space — the context API.

### `async get_space(space_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{space_id}', response_model=Dict[str, Any])`

### `async update_space(space_id: int, body: SpaceIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/{space_id}', response_model=Dict[str, Any])`

### `async delete_space(space_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{space_id}', response_model=Dict[str, Any])`

### `async create_zone(space_id: int, body: ZoneIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{space_id}/zones', response_model=Dict[str, Any], status_code=201)`

### `async delete_zone(space_id: int, zone_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{space_id}/zones/{zone_id}', response_model=Dict[str, Any])`

### `async set_device_placement(device_uuid: str, body: PlacementIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/devices/{device_uuid}/placement', response_model=Dict[str, Any])`

### `async remove_device_placement(device_uuid: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/devices/{device_uuid}/placement', response_model=Dict[str, Any])`

### `async space_state(space_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{space_id}/state', response_model=Dict[str, Any])`

## Internal functions

### `_get_space(db: Session, user: User, space_id: int) -> Space`

### `_get_device(db: Session, user: User, device_uuid: str) -> Device`

### `_point_in_polygon(x: float, y: float, polygon: List[List[float]]) -> bool`

Ray-casting point-in-polygon test.

### `_to_plan_coords(px: float, py: float, placement: DevicePlacement) -> tuple`

Rotate+translate a sensor-local XY point into plan coordinates.

### `_latest_predictions(db: Session, device: Device) -> List[Dict[str, Any]]`

Model predictions from the device's newest live chunks.

### `_occupancy_state(db: Session, device: Device, user_id: int, now: float) -> Optional[Dict[str, Any]]`

Read the canonical occupancy state produced from node predictions.

Radar/CSI node predictions are projected to ``occupancy.v1`` by the
authenticated node event path. The room endpoint previously ignored
that state and only inspected capture-chunk payloads, so a room could
show empty even while the live occupancy state said occupied.

### `_space_state(db: Session, space: Space) -> Dict[str, Any]`

Compute live spatial state for one space from placed devices.
