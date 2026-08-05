#!/usr/bin/env python3
"""Track PR work without depending on Codex's private session format."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

TICKET_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$")


def git(*args: str) -> str | None:
    result = subprocess.run(
        ["git", *args], capture_output=True, text=True, check=False
    )
    value = result.stdout.strip()
    return value if result.returncode == 0 and value else None


def tracking_file() -> Path:
    git_path = git("rev-parse", "--git-path", "codex-interactive-mode/pr-tracking.json")
    return Path(git_path) if git_path else Path(".codex/pr-tracking.json")


def load() -> dict[str, dict[str, str | None]]:
    path = tracking_file()
    if not path.exists():
        return {}
    data = json.loads(path.read_text())
    if not isinstance(data, dict):
        raise SystemExit(f"Invalid tracking data in {path}")
    return data


def save(data: dict[str, dict[str, str | None]]) -> None:
    path = tracking_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def validate_ticket(ticket: str) -> None:
    if not TICKET_RE.fullmatch(ticket):
        raise SystemExit("Ticket must use 1-80 letters, digits, dots, dashes, or underscores")


def start(ticket: str) -> None:
    validate_ticket(ticket)
    data = load()
    if ticket in data:
        raise SystemExit(f"Ticket already active: {ticket}")
    data[ticket] = {
        "started_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "branch": git("branch", "--show-current"),
        "start_commit": git("rev-parse", "HEAD"),
    }
    save(data)
    print(json.dumps(data[ticket], indent=2))


def show(ticket: str) -> None:
    validate_ticket(ticket)
    data = load()
    if ticket not in data:
        raise SystemExit(f"Ticket is not active: {ticket}")
    print(json.dumps(data[ticket], indent=2))


def status(ticket: str | None) -> None:
    if ticket:
        show(ticket)
    else:
        print(json.dumps(load(), indent=2, sort_keys=True))


def finish(ticket: str) -> None:
    validate_ticket(ticket)
    data = load()
    if ticket not in data:
        raise SystemExit(f"Ticket is not active: {ticket}")
    entry = data.pop(ticket)
    save(data)
    print(json.dumps(entry, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("start", "show", "finish"):
        command_parser = subparsers.add_parser(command)
        command_parser.add_argument("ticket")
    status_parser = subparsers.add_parser("status")
    status_parser.add_argument("ticket", nargs="?")
    args = parser.parse_args()
    globals()[args.command](getattr(args, "ticket", None))


if __name__ == "__main__":
    main()
