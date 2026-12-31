# `LocalSkillsStore.swift`

<small>`Chat/LocalSkillsStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/LocalSkillsStore.swift)</small>

## extension `Notification .Name`

## enum `LocalSkillsStore`

User-authored skills, stored locally at `~/.omi/skills/<slug>/SKILL.md` the way
Claude Code uses `~/.claude/skills`. The agent reads this directory directly
(pi native catalog, search_skills/load_skill, and the Swift compact catalog),
so saving a file is all it takes for a skill to reach chat. Users can also
drop skill folders in by hand.

## struct `Skill : Identifiable, Equatable`
