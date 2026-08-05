# Codex Interactive Mode

A Codex-native migration of [claude-code-interactive-mode](https://github.com/inadarei/claude-code-interactive-mode).

The plugin provides four workflows:

- Approval-first repository changes
- Safe project initialization with `AGENTS.md`
- Scoped project-context documentation and reusable skills
- Lightweight PR-session tracking and Markdown summaries

## Structure

```text
.codex-plugin/plugin.json
skills/
  careful-change-workflow/
  initialize-project/
  document-project-context/
  capture-pr-session/
```

## Installation

You have three installation options. For this plugin, skill-based installation is simplest because it currently contains skills and no MCP servers or app connectors.

#### 1. Project-wide — recommended for teams

Copy the skills into the target repository:

```
mkdir -p /path/to/project/.agents/skills
cp -R ~/codex-interactive-mode/skills/* \
  /path/to/project/.agents/skills/
```

Result:

```
project/
├── AGENTS.md
└── .agents/
    └── skills/
        ├── careful-change-workflow/
        ├── initialize-project/
        ├── document-project-context/
        └── capture-pr-session/
```

Commit `.agents/skills` so everyone receives the workflows. Put permanent project rules in the root `AGENTS.md`.

Use this when:

- Behavior should apply only to one repository
- Skills should be shared with collaborators
- Different repositories need different workflows

#### 2. Global skills — simplest personal installation

Copy the skills to your user skill directory:

```
mkdir -p ~/.agents/skills
cp -R ~/codex-interactive-mode/skills/* \
  ~/.agents/skills/
```

They will then be available across all your repositories.

For an approval-first workflow that should always apply, also add its essential instructions to:

```
~/.codex/AGENTS.md
```

Use this when:

- You want the workflows everywhere
- Installation is only for you
- You do not need plugin marketplace management

## Usage

After installing the plugin, ask Codex naturally:

```text
Initialize this repository for Codex.
Document this project's context.
Start PR-session tracking for TICKET-123.
Finish PR-session tracking for TICKET-123.
```

The migration deliberately does not copy Claude Code's broad permission configuration. Codex sandboxing and approvals remain under user or project policy. It also replaces private transcript parsing with a reviewable task summary because Codex task history is already persisted by the product.

The original post-edit context hook is expressed in the careful-change skill: after edits, Codex checks whether the nearest `AGENTS.md` became stale. This keeps the portable plugin valid without installing machine-level hooks.

## Development validation

Run the plugin and skill validators from the bundled Codex creator skills before distribution.

## Attribution

Derived from `inadarei/claude-code-interactive-mode`, copyright 2026 Irakli Nadareishvili, under the MIT License.
