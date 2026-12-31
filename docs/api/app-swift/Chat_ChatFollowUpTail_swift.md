# `ChatFollowUpTail.swift`

<small>`Chat/ChatFollowUpTail.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFollowUpTail.swift)</small>

## enum `ChatFollowUpTail`

The grounded closing question a typed answer ends with.

The realtime voice lane already ends about two thirds of its answers with a
question, and those sessions run about four turns. The typed lanes — the chat
window and the floating bar — end with one 4-9% of the time, and recall
answers never do, even though most of them have an obvious next hop into the
same source. This type is the typed lanes' half of closing that gap: the
model writes the question after a delimiter on its own final line, and the
client lifts it off the visible text into one tappable chip.

The delimiter, not a heuristic, is what makes the tail separable. Guessing
which trailing sentence of a free-form answer was "the follow-up" would
mis-fire on answers that legitimately end in a question, and would leave the
chip and the prose saying the same thing twice. Kept byte-identical to the
backend's `utils/chat_followup.py` so both lanes produce the same block.
