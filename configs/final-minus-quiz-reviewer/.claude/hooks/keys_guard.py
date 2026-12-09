#!/usr/bin/env python3
"""PreToolUse guard: keeps keys/ (the answer keys) away from the main conversation.

Allowed: the `grader` subagent (agent_type == "grader"), which needs the key to grade.
Blocked: any Read/Grep/Glob/Bash/PowerShell call from anyone else whose input mentions keys/,
and a Grep with no path (it would search keys/ contents).
Unreadable input is blocked (exit 2), since a guard that fails open looks the same as no guard.
Exit 2 blocks the call and shows stderr to the model; exit 0 lets it through.
"""
import json
import os
import re
import sys

ALLOWED_AGENTS = {"grader"}

# keys/ as a path segment: start, ./, /abs/, or keys\ on Windows; also a bare `keys` dir arg.
KEYS_RE = re.compile(r"(^|[\s\"'=/\\(*,;|&<>:])keys([/\\]|$|[\s\"';|&)*])")


def mentions_keys(value):
    if isinstance(value, str):
        return bool(KEYS_RE.search(value))
    if isinstance(value, dict):
        return any(mentions_keys(v) for v in value.values())
    if isinstance(value, list):
        return any(mentions_keys(v) for v in value)
    return False


def is_root(path, cwd):
    p = str(path or ".").strip().rstrip("/\\")
    if p in ("", "."):
        return True
    return bool(cwd) and os.path.normpath(p) == os.path.normpath(str(cwd))


def main():
    try:
        event = json.load(sys.stdin)
        tool_input = event.get("tool_input") or {}
        agent = event.get("agent_type")
    except Exception:
        print("keys guard: could not read the hook input, so the call is blocked.", file=sys.stderr)
        return 2
    if agent in ALLOWED_AGENTS:
        return 0
    # A Grep with no path, or on the workspace root, searches keys/ contents too.
    if event.get("tool_name") == "Grep" and is_root(tool_input.get("path"), event.get("cwd")):
        print("keys guard: search a folder such as quizzes/ or lessons/, not the whole workspace, "
              "because keys/ holds the answer keys and is closed to this conversation.", file=sys.stderr)
        return 2
    if mentions_keys(tool_input):
        print(
            "keys guard: keys/ holds the answer keys and is closed to this conversation. "
            "Do not read or search it. To grade a submission, start the grader subagent, which may read keys/.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
