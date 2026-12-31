# `routers.people`

<small>`routers/people.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/people.py)</small>

People preferences that sit beside the /v1/users/people CRUD in routers/users.py.

## Functions

### `set_person_pinned(person_id: str, value: bool, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/people/{person_id}/pinned', tags=['v1'], response_model=Person)`

Pin (keep, and expect in conversations) or unpin a person. Returns the updated person.
