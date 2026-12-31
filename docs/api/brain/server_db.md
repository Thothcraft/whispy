# `server.db`

<small>`server/db.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/db.py)</small>

Database Models Module for LMS Platform.

This module defines the database models and connection setup for the LMS platform.
It includes the User model and database connection configuration.

**`DATABASE_URL`** = `os.environ.get('DATABASE_URL')`

**`CLOUD_TABLES`** = `frozenset({'user_account', 'session', 'automation_key', 'org_membership', 'invite_code', 'payment', 'usage_counter', 'us`

**`EDGE_TABLES`** = `frozenset((t.name for t in Base.metadata.tables.values() if t.name not in CLOUD_TABLES))`

**`BRAIN_PROFILE`** = `os.getenv('BRAIN_PROFILE', 'full')`


## class `User(Base)`

User model representing registered users in the system.

This model stores user credentials and settings. The password is stored
as a hash, never in plain text.

- **`userId`** = `Column('user_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`username`** = `Column('username', String, unique=True, index=True, nullable=False)`
- **`hashed_password`** = `Column('hashed_password', String)`
- **`max_file_size`** = `Column('max_file_size', Integer, default=524288000)`
- **`role`** = `Column('role', SmallInteger, default=0)`
- **`phone_number`** = `Column('phone_number', BigInteger, nullable=True, unique=True, index=True)`
- **`plan`** = `Column('plan', String(50), default='free')`
- **`stripe_customer_id`** = `Column('stripe_customer_id', String(255), nullable=True)`
- **`stripe_subscription_id`** = `Column('stripe_subscription_id', String(255), nullable=True)`
- **`plan_expires_at`** = `Column('plan_expires_at', DateTime, nullable=True)`
- **`org_name`** = `Column('org_name', String(255), nullable=True)`
- **`email`** = `Column('email', String(320), nullable=True, unique=True, index=True)`
- **`email_verified`** = `Column('email_verified', Boolean, nullable=False, default=False)`
- **`supabase_auth_user_id`** = `Column('supabase_auth_user_id', String(36), nullable=True, unique=True, index=True)`
- **`firebase_uid`** = `Column('firebase_uid', String(128), nullable=True, unique=True, index=True)`
- **`language`** = `Column('language', String(16), nullable=True)`
- **`privacy_json`** = `Column('privacy_json', Text, nullable=True)`
- **`files`** = `relationship('File', back_populates='user')`
- **`queries`** = `relationship('Query', back_populates='user')`
- **`sessions`** = `relationship('Session', back_populates='user')`
- **`devices`** = `relationship('Device', back_populates='user')`
- **`org_memberships_as_member`** = `relationship('OrgMembership', foreign_keys='OrgMembership.member_id', back_populates='member')`
- **`org_memberships_as_org`** = `relationship('OrgMembership', foreign_keys='OrgMembership.org_id', back_populates='org')`

## class `File(Base)`

File model representing files uploaded by users.

Attributes:
    fileId: Unique identifier for the file
    filename: Name of the uploaded file
    userId: Foreign key to the user who uploaded the file
    path: Path where the file is stored on the server (nullable)
    size: Size of the file in bytes
    content: Binary content of the file
    content_type: MIME type of the file
    uploaded_at: Timestamp when the file was uploaded
    user: Relationship to the User who owns this file

- **`fileId`** = `Column('file_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`filename`** = `Column('file_name', String, nullable=False)`
- **`userId`** = `Column('user_id', Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`path`** = `Column('path', String, nullable=True)`
- **`size`** = `Column('size', Integer, nullable=False)`
- **`content`** = `Column('content', LargeBinary, nullable=True)`
- **`content_type`** = `Column('content_type', String(255), nullable=True)`
- **`uploaded_at`** = `Column('uploaded_at', DateTime, default=datetime.utcnow, index=True)`
- **`file_hash`** = `Column('file_hash', Text, nullable=True)`
- **`last_modified`** = `Column('last_modified', DateTime, nullable=True)`
- **`storage_path`** = `Column('storage_path', String(500), nullable=True)`
- **`sample_content`** = `Column('sample_content', Text, nullable=True)`
- **`data_type`** = `Column('data_type', String(50), nullable=True)`
- **`folder_id`** = `Column('folder_id', Integer, ForeignKey('folder.folder_id'), nullable=True, index=True)`
- **`labels`** = `Column('labels', Text, nullable=True)`
- **`user`** = `relationship('User', back_populates='files')`
- **`file_device_updates`** = `relationship('FileDeviceUpdate', back_populates='file')`
- **`folder`** = `relationship('Folder', back_populates='files')`

## class `Folder(Base)`

Folder model for organizing files.

Attributes:
    folderId: Unique identifier for the folder
    name: Name of the folder
    userId: Foreign key to the user who owns the folder
    parent_id: Foreign key to parent folder (nullable for root folders)
    created_at: Timestamp when the folder was created
    updated_at: Timestamp when the folder was last updated

- **`folderId`** = `Column('folder_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`name`** = `Column('name', String(255), nullable=False)`
- **`userId`** = `Column('user_id', Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`parent_id`** = `Column('parent_id', Integer, ForeignKey('folder.folder_id'), nullable=True, index=True)`
- **`created_at`** = `Column('created_at', DateTime, default=datetime.utcnow)`
- **`updated_at`** = `Column('updated_at', DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`
- **`description`** = `Column('description', Text, nullable=True)`
- **`user`** = `relationship('User', backref='folders')`
- **`files`** = `relationship('File', back_populates='folder')`
- **`children`** = `relationship('Folder', backref='parent', remote_side=[folderId])`

### `to_dict(self)`

## class `Query(Base)`

Query model representing AI queries made by users.

Attributes:
    queryId: Unique identifier for the query
    userId: Foreign key to the user who made the query
    chatId: Identifier for grouping related queries into conversations
    query_text: The text of the user's query
    response: The AI response to the query
    created_at: Timestamp when the query was made
    user: Relationship to the User who made this query

- **`queryId`** = `Column('query_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`userId`** = `Column('user_id', Integer, ForeignKey('user_account.user_id'), nullable=False)`
- **`chatId`** = `Column('chat_id', String, nullable=True)`
- **`query_text`** = `Column('query_text', Text, nullable=False)`
- **`response`** = `Column('response', Text, nullable=True)`
- **`created_at`** = `Column('created_at', DateTime, default=datetime.utcnow)`
- **`user`** = `relationship('User', back_populates='queries')`

## class `Session(Base)`

Session model for tracking user login sessions.

Attributes:
    sessionId: Unique identifier for the session
    userId: Foreign key to the user who owns this session
    token: Session token for authentication
    expires_at: Timestamp when the session expires
    user: Relationship to the User who owns this session

- **`sessionId`** = `Column('session_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`userId`** = `Column('user_id', Integer, ForeignKey('user_account.user_id'), nullable=False)`
- **`token`** = `Column('token', String, nullable=False)`
- **`expires_at`** = `Column('expires_at', DateTime, nullable=False)`
- **`user`** = `relationship('User', back_populates='sessions')`

## class `Device(Base)`

Device model representing user devices that interact with the platform.

- **`deviceId`** = `Column('device_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`userId`** = `Column('user_id', Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`device_uuid`** = `Column('device_uuid', String, unique=True, nullable=False, index=True)`
- **`device_name`** = `Column('device_name', String, nullable=False)`
- **`device_type`** = `Column('device_type', String, nullable=False, default='thoth')`
- **`last_seen`** = `Column('last_seen', DateTime, default=datetime.utcnow, index=True)`
- **`online`** = `Column('online', Boolean, default=False, index=True)`
- **`approved`** = `Column('approved', Boolean, default=False, index=True)`
- **`ip_address`** = `Column('ip_address', String, nullable=True)`
- **`mac_address`** = `Column('mac_address', String, nullable=True)`
- **`battery_level`** = `Column('battery_level', Integer, nullable=True)`
- **`hardware_info`** = `Column('hardware_info', Text, nullable=True)`
- **`user`** = `relationship('User', back_populates='devices')`
- **`file_device_updates`** = `relationship('FileDeviceUpdate', back_populates='device')`

### `to_dict(self)`

## class `DevicePairing(Base)`

Short-lived handshake used to bind a physical Thoth to thothHUB.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`device_uuid`** = `Column(String(255), nullable=False, index=True)`
- **`device_name`** = `Column(String(255), nullable=False)`
- **`device_type`** = `Column(String(50), nullable=False, default='thoth')`
- **`hardware_info`** = `Column(Text, nullable=True)`
- **`code_hash`** = `Column(String(64), nullable=False, unique=True, index=True)`
- **`secret_hash`** = `Column(String(64), nullable=False, unique=True, index=True)`
- **`status`** = `Column(String(20), nullable=False, default='pending', index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=True, index=True)`
- **`created_at`** = `Column(DateTime, nullable=False, default=datetime.utcnow)`
- **`expires_at`** = `Column(DateTime, nullable=False, index=True)`
- **`claimed_at`** = `Column(DateTime, nullable=True)`

## class `FileDeviceUpdate(Base)`

Model representing updates of files across devices.

- **`updateId`** = `Column('update_id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`fileId`** = `Column('file_id', Integer, ForeignKey('file.file_id'), nullable=False)`
- **`deviceId`** = `Column('device_id', Integer, ForeignKey('device.device_id'), nullable=False)`
- **`updated_at`** = `Column('updated_at', DateTime, default=datetime.utcnow)`
- **`file_hash`** = `Column('file_hash', Text, nullable=True)`
- **`file`** = `relationship('File', back_populates='file_device_updates')`
- **`device`** = `relationship('Device', back_populates='file_device_updates')`

## class `DeviceFile(Base)`

Model representing files that exist on a device.

Files start as on_device=True, on_cloud=False.
When uploaded to cloud, on_cloud becomes True and cloud_file_id is set.

- **`id`** = `Column('id', Integer, primary_key=True, autoincrement=True, index=True)`
- **`device_id`** = `Column('device_id', Integer, ForeignKey('device.device_id'), nullable=False, index=True)`
- **`user_id`** = `Column('user_id', Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`filename`** = `Column('filename', String, nullable=False)`
- **`size`** = `Column('size', BigInteger, nullable=True)`
- **`file_type`** = `Column('file_type', String, nullable=True)`
- **`created_at`** = `Column('created_at', DateTime, nullable=True)`
- **`modified_at`** = `Column('modified_at', DateTime, nullable=True)`
- **`on_device`** = `Column('on_device', Boolean, default=True)`
- **`on_cloud`** = `Column('on_cloud', Boolean, default=False)`
- **`cloud_file_id`** = `Column('cloud_file_id', Integer, ForeignKey('file.file_id'), nullable=True)`
- **`upload_requested`** = `Column('upload_requested', Boolean, default=False)`
- **`last_synced`** = `Column('last_synced', DateTime, default=datetime.utcnow)`
- **`metadata_json`** = `Column('metadata_json', Text, nullable=True)`
- **`device`** = `relationship('Device', backref='device_files')`
- **`user`** = `relationship('User')`
- **`cloud_file`** = `relationship('File')`

### `to_dict(self)`

## class `DeviceCaptureChunk(Base)`

Current-minute live analysis, optimized for frequent idempotent upserts.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`device_id`** = `Column(Integer, ForeignKey('device.device_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`minute`** = `Column(String(13), nullable=False)`
- **`chunk_index`** = `Column(Integer, nullable=False)`
- **`status`** = `Column(String(20), nullable=False, default='loading')`
- **`occupied`** = `Column(Boolean, nullable=True)`
- **`frame_count`** = `Column(Integer, nullable=False, default=10)`
- **`payload`** = `Column(Text, nullable=False, default='{}')`
- **`updated_at`** = `Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)`

### `to_dict(self)`

## class `DeviceCommand(Base)`

Durable portal/assistant command claimed by a device heartbeat.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`device_id`** = `Column(Integer, ForeignKey('device.device_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`command`** = `Column(String(40), nullable=False)`
- **`payload`** = `Column(Text, nullable=False, default='{}')`
- **`status`** = `Column(String(20), nullable=False, default='pending', index=True)`
- **`created_at`** = `Column(DateTime, nullable=False, default=datetime.utcnow)`
- **`delivered_at`** = `Column(DateTime, nullable=True)`
- **`completed_at`** = `Column(DateTime, nullable=True)`
- **`result`** = `Column(Text, nullable=True)`

### `to_dict(self)`

## class `DeviceCapture(Base)`

A durable logical capture session owned by exactly one device.

Unlike ``DeviceCaptureChunk`` (per-minute live analysis), this row is the
authoritative record of a capture request: it pins the capture to the
device that must run it and tracks a real lifecycle state
(requested → running → stopping → stopped/failed). This lets stop target
the correct device and prevents reporting unconfirmed work as done.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`capture_id`** = `Column(String(64), unique=True, nullable=False, index=True)`
- **`device_id`** = `Column(Integer, ForeignKey('device.device_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`state`** = `Column(String(20), nullable=False, default='requested', index=True)`
- **`sensors`** = `Column(Text, nullable=False, default='[]')`
- **`sample_counts`** = `Column(Text, nullable=False, default='{}')`
- **`created_at`** = `Column(DateTime, nullable=False, default=datetime.utcnow)`
- **`started_at`** = `Column(DateTime, nullable=True)`
- **`stopped_at`** = `Column(DateTime, nullable=True)`
- **`updated_at`** = `Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)`

### `to_dict(self)`

## class `AutomationKey(Base)`

A scoped automation credential for programmatic v1 access.

The raw key is shown once at creation; only its SHA-256 hash is stored.
``scopes`` is a JSON list such as ``["sensor:stream", "model:deploy"]``
that gates which operations the key may perform (§9.4 / §17).

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`key_hash`** = `Column(String(64), unique=True, nullable=False, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`name`** = `Column(String(120), nullable=False, default='')`
- **`scopes`** = `Column(Text, nullable=False, default='[]')`
- **`created_at`** = `Column(DateTime, nullable=False, default=datetime.utcnow)`
- **`last_used_at`** = `Column(DateTime, nullable=True)`
- **`revoked`** = `Column(Boolean, nullable=False, default=False, index=True)`

### `scope_list(self)`

### `to_dict(self)`

## class `TrainingDataset(Base)`

Dataset for training - groups files with labels.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`name`** = `Column(String(255), nullable=False)`
- **`description`** = `Column(Text, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`
- **`user`** = `relationship('User')`
- **`files`** = `relationship('DatasetFile', back_populates='dataset', cascade='all, delete-orphan')`

### `to_dict(self)`

## class `DatasetFile(Base)`

Links files to datasets with labels for training.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True, index=True)`
- **`dataset_id`** = `Column(Integer, ForeignKey('training_dataset.id', ondelete='CASCADE'), nullable=False, index=True)`
- **`file_id`** = `Column(Integer, ForeignKey('file.file_id'), nullable=False, index=True)`
- **`label`** = `Column(String(255), nullable=False)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`dataset`** = `relationship('TrainingDataset', back_populates='files')`
- **`file`** = `relationship('File')`

### `to_dict(self)`

## class `TrainedModel(Base)`

Stores completed trained models for deployment.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`job_id`** = `Column(String(255), nullable=True)`
- **`name`** = `Column(String(255), nullable=False)`
- **`architecture`** = `Column(String(50), nullable=True)`
- **`accuracy`** = `Column(Float, nullable=True)`
- **`size_bytes`** = `Column(BigInteger, nullable=True)`
- **`model_data`** = `Column(LargeBinary, nullable=True)`
- **`storage_path`** = `Column('storage_path', String(500), nullable=True)`
- **`config`** = `Column(Text, nullable=True)`
- **`is_pinned`** = `Column(Boolean, default=False)`
- **`processor_type`** = `Column(String(20), nullable=False, default='torchscript')`
- **`sensor`** = `Column(String(50), nullable=True)`
- **`task`** = `Column(String(50), nullable=True)`
- **`visibility`** = `Column(String(20), nullable=False, default='private')`
- **`registry_name`** = `Column(String(255), nullable=True, index=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`user`** = `relationship('User')`

### `to_dict(self)`

## class `DeviceDeployment(Base)`

Pending model deployments for pull-based delivery to devices.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`deployment_id`** = `Column(String(255), unique=True, nullable=False, index=True)`
- **`device_uuid`** = `Column(String(255), nullable=False, index=True)`
- **`model_id`** = `Column(Integer, nullable=False)`
- **`user_id`** = `Column(Integer, nullable=False)`
- **`payload`** = `Column(Text, nullable=False)`
- **`status`** = `Column(String(50), default='pending', index=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`delivered_at`** = `Column(DateTime, nullable=True)`

## class `Space(Base)`

A named physical area (room, floor, building) with an optional
floor plan. Devices are placed inside spaces; zones subdivide them.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`parent_id`** = `Column(Integer, ForeignKey('space.id'), nullable=True, index=True)`
- **`name`** = `Column(String(255), nullable=False)`
- **`floor_plan_file_id`** = `Column(Integer, ForeignKey('file.file_id'), nullable=True)`
- **`width_m`** = `Column(Float, nullable=True)`
- **`height_m`** = `Column(Float, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`zones`** = `relationship('Zone', back_populates='space', cascade='all, delete-orphan')`
- **`placements`** = `relationship('DevicePlacement', back_populates='space', cascade='all, delete-orphan')`

### `to_dict(self)`

## class `Zone(Base)`

A polygonal region inside a Space ('desk', 'bed').

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`space_id`** = `Column(Integer, ForeignKey('space.id', ondelete='CASCADE'), nullable=False, index=True)`
- **`name`** = `Column(String(255), nullable=False)`
- **`polygon_json`** = `Column(Text, nullable=False)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`space`** = `relationship('Space', back_populates='zones')`

### `to_dict(self)`

## class `DevicePlacement(Base)`

Where a device sits in a Space and what its sensors cover.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`device_id`** = `Column(Integer, ForeignKey('device.device_id', ondelete='CASCADE'), unique=True, nullable=False, index=True)`
- **`space_id`** = `Column(Integer, ForeignKey('space.id', ondelete='CASCADE'), nullable=False, index=True)`
- **`x`** = `Column(Float, nullable=False, default=0.0)`
- **`y`** = `Column(Float, nullable=False, default=0.0)`
- **`rotation_deg`** = `Column(Float, nullable=False, default=0.0)`
- **`fov_deg`** = `Column(Float, nullable=False, default=90.0)`
- **`range_m`** = `Column(Float, nullable=False, default=8.0)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`space`** = `relationship('Space', back_populates='placements')`
- **`device`** = `relationship('Device')`

### `to_dict(self)`

## class `OrgMembership(Base)`

Tracks which users belong to which organization accounts.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`org_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`member_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`status`** = `Column(String(20), default='pending', index=True)`
- **`invited_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`approved_at`** = `Column(DateTime, nullable=True)`
- **`invite_code`** = `Column(String(50), nullable=True)`
- **`org`** = `relationship('User', foreign_keys=[org_id], back_populates='org_memberships_as_org')`
- **`member`** = `relationship('User', foreign_keys=[member_id], back_populates='org_memberships_as_member')`

## class `InviteCode(Base)`

Organization invite codes that users can use to request membership.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`code`** = `Column(String(50), unique=True, nullable=False, index=True)`
- **`org_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`expires_at`** = `Column(DateTime, nullable=True)`
- **`max_uses`** = `Column(Integer, default=100)`
- **`uses_count`** = `Column(Integer, default=0)`
- **`is_active`** = `Column(Boolean, default=True)`
- **`org`** = `relationship('User', foreign_keys=[org_id])`

## class `Lab(Base)`

A reproducible computational experiment in a research track.

Labs are gated by the ``labs`` plan entitlement (Research), not by
organization membership. Each lab ships a notebook template that the
researcher completes with thothcraft-sdk and submits as ``.ipynb``.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`slug`** = `Column(String(120), nullable=False, unique=True, index=True)`
- **`title`** = `Column(String(255), nullable=False)`
- **`description`** = `Column(Text, nullable=True)`
- **`track`** = `Column(String(80), nullable=False, index=True)`
- **`level`** = `Column(String(20), default='beginner')`
- **`order_in_track`** = `Column(Integer, default=0)`
- **`objectives`** = `Column(Text, nullable=True)`
- **`template_path`** = `Column(String(500), nullable=True)`
- **`required_artifacts`** = `Column(Text, nullable=True)`
- **`rubric`** = `Column(Text, nullable=True)`
- **`max_score`** = `Column(Integer, default=100)`
- **`created_by`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`
- **`is_published`** = `Column(Boolean, default=True)`
- **`creator`** = `relationship('User', foreign_keys=[created_by])`
- **`submissions`** = `relationship('LabSubmission', back_populates='lab')`

## class `LabSubmission(Base)`

A researcher's notebook submission for a lab.

``status`` lifecycle: pending -> queued -> graded | failed.
Notebook execution is deferred behind the LabGrader abstraction; no
untrusted notebook code is executed by Brain.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`lab_id`** = `Column(Integer, ForeignKey('lab.id'), nullable=False, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`notebook_path`** = `Column(String(500), nullable=False)`
- **`notebook_metadata`** = `Column(Text, nullable=True)`
- **`status`** = `Column(String(20), default='pending', index=True)`
- **`execution_status`** = `Column(String(20), default='not_run')`
- **`score`** = `Column(Float, nullable=True)`
- **`max_score`** = `Column(Integer, nullable=True)`
- **`passed`** = `Column(Boolean, nullable=True)`
- **`feedback`** = `Column(Text, nullable=True)`
- **`artifacts`** = `Column(Text, nullable=True)`
- **`submitted_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`graded_at`** = `Column(DateTime, nullable=True)`
- **`lab`** = `relationship('Lab', back_populates='submissions')`
- **`user`** = `relationship('User', foreign_keys=[user_id])`

## class `AuditEvent(Base)`

Security-relevant audit trail.

Recorded for pairing, unpairing, data deletion, downloads, model
deployment and other sensitive actions. Append-only; never exposed
to end users.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=True, index=True)`
- **`device_id`** = `Column(Integer, ForeignKey('device.device_id'), nullable=True, index=True)`
- **`action`** = `Column(String(80), nullable=False, index=True)`
- **`detail`** = `Column(Text, nullable=True)`
- **`ip_address`** = `Column(String(64), nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow, index=True)`

## class `Payment(Base)`

Payment records linked to Stripe events.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`stripe_payment_intent`** = `Column(String(255), nullable=True)`
- **`stripe_invoice_id`** = `Column(String(255), nullable=True)`
- **`amount`** = `Column(Integer, nullable=False)`
- **`currency`** = `Column(String(10), default='usd')`
- **`plan`** = `Column(String(50), nullable=True)`
- **`status`** = `Column(String(50), default='pending')`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`user`** = `relationship('User', foreign_keys=[user_id])`

## class `ContextEntity(Base)`

A canonical context entity: person, device, space, or logical object.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`entity_key`** = `Column(String(255), nullable=False, index=True)`
- **`kind`** = `Column(String(80), nullable=False, index=True)`
- **`name`** = `Column(String(255), nullable=True)`
- **`attributes`** = `Column(Text, nullable=True)`
- **`retired_at`** = `Column(Float, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`

### `to_dict(self)`

## class `ContextRelationship(Base)`

Subject–predicate–object edge; valid_until=NULL means still valid.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`subject`** = `Column(String(255), nullable=False, index=True)`
- **`predicate`** = `Column(String(80), nullable=False, index=True)`
- **`object`** = `Column(String(255), nullable=False, index=True)`
- **`valid_from`** = `Column(Float, nullable=False)`
- **`valid_until`** = `Column(Float, nullable=True)`
- **`confidence`** = `Column(Float, default=1.0)`
- **`source`** = `Column(String(255), nullable=True)`
- **`provenance`** = `Column(Text, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self)`

## class `ContextEvidence(Base)`

One piece of evidence feeding a ContextState (append-mostly).

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`external_id`** = `Column(String(255), nullable=True)`
- **`evidence_key`** = `Column(String(255), nullable=False, index=True)`
- **`value`** = `Column(Text, nullable=True)`
- **`timestamp`** = `Column(Float, nullable=False, index=True)`
- **`source_id`** = `Column(String(255), nullable=True, index=True)`
- **`device_id`** = `Column(String(255), nullable=True, index=True)`
- **`prediction_id`** = `Column(String(255), nullable=True)`
- **`observation_id`** = `Column(String(255), nullable=True)`
- **`model_id`** = `Column(String(255), nullable=True)`
- **`model_version`** = `Column(String(80), nullable=True)`
- **`confidence`** = `Column(Float, nullable=True)`
- **`execution_class`** = `Column(String(40), nullable=True)`
- **`provenance`** = `Column(Text, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self)`

## class `ContextState(Base)`

A derived context statement with evidence links (current truth view).

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`state_key`** = `Column(String(255), nullable=False, index=True)`
- **`entity_id`** = `Column(String(255), nullable=False, default='', server_default='', index=True)`
- **`value`** = `Column(Text, nullable=True)`
- **`confidence`** = `Column(Float, default=1.0)`
- **`since`** = `Column(Float, nullable=False)`
- **`valid_until`** = `Column(Float, nullable=True)`
- **`evidence_ids`** = `Column(Text, nullable=True)`
- **`estimator`** = `Column(String(255), nullable=True)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`

### `to_dict(self)`

## class `ContextEvent(Base)`

Discrete transition emitted when a ContextState changes (append-only).

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`event_key`** = `Column(String(255), nullable=False, index=True)`
- **`event_type`** = `Column(String(20), nullable=False)`
- **`entity_id`** = `Column(String(255), nullable=True, index=True)`
- **`state_id`** = `Column(String(255), nullable=True)`
- **`value`** = `Column(Text, nullable=True)`
- **`previous_value`** = `Column(Text, nullable=True)`
- **`confidence`** = `Column(Float, nullable=True)`
- **`timestamp`** = `Column(Float, nullable=False, index=True)`
- **`provenance`** = `Column(Text, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow, index=True)`

### `to_dict(self)`

## class `AutomationRule(Base)`

A declarative automation rule evaluated by Brain's AutomationEngine.

``when``/``then`` are JSON payloads — no executable code is stored.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`name`** = `Column(String(255), nullable=False)`
- **`when`** = `Column(Text, nullable=False)`
- **`then`** = `Column(Text, nullable=False)`
- **`cooldown_s`** = `Column(Float, default=0.0)`
- **`enabled`** = `Column(Boolean, default=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`

### `to_dict(self)`

## class `AutomationRuleState(Base)`

Durable per-rule evaluator state — survives Brain restarts.

``matched`` is the edge-trigger latch and ``last_fired_at`` the
cooldown clock; both persist so a restart never re-fires a rule that
already fired for the current condition.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`rule_id`** = `Column(Integer, ForeignKey('automation_rule.id'), nullable=False, unique=True, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`matched`** = `Column(Boolean, default=False)`
- **`last_fired_at`** = `Column(DateTime, nullable=True)`
- **`last_execution_id`** = `Column(String(64), nullable=True)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`

## class `AutomationExecution(Base)`

One rule firing — links the triggering context to the actions it
dispatched, so the provenance chain
evidence → state → event → execution → action → result is queryable.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`execution_id`** = `Column(String(64), unique=True, nullable=False, index=True)`
- **`rule_id`** = `Column(Integer, ForeignKey('automation_rule.id'), nullable=False, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`rule_name`** = `Column(String(255), nullable=False)`
- **`trigger_state_id`** = `Column(Integer, nullable=True)`
- **`trigger_event_id`** = `Column(Integer, nullable=True)`
- **`trigger_snapshot`** = `Column(Text, nullable=True)`
- **`status`** = `Column(String(20), nullable=False, default='fired')`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self)`

## class `ActionRequest(Base)`

Canonical action request — durable, idempotent, expirable.

``action_id`` is the idempotency key: a replayed request with the
same id never executes twice. Dispatch targets the owning Thoth
node's authenticated local API; results are stored as canonical
ActionResult JSON.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`action_id`** = `Column(String(64), unique=True, nullable=False, index=True)`
- **`execution_id`** = `Column(String(64), nullable=True, index=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`device_id`** = `Column(String(255), nullable=False)`
- **`actuator_id`** = `Column(String(255), nullable=False)`
- **`operation`** = `Column(String(64), nullable=False)`
- **`params`** = `Column(Text, nullable=False, default='{}')`
- **`origin`** = `Column(String(255), nullable=False, default='')`
- **`status`** = `Column(String(20), nullable=False, default='queued', index=True)`
- **`attempts`** = `Column(Integer, default=0)`
- **`max_attempts`** = `Column(Integer, default=3)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`expires_at`** = `Column(DateTime, nullable=True)`
- **`dispatched_at`** = `Column(DateTime, nullable=True)`
- **`completed_at`** = `Column(DateTime, nullable=True)`
- **`last_error`** = `Column(Text, nullable=True)`
- **`result_json`** = `Column(Text, nullable=True)`
- **`correlation`** = `Column(Text, nullable=True)`

### `to_dict(self)`

## class `FaceBasis(Base)`

A PCA eigenface basis — mean face + eigenvectors as .npz bytes.

User-scoped: each user owns their basis (fitted from their enrolled
photos and/or a public face dataset for stability) and their gallery.
``max_distance`` is the calibrated "very close" cutoff used by the
edge recognizer for unknown rejection.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`name`** = `Column(String(255), nullable=False, default='default')`
- **`image_size`** = `Column(Integer, nullable=False, default=64)`
- **`n_components`** = `Column(Integer, nullable=False, default=0)`
- **`max_distance`** = `Column(Float, default=0.0)`
- **`data`** = `Column(LargeBinary, nullable=False)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self)`

## class `PersonAsset(Base)`

One enrolled photo of a known person + its PCA projection.

The assets DB for face recognition: ``photo`` keeps the enrolled
image (audit/re-enrollment), ``projection`` is the eigenface weight
vector the edge recognizer matches against. Multiple rows per
(user, name) = multiple photos of the same person.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`name`** = `Column(String(255), nullable=False)`
- **`basis_id`** = `Column(Integer, ForeignKey('face_basis.id'), nullable=False)`
- **`projection`** = `Column(Text, nullable=False)`
- **`photo`** = `Column(LargeBinary, nullable=True)`
- **`photo_mime`** = `Column(String(64), default='')`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self, include_projection: bool = True)`

## class `NodeEvent(Base)`

One node-originated event (trigger_fired, room_changed, metadata, …).

Rows arrive over the node↔Brain WebSocket (``/v1/node/ws`` event
frames) or via ``POST /v1/events`` and feed the portal/mobile
notification stream. ``external_id`` is the node's idempotency key —
a replayed event never duplicates.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`device_id`** = `Column(String(255), nullable=False, index=True)`
- **`kind`** = `Column(String(80), nullable=False, index=True)`
- **`data`** = `Column(Text, nullable=True)`
- **`ts`** = `Column(Float, nullable=False, index=True)`
- **`external_id`** = `Column(String(255), nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow, index=True)`

### `to_dict(self)`

## class `DescriptorCalibration(Base)`

Labeled physical-descriptor baseline uploaded by a node
(``calibration/v1`` doc — e.g. ``sleep``, ``empty_room``).

The context builder merges these into ``reference.user_calibrations``
so agents compare a live window's per-field stats against a measured,
labeled distribution instead of a fixed threshold. One row per
(user, label) — a re-calibrated label replaces its stats.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`device_id`** = `Column(String(255), nullable=False, index=True)`
- **`label`** = `Column(String(120), nullable=False)`
- **`doc`** = `Column(Text, nullable=False, default='{}')`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`

### `to_dict(self)`

## class `NodeRoom(Base)`

Cached ``room/v1`` document per node — Brain mirrors the node's
authoritative room doc so portal/mobile render without a live tunnel.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`device_id`** = `Column(String(255), unique=True, nullable=False, index=True)`
- **`doc`** = `Column(Text, nullable=False, default='{}')`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)`

### `to_dict(self)`

## class `UsageCounter(Base)`

Monthly plan-allocation counters (omi-style caps).

Counters only — never content. ``metric`` ∈ transcription_seconds |
chat_questions | words_transcribed | memories_created. ``period`` is
the UTC month ``YYYY-MM``.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`period`** = `Column(String(7), nullable=False, index=True)`
- **`metric`** = `Column(String(40), nullable=False)`
- **`value`** = `Column(Float, nullable=False, default=0.0)`
- **`updated_at`** = `Column(DateTime, default=datetime.utcnow)`

## class `UsageReport(Base)`

Idempotency ledger for Room1 usage reports: one row per
``(device, period, seq)`` so a retried report is never double counted.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id', ondelete='CASCADE'), nullable=False, index=True)`
- **`device_uuid`** = `Column(String(255), nullable=False, index=True)`
- **`period`** = `Column(String(7), nullable=False)`
- **`seq`** = `Column(Integer, nullable=False)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

## class `ApiUsage(Base)`

Metered node/cloud API activity (§4).

``source`` ∈ api|portal|dashboard|mobile — who initiated the call.
``kind`` ∈ prediction|deploy|capture|automation|actuate — inferred
from the relayed node path or supplied by the poster.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`device_id`** = `Column(String(255), nullable=False, index=True)`
- **`ts`** = `Column(Float, nullable=False, index=True)`
- **`source`** = `Column(String(40), nullable=False, default='api', index=True)`
- **`kind`** = `Column(String(40), nullable=False, index=True)`
- **`model_id`** = `Column(String(255), nullable=True)`
- **`latency_ms`** = `Column(Float, nullable=True)`
- **`tokens`** = `Column(Integer, nullable=True)`
- **`meta`** = `Column(Text, nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self)`

## class `EventSubscription(Base)`

Outbound webhook subscription — POST every matching node_event to a URL.

Deliveries are signed ``X-Thoth-Signature: sha256=<hmac(secret, body)>``
and retried with backoff (:class:`EventDelivery` rows). ``kinds`` is a
JSON list — empty/null means every kind.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`user_id`** = `Column(Integer, ForeignKey('user_account.user_id'), nullable=False, index=True)`
- **`url`** = `Column(String(1024), nullable=False)`
- **`secret`** = `Column(String(255), nullable=False, default='')`
- **`kinds`** = `Column(Text, nullable=True)`
- **`device_id`** = `Column(String(255), nullable=True)`
- **`enabled`** = `Column(Boolean, nullable=False, default=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`

### `to_dict(self)`

## class `EventDelivery(Base)`

One webhook delivery attempt chain — retries until terminal.

- **`id`** = `Column(Integer, primary_key=True, autoincrement=True)`
- **`subscription_id`** = `Column(Integer, ForeignKey('event_subscription.id'), nullable=False, index=True)`
- **`event_id`** = `Column(String(64), nullable=False, index=True)`
- **`status`** = `Column(String(20), nullable=False, default='queued', index=True)`
- **`attempts`** = `Column(Integer, nullable=False, default=0)`
- **`max_attempts`** = `Column(Integer, nullable=False, default=5)`
- **`next_attempt_at`** = `Column(Float, nullable=True)`
- **`last_status_code`** = `Column(Integer, nullable=True)`
- **`last_error`** = `Column(String(500), nullable=True)`
- **`created_at`** = `Column(DateTime, default=datetime.utcnow)`
- **`completed_at`** = `Column(DateTime, nullable=True)`

### `to_dict(self)`

## Functions

### `get_db()`

Dependency to get database session with retry logic.

Retries only cover the SELECT 1 connectivity probe. Once a session
is yielded, exceptions thrown back into the generator (e.g. a
QueuePool TimeoutError raised inside the route — itself an
OperationalError) must propagate, never resume: resuming after
throw() is what produced "generator didn't stop after throw()".

### `get_db_session()`

`@contextmanager`

Context manager for database sessions with automatic cleanup.

Same yield contract as get_db(): the retry loop wraps only the
connection probe — a body exception thrown into the yield
(ProgrammingError on a missing table, TimeoutError on an exhausted
pool, etc.) rolls back and propagates; it is NOT a retryable
connection failure.

### `test_database_connection()`

Test database connectivity and return status.

### `tables_for_profile(profile: str = BRAIN_PROFILE)`

Return the table list create_all should provision for a deploy profile.
