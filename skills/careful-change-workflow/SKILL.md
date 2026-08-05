---
name: careful-change-workflow
description: Require an inspect, clarify, plan, approve, implement, and verify cycle for repository changes. Use whenever a user asks Codex to create, modify, move, or delete code or project files and wants an approval-first interactive workflow.
---

# Careful Change Workflow

1. Inspect the request, applicable `AGENTS.md` files, relevant code, callers, and tests without modifying files.
2. Ask only questions whose answers can materially change the implementation. Challenge unsafe or contradictory assumptions.
3. Present a concrete plan naming the files, approach, tradeoffs, and verification.
4. Ask whether to implement the plan, then stop. Do not treat the initial change request as approval.
5. After explicit approval, implement only the approved scope. Request fresh direction if the required scope materially changes.
6. Check whether the change invalidates the nearest applicable `AGENTS.md`; update it only when the documented behavior actually changed.
7. Run the smallest relevant checks plus any repository-required checks.
8. Report the outcome, verification, and remaining risks.

Do not use written approval as a substitute for Codex sandboxing, permission rules, or confirmation for destructive and external actions.
