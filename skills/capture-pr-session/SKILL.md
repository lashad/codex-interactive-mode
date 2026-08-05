---
name: capture-pr-session
description: Start, inspect, or finish lightweight PR-session tracking and generate an evidence-based Markdown summary from the current Codex task and Git changes. Use when the user mentions PR chat capture, starts work on a ticket, finishes ticket work, or wants a Codex work summary for a pull request.
---

# Capture PR Session

Resolve `scripts/pr_session.py` relative to this `SKILL.md` and invoke it with Python 3 from the repository root.

## Start

1. Require a ticket identifier.
2. Run `python3 <script> start <ticket>`.
3. Report the recorded UTC time, branch, and starting commit.

## Status

Run `python3 <script> status [ticket]` and report active entries.

## Finish

1. Run `python3 <script> show <ticket>`; stop if the ticket is not active.
2. Inspect current task context, `git status`, the diff from the recorded commit when available, and relevant test results.
3. Write `pr-chats/YY-MM-DD-HH-MM-<ticket>-summary.md` containing:
   - Goal and scope
   - Key decisions
   - Files changed
   - Verification performed
   - Remaining risks or follow-ups
4. Do not include secrets, hidden reasoning, raw credentials, or private tool output.
5. After the summary exists, run `python3 <script> finish <ticket>` to clear tracking.

Codex already persists task history, so this skill intentionally creates a reviewable summary instead of parsing private session-storage formats.
