# Handoff — pause-and-resume skill
Paused: 2026-12-13 21:07 UTC   Branch: claude/youthful-ramanujan-whwbxd

## Goal
User asked: "make a skill for any project to save and pause whatever it is doing as i want to sleep".

## Done
- Wrote the skill `pause-and-resume` (copy saved at skills/pause-and-resume/SKILL.md).
- Packaged it as pause-and-resume.skill and sent it to the user (not installed anywhere yet).

## In progress
Nothing half-done. The skill was never tested with real runs.

## Next steps
1. User installs the skill: save/upload the .skill file, or copy skills/pause-and-resume/ into ~/.claude/skills/ on their machine.
2. Optional: test it (pause in a project with uncommitted changes, then resume in a new session) and adjust.
3. Optional: tune its description so it starts reliably on phrases like "我要睡觉了".

## Decisions & context
- Handoff note lives at .claude/HANDOFF.md. Work is committed on a work branch, never main, and pushed when the machine is temporary.
- The skill was deliberately kept to SKILL.md only, with no scripts.
- 2026-12-13: extended to work in chats without git, Blender and GameMaker (user wants it in their Blender and GameMaker projects in Claude).
- install.sh only installs the quant-trader skill; it does not install this one.

## Open questions for the user
- Should this skill stay in this repo, or does it belong somewhere else (it works for any project)?

## How to verify
In a Claude Code session with the skill installed, say "I want to sleep" → it should write .claude/HANDOFF.md, commit and report. Then say "resume" in a new session.

## Running / external state
None.
