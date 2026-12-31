# `routers.listen.stt_callbacks`

<small>`routers/listen/stt_callbacks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/stt_callbacks.py)</small>

STT callback factory for ``ListenReceiver``.

Kept out of receiver.py for the file budget; every helper reads the receiver it
was built for, so the module stays a pure call-site with no state of its own.

## Functions

### `build_stt_callbacks(receiver: Any) -> Tuple[Any, Any, Optional[ProviderEpochTranslator]]`

Fresh legacy callbacks bound to one provider epoch's translator.

Every selected socket — initial fallback and send-path failover — gets
its own epoch translator created at callback-creation time, so a late
callback from an obsolete epoch can never be mapped through a later
epoch's accepted send spans. Without a capture timeline the callbacks
keep today's gate-remapping behavior exactly.

With the clock on and v2 persistence off (flag-off prod), the
non-passthrough callback keeps today's ``make_stream_callback``
semantics: the active gate's ``remap_segments`` runs on provider
timestamps before anything is persisted or emitted, and the epoch
translation only *attaches* the capture window (it never rewrites
``start``/``end``), so stored and WebSocket times are byte-identical
to the flag-off baseline. With v2 on, the send-map translation
replaces the gate mapper — both must never apply.

Each build also mints one SpeakerProviderEpoch: a reconnect under the
same provider name opens a fresh scope, and a late callback from a dead
stream stamps its own scope instead of the current epoch's.

### `attach_legacy_capture_window(segment: Dict[str, Any], timeline: CaptureTimeline) -> None`

Project translator-proven samples; preserve the original refusal when absent.
