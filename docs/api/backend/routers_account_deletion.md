# `routers.account_deletion`

<small>`routers/account_deletion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/account_deletion.py)</small>

Owner-facing account deletion and restore endpoints.

## class `DeleteAccountRequest(BaseModel)`

- **`reason`** = `Optional[str]`
- **`reason_details`** = `Optional[str]`
- **`erase_now`** = `bool`

## class `AccountDeletionLossSummary(BaseModel)`

- **`held_recordings`** = `int`
- **`held_audio_seconds`** = `int`
- **`backlog_conversations`** = `int`
- **`backlog_seconds`** = `int`

## class `AccountDeletionStatusResponse(BaseModel)`

- **`status`** = `Optional[str]`
- **`pending_deletion`** = `bool`
- **`wipe_at`** = `Optional[datetime]`
- **`grace_period_days`** = `int`
- **`loss_summary`** = `AccountDeletionLossSummary`

## class `AccountDeletionActionResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `str`
- **`pending_deletion`** = `bool`
- **`wipe_at`** = `Optional[datetime]`

## class `AccountDeletionRestoreResponse(BaseModel)`

- **`status`** = `str`
- **`restored`** = `bool`
- **`billing_cancelled`** = `bool`

## Functions

### `delete_account(request: DeleteAccountRequest = DeleteAccountRequest(), grace: bool = False, uid: str = Depends(auth.get_current_user_uid_for_deletion_status))`

`@router.delete('/v1/users/delete-account', tags=['v1'], response_model=AccountDeletionActionResponse)`

### `get_account_deletion_status_endpoint(uid: str = Depends(auth.get_current_user_uid_for_deletion_status))`

`@router.get('/v1/users/deletion-status', tags=['v1'], response_model=AccountDeletionStatusResponse)`

Status plus metadata counts used by the account-deletion warning screen.

### `restore_account_deletion_endpoint(uid: str = Depends(auth.get_current_user_uid_for_deletion_status))`

`@router.post('/v1/users/restore-account', tags=['v1'], response_model=AccountDeletionRestoreResponse)`

Cancel a pending grace wipe while the deadline remains in the future.
