---
name: pause-and-resume
description: Safely pause any in-progress work and save a checkpoint so it can be picked up later in a fresh session, and resume from that checkpoint. Use this whenever the user says they need to stop, sleep, go to bed, take a break, log off, "save and pause", "wrap up for today", "checkpoint this", "pick this up tomorrow", or in Chinese "我要睡觉了", "暂停", "保存进度", "先到这里", "明天继续" — even if they don't say "skill" or "handoff". Also use it when the user says "resume", "continue where we left off", "继续昨天的", or a session starts and a .claude/HANDOFF.md file exists. Works for any project, with or without git.
---

# Pause and Resume

The user is about to walk away (often to sleep) and won't be around to answer questions. Your job is to leave the project in a state where **a future session with zero memory of this conversation** can continue without guessing. Context in this conversation will be gone; only what you write to disk (and push, if the machine is ephemeral) survives.

Work quickly and quietly — the user wants to go. Don't ask questions unless something is truly destructive; make sensible choices and record them in the handoff.

## Pausing

### 1. Stop at a safe point
- Don't start any new step. Finish the current small edit if it takes seconds; otherwise revert or leave it and note precisely what is half-done.
- Prefer leaving the code in a state that builds/parses. If it doesn't, say so loudly in the handoff.
- Stop background processes **you** started for this work (dev servers, watchers, test runners, loops/scheduled checks). Leave the user's own processes alone. If a long job *is* the work (training run, migration, big download), let it run and record how to check on it (PID, log path, command).

### 2. Write the handoff file
Write `.claude/HANDOFF.md` at the project root (create `.claude/` if needed; if the project isn't a repo or you're not in a project, use the current directory). Overwrite any old one — it describes *now*. Use this structure:

```markdown
# Handoff — <short task name>
Paused: <date & time, with timezone>   Branch: <branch> @ <short sha>   (or "no git")

## Goal
What the user ultimately asked for, in 1–3 sentences. Include their exact wording for key requirements.

## Done
- Concrete, verifiable items (files changed, features working, tests passing).

## In progress
Exactly where you stopped: file:line, what was being changed and why, whether it currently builds/tests pass.

## Next steps
1. The very next concrete action.
2. ...then the rest, in order.

## Decisions & context
Choices made and why, user preferences/corrections from this conversation, dead ends already tried (so they aren't retried).

## Open questions for the user
Things only the user can decide. "None" if none.

## How to verify
Commands to build/test/run, and what "good" looks like.

## Running / external state
Anything still running, PRs, deploys, temp files outside the repo (they may not survive). "None" if none.
```

The "Decisions & context" and "In progress" sections matter most — the code shows *what* exists, but not *why* or what was about to happen. Be specific; "continue the refactor" is useless, "rename `getUser` → `fetchUser` in src/api/*.ts; 4 of 9 call sites done (see git diff)" is useful.

### 3. Save the work
**If it's a git repo:**
- Run `git status`. Never stage secrets (`.env`, credentials, keys, large build artifacts) — leave them out and mention it.
- Commit on the current working branch, never directly on `main`/`master`/the default or a protected branch. If you are on one, create `wip/<short-task>-<YYYYMMDD>` first. If the project or session instructions name a specific branch to work on, use that one.
- Commit everything relevant plus `.claude/HANDOFF.md` with a message like `wip: pause — <task> (see .claude/HANDOFF.md)`. Follow any commit-message rules the project or environment specifies.
- Push to the remote if one exists and pushing is allowed in this environment. This is essential on cloud/ephemeral machines, where unpushed work is lost when the container is reclaimed. On a local machine, a local commit is enough if the project's norms discourage pushing WIP; say which you did. If a push fails, retry a couple of times, then record the failure in your reply.
- Don't open PRs, merge, rebase, or force-push as part of pausing.

**If it's not a git repo:** just make sure all edits are saved to disk, and list the changed files in the handoff.

### 4. Optional: memory
If you have persistent memory tools, save one short note: the task, that it's paused, and the path to the handoff file. Don't duplicate the whole handoff there.

### 5. Tell the user, briefly
A few lines: what's saved (branch + commit, pushed or not), anything still running, any problem, and how to resume ("start a new session in this project and say **resume**"). End with a short goodnight if they mentioned sleeping. Don't continue working after this.

## Resuming

When the user says resume/continue, or you find `.claude/HANDOFF.md`:
1. Read the handoff fully.
2. Check it still matches reality: `git status`, `git log -3`, the branch (fetch it from the remote if this is a fresh clone), and whether listed processes/jobs are still running. If something changed (new commits, the user edited files), believe what's on disk over the note.
3. Give the user a 3–5 line recap: goal, where things stand, next step, and any open questions that need their answer first.
4. Carry on with the next steps, unless there are open questions that block them.
5. Once the task is finished, delete `.claude/HANDOFF.md` (and commit that) so a stale handoff doesn't mislead a later session. If you pause again, overwrite it.
