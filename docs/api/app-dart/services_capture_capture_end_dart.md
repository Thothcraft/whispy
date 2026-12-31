# `capture_end.dart`

<small>`services/capture/capture_end.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_end.dart)</small>

## enum `CaptureEndType`

Why a recording ended, as the phone can honestly claim it. A lost pendant
is `disconnect`, never user intent; the server stores it as unknown.

## extension `CaptureEndTypeWire on CaptureEndType`

## class `CaptureEndSignal`

One end of one recording. Times are this phone's clock: the server compares
them with recorded time, which is on the same clock. [lastSpeechAt] is null
when the VAD never scored speech in this recording; that is reported as it
is, never replaced by an invented time.

## class `CaptureEndDetector`

Decides when a pendant recording has ended. Owns one fact per recording:
the last moment the on-phone VAD heard speech. It is a second clock beside
the 2-second chunk seal, which must never clear it.

Pure and synchronous: no timer runs. The silence end is evaluated on each
incoming packet, so it costs one comparison while the pendant streams and
nothing when it does not. A recording with no speech has no silence end; an
explicit stop or a lost pendant is still reported, with no speech time.

### `_bind(String recordingSessionId)`

### `speech(String? recordingSessionId, DateTime at)`

The VAD scored a frame of [recordingSessionId] as speech at [at].
Speech after a silence end re-opens the recording: the next end carries a
later decision time and supersedes the earlier one on the server.

### `packet(String? recordingSessionId, DateTime now)`

A packet of [recordingSessionId] arrived at [now]. Returns the silence end
the first time the timer has run out since the last speech.

### `stopped(String? recordingSessionId, CaptureEndType type, DateTime now)`

The recording stopped for [type] at [now]. Null only when the lane never
journaled a packet of it. With no speech scored, the end is still
reported and carries no speech time.

## class `CaptureEndReporter`

Tells the server about an end, and tells it once more when all audio of
that recording up to the end has been accepted, so the final copy carries
zero pending files. Purely an observer of capture and upload: it seals
nothing, starts no upload and changes no chunk boundary. At most two accepted reports per end: the first, and the
one at zero. A report the server did not accept is retried on the next
accepted file. Latency information only: a marker that is never sent
changes nothing about custody or upload, and the server keeps its wait.

Held in memory by design. If the app dies before the resend, the recording
simply takes the server's ordinary wait.

### `report(CaptureEndSignal signal)`

Sends complete before later ones start, so a resend never overtakes the
first report of the same end.

### `uploadAccepted(String? recordingSessionId)`

A file of [recordingSessionId] was accepted by the server.

### `_forget(String id)`
