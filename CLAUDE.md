# Circuit Analysis

## Workflow
- After any code change, open a GitHub issue (Circuit-Analysis/circuit-analysis.github.io) and post the summary in it.
  Ask before creating a new issue. The summary covers what changed and why, choices made, what was tested with results, and
  what isn't covered. Start with the current status (e.g. "not yet committed or pushed"). Write the body to
  a file and use `gh issue create --body-file`. Refer to files in code formatting and leave out absolute
  local paths. No labels, assignee or closing unless asked.
- No new issue for a one-line typo fix.
- If a follow-up only refines a change that already has an issue in this conversation, comment on that issue.
- Only commit or push when asked. Stage specific files, never `git add -A`.
- Reference the issue in the commit message as `Refs #N` (not `Fixes`, which would close it).
- Amend or force-push a published commit only when explicitly asked. Use `--force-with-lease`
  pinned to the old commit, and never on `main` without confirming first.
- Keep the `Co-Authored-By` trailer on commits Claude makes.

## Animations
- Voice new or changed videos straight away, and hand over the voiced versions for review. Don't stop for a
  silent-preview review. Check the pictures, captions and sound first.
- Always render at 30 FPS (1080p30), for silent and voiced videos. The chapter's `manim.cfg` sets this, so run
  `manim main.py SceneName` from the chapter's folder with no quality flag: `-qh` overrides it with 60 FPS.
- Before handing over, confirm the frame rate with `ffprobe`; the folder name alone doesn't prove it.
