---
name: initialize-project
description: Initialize a new or legacy repository for Codex with concise persistent guidance and skill directories. Use when the user asks to instrument, initialize, onboard, or prepare a project for reliable Codex work.
---

# Initialize Project

1. Inspect the repository root, existing `AGENTS.md`, `.agents/`, `.codex/`, README, build files, and test configuration.
2. Preserve existing files. If guidance already exists, propose a small merge instead of replacing it.
3. Present a plan before writing anything.
4. After approval, create only what the repository needs:
   - Root `AGENTS.md` with a one-paragraph purpose, essential commands, conventions, and verification expectations.
   - `.agents/skills/` only when project-specific reusable workflows are identified.
   - Nested `AGENTS.md` files only at genuine module boundaries.
5. Do not create `.codex/config.toml` or broaden permissions unless the user explicitly asks. Respect the user's existing sandbox and approval settings.
6. Validate paths, remove duplicated guidance, and report every created or skipped file.

Offer the `document-project-context` skill when deeper repository mapping would add value.
