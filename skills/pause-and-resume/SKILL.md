---
name: pause-and-resume
description: Safely pause any in-progress work and save a checkpoint so it can be picked up later in a fresh chat or session, then resume from it. Works in any project or chat — code repos, Blender scenes, GameMaker games, plain conversations in a Claude Project. Use this whenever the user says they need to stop, sleep, go to bed, take a break, log off, "save and pause", "wrap up for today", "checkpoint this", "pick this up tomorrow", or in Chinese "我要睡觉了", "暂停", "保存进度", "先到这里", "明天继续" — even if they don't mention a skill or handoff. Also use it when the user says "resume", "continue where we left off", "继续昨天的", or when a HANDOFF note is present in the project files, project knowledge, or pasted into the chat.
---

# Pause and Resume

The user is about to walk away (often to sleep) and won't be around to answer questions. Leave things so that **a future chat with zero memory of this one** can continue without guessing. This conversation's context will be gone; only what is saved somewhere lasting survives — files on disk, a pushed commit, the app's own saved file, or a note the user keeps.

Work quickly and quietly — the user wants to go. Don't ask questions unless something is destructive; make sensible choices and record them in the handoff.

## Pausing

### 1. Stop at a safe point
- Don't start a new step. Finish the current small change if it takes seconds; otherwise undo it or leave it and note exactly what is half-done.
- Prefer leaving things in a working state (code builds, scene opens, game runs). If not, say so loudly in the handoff.
- Stop background things **you** started (dev servers, watchers, test loops, scheduled checks). Leave the user's own alone. If a long job *is* the work (a render, a bake, a build, a training run), let it run and record how to check on it.

### 2. Save the actual work — use whichever applies (often more than one)

**A. App tools (Blender, GameMaker, other connected apps).** Save inside the app if you have tools that can:
- *Blender* (e.g. a Blender connector that runs Python): if the file has a path, `bpy.ops.wm.save_mainfile()`; if it was never saved (`bpy.data.filepath` is empty), `bpy.ops.wm.save_as_mainfile(filepath=...)` into the project folder with a clear name. Also keep a dated backup with `bpy.ops.wm.save_as_mainfile(filepath=".../<name>_pause_<YYYYMMDD>.blend", copy=True)`. Note in the handoff: which file, active scene, key object/collection names, modifiers or node setups being worked on, and render settings if relevant. Don't apply modifiers or delete anything just to "tidy up".
- *GameMaker*: make sure every edited file (GML scripts, object events, rooms, the `.yyp`) is written to disk. If the GameMaker IDE is open and you can't save from it, tell the user to press Ctrl+S (Cmd+S) before closing, because unsaved IDE changes can overwrite files you edited. Note in the handoff: which objects/scripts/rooms were changed, and the current behaviour vs. what's intended.
- *Other apps*: use the app's save action. If you have none, tell the user in one line exactly what to save before they close it.

**B. Git repo** (code, or a Blender/GameMaker project kept in git):
- Run `git status`. Never stage secrets (`.env`, credentials, keys) or huge build/cache output; mention anything left out.
- Commit on the current working branch, never directly on `main`/`master`/the default branch. If you're on one, create `wip/<short-task>-<YYYYMMDD>`. If the project or session names a branch to use, use that.
- Commit the work plus the handoff file: `wip: pause — <task> (see HANDOFF)`. Follow any commit-message rules the project has.
- Push if a remote exists and pushing is allowed — essential on cloud or temporary machines, where unpushed work disappears. On a local machine a local commit is fine if WIP pushes aren't the norm. Never open PRs, merge, rebase or force-push while pausing.

**C. Files on disk, no git:** just make sure everything is saved and list the changed files in the handoff.

**D. Chat only** (a Claude Project or conversation with no lasting files — e.g. planning, writing, Blender/GameMaker help where the user does the clicking): the handoff itself is the save. See step 3.

### 3. Write the handoff note
Put it where the next chat will find it:
- **Files on disk:** `.claude/HANDOFF.md` at the project root for code repos; for Blender or GameMaker projects, `HANDOFF.md` next to the `.blend` / `.yyp` file. Overwrite any older one — it describes *now*.
- **Chat only:** output it in your reply in one copyable block, and also as a downloadable file if you can create files. Tell the user to add it to the Project's files/knowledge (or paste it into the next chat) — that's how the next chat sees it.

Use this structure:

```markdown
# HANDOFF — <short task name>
Paused: <date & time, timezone>   Where: <repo+branch@sha / file path / "chat only">

## Goal
What the user ultimately wants, 1–3 sentences, with their exact wording for key requirements.

## Done
- Concrete, checkable items (files/objects/scripts changed, things working).

## In progress
Exactly where it stopped and whether it currently works.

## Next steps
1. The very next concrete action.
2. ...the rest, in order.

## Decisions & context
Choices made and why, user preferences and corrections, approaches already tried that failed.

## Open questions for the user
Things only the user can decide. "None" if none.

## How to check it
How to run/build/render/play it and what "good" looks like.

## Still running / outside state
Renders, builds, servers, PRs, temp files that may not survive. "None" if none.
```

"In progress" and "Decisions & context" matter most: the files show *what* exists, not *why* or what was about to happen. Be specific — not "keep working on the character", but "rigging `Hero_Armature`: arm IK done, leg IK not started; using Rigify, user rejected auto-weights on the cape".

### 4. Optional: memory
If you have persistent memory tools, save one short note: the task is paused, and where the handoff is. Don't copy the whole handoff.

### 5. Tell the user, briefly
A few lines: what's saved and where, anything still running, anything *they* must do before closing (e.g. "press Ctrl+S in GameMaker", "add the handoff to the Project files"), and how to resume: open a new chat in the same project and say **resume**. Add a short goodnight if they mentioned sleep. Then stop working.

## Resuming

When the user says resume/continue, or you see a HANDOFF note (in project files, project knowledge, or pasted in):
1. Read it fully. If you can't find one, ask the user to paste it or point you to it — don't guess.
2. Check it against reality where you can: git status/log and the branch (fetch it if this is a fresh clone), whether the `.blend` / `.yyp` and listed objects or scripts exist, whether listed renders or jobs finished. If they differ, trust what's actually there over the note.
3. Give a 3–5 line recap: goal, where things stand, the next step, and open questions that need answers first.
4. Carry on with the next steps, unless open questions block them.
5. When the task is finished, delete or clear the handoff (and commit that, if it's in git) so an old note doesn't mislead a later chat. If pausing again, overwrite it.
