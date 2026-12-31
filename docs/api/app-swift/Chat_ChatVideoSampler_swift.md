# `ChatVideoSampler.swift`

<small>`Chat/ChatVideoSampler.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatVideoSampler.swift)</small>

## struct `SampledChatVideo`

A chat video reduced on device to what the backend reads: still frames and the audio track.

Uploading a whole clip costs the user bandwidth and the backend a decode; the chat model only
ever sees stills (`backend/utils/media/video_frames.py`). This samples the same candidate set
the server would (at most 48 frames, at most 4 per second, longest edge 384 px) and exports
the audio (AAC on macOS 15+, 16 kHz mono WAV on macOS 14), for `POST /v2/files/video`.

## struct `SampledChatAudio`

## enum `ChatVideoSamplerError : Error, LocalizedError`

## enum `ChatVideoSampler`
