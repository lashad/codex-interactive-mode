---
name: document-project-context
description: Survey a repository and create concise root and directory-scoped AGENTS.md guidance plus genuinely reusable project skills. Use when Codex needs to document architecture, conventions, workflows, or legacy-project context for future sessions and collaborators.
---

# Document Project Context

1. Read applicable `AGENTS.md` files, README documents, manifests, build configuration, tests, and representative entry points.
2. Map real architectural boundaries, dependencies, commands, conventions, and failure-prone workflows. Do not infer undocumented claims without code evidence.
3. Decide the smallest useful guidance layout:
   - Keep root `AGENTS.md` focused on project-wide purpose, routing, commands, and verification.
   - Place specialized guidance in the closest relevant directory.
   - Avoid repeating parent guidance in child files.
4. Create project skills only for repeated workflows or domain rules that Codex should load on demand. Do not create skills merely to satisfy a quota.
5. Present the proposed files and their contents before modifying the repository.
6. After approval, make the changes and verify that every path and command is real.
7. Report created, updated, and intentionally skipped documentation.

Prefer concise routing guidance over an exhaustive architectural encyclopedia. Update documentation when code evidence conflicts with existing guidance.
