# thothcraft — system requirements

## Goals

1. **Private by default** — personal data lives on hardware the user owns (edge brain); the cloud stores identity, billing and sync metadata only.
2. **Local-first** — everything except remote access keeps working without internet.
3. **Open source across the board** — code, models and services.
4. **One identity** — Google sign-in only, one account across all clients and devices.
5. **Unified fleet** — every device advertises `thoth*` and is discoverable by service UUID.

## Capability requirements

| Area | Requirement | Owner repo(s) |
|---|---|---|
| **Files** | Notes: Obsidian-compatible markdown vault, synced via Syncthing | apps, brain |
| | Passwords: KeePass `.kdbx`, separate from notes, client-side decryption only | apps |
| | Cloud drives: Google Drive, OneDrive via rclone on the edge | brain |
| | Remote device storage & control: desktop LAN servers, KDE Connect protocol | apps, brain |
| | Sync: Syncthing with the edge brain as always-on peer | brain |
| **Communication** | Chat with the assistant | apps, brain |
| | Speech-to-text: faster-whisper on edge | brain |
| | Text-to-speech: Piper (Kokoro / Chatterbox optional) on edge | brain |
| **Context** | Occupancy, activity, localization from radar, CSI, BLE, IMU, audio | iot, whispy, brain |
| | Digital activity tracking (desktop screen/app activity) | apps, brain |
| | Wireless environment awareness: CSI, radar, BLE, Kismet | iot, whispy, brain |
| **Assistance** | Coding (opencode / agent SDKs) | brain, apps |
| | Office: email, calendar, meetings | brain |
| | Activity timeline (physical + digital) | brain, apps |
| | Initiator: proactive suggestions / notifications (ntfy) | brain |
| | Finances | brain (later) |
| | Smart home management (Home Assistant, MQTT actuators) | brain, iot |
| | Browsing (Playwright / browser-use, SearXNG) | brain |
| **Interfaces** | Home (chat + transcription), Timeline, Tasks, Files, Devices, Context — same navigation on all clients | apps |

## Quality requirements

| ID | Requirement |
|---|---|
| SYS-N1 | Edge brain hardware baseline: mini PC, ≥ 30 GB RAM, x86-64; GPU optional |
| SYS-N2 | Room node baseline: Raspberry Pi 5, sense-only workload |
| SYS-N3 | Clients reach the edge directly on LAN, via the cloud relay off-LAN; no port forwarding |
| SYS-N4 | All wire formats versioned (whispy contracts, MQTT subjects, REST `/v1`) |
| SYS-N5 | Secrets never in git; password vault never decrypted server-side |
| SYS-N6 | Encrypted edge backups to user cloud storage |
