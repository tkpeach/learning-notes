---
name: ai-frontier-daily
description: Run or manage the learning-notes AI frontier daily report in its existing Codex chat, including its schedule, source cursors, and report files.
---

# AI 前沿日报

This skill applies only to the AI daily report at `/Users/ych/ryf/code/learning-notes/llm-daily/AI前沿日报` and its Codex automation.

## Execution mode

- Continue in the existing Codex chat window. Use a thread heartbeat for the daily 01:00 Asia/Shanghai run; do not create a standalone project cron task or a new chat for each report.
- Do not set or override the model or reasoning effort in the automation or a follow-up message. Use the current chat's user-selected settings. The user will manually change model or move to another window when desired.
- When the existing thread already has a heartbeat, update it instead of creating a second one. Preserve any user-requested follow-up contained in that heartbeat.
- If the user later asks to move the daily run to another chat, first follow that explicit instruction and update the automation target accordingly. Do not move it proactively.

## Daily report

- This repository's report body is maintained directly as `YYYY-MM-DD.html`; `PROMPT.md` and `ReviewState.md` remain Markdown control files. Read the repository's [learning conventions](../../docs/learning-conventions.html) for HTML presentation, and follow `PROMPT.md` for the report contract.
- Use the repository's `assets/reading.css` via a relative link. Treat an existing completed HTML report and its state as completed work; do not recreate a Markdown report or rerun discovery merely because its file format changed.
- Read `PROMPT.md` and `ReviewState.md` in the report directory on every run. Treat `PROMPT.md` as the authority for sources, the 25-hour scan, per-source cursors, selection, writing, and output rules.
- Use Asia/Shanghai for the report date and scan window. Write the report and updated state in the existing directory. Do not change `PROMPT.md` during a scheduled report run.
- Keep process notes and cursor/state data out of the report. Give the final file path briefly, plus a Codex usage update only when the prompt's confirmed-new-announcement rule is met.
