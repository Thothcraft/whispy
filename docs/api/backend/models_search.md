# `models.search`

<small>`models/search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/search.py)</small>

## class `SearchOverviewFolder(BaseModel)`

One conversation folder with its non-discarded conversation count (null when it could not be counted).

- **`id`** = `str`
- **`name`** = `str`
- **`icon`** = `str`
- **`color`** = `str`
- **`count`** = `Optional[int]`

## class `SearchOverviewResponse(BaseModel)`

Counts behind the global-search tiles shown before the user types.

Every count is decoration: a failed aggregation reports null (never a
false 0) instead of failing the response.

- **`starred`** = `Optional[int]`
- **`folders`** = `List[SearchOverviewFolder]`
- **`recaps`** = `Optional[int]`
- **`memories`** = `Optional[int]`
- **`people`** = `Optional[int]`
- **`places`** = `Optional[int]`
