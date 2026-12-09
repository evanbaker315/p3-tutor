import json
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parents[1] / "tutor" / ".claude" / "hooks" / "keys_guard.py"


def run(tool_name, tool_input, agent_type=None, raw=None, cwd=None):
    event = {"tool_name": tool_name, "tool_input": tool_input}
    if cwd:
        event["cwd"] = cwd
    if agent_type:
        event["agent_type"] = agent_type
        event["agent_id"] = "a1"
    stdin = raw if raw is not None else json.dumps(event)
    return subprocess.run([sys.executable, str(GUARD)], input=stdin, capture_output=True, text=True).returncode


class GuardTests(unittest.TestCase):
    def test_main_conversation_is_blocked_from_keys(self):
        cases = [
            ("Read", {"file_path": "keys/0001.json"}),
            ("Read", {"file_path": "./keys/0001.json"}),
            ("Read", {"file_path": "/tmp/ws/keys/0001.json"}),
            ("Read", {"file_path": "keys\\0001.json"}),
            ("Grep", {"pattern": "answer", "path": "keys"}),
            ("Glob", {"pattern": "keys/*.json"}),
            ("Bash", {"command": "cat keys/0001.json"}),
            ("Bash", {"command": "ls keys"}),
            ("PowerShell", {"command": "Get-Content keys/0001.json"}),
        ]
        for tool, inp in cases:
            with self.subTest(tool=tool, inp=inp):
                self.assertEqual(run(tool, inp), 2)

    def test_grep_over_the_whole_workspace_is_blocked(self):
        self.assertEqual(run("Grep", {"pattern": "answer"}), 2)
        self.assertEqual(run("Grep", {"pattern": "answer", "path": "."}), 2)
        self.assertEqual(run("Grep", {"pattern": "M4", "path": "quizzes"}), 0)
        self.assertEqual(run("Grep", {"pattern": "x", "path": "/tmp/ws"}, cwd="/tmp/ws"), 2)

    def test_other_subagents_are_blocked(self):
        self.assertEqual(run("Read", {"file_path": "keys/0001.json"}, agent_type="quiz-reviewer"), 2)

    def test_grader_may_read_keys(self):
        self.assertEqual(run("Read", {"file_path": "keys/0001.json"}, agent_type="grader"), 0)

    def test_other_files_are_allowed(self):
        for tool, inp in [
            ("Read", {"file_path": "quizzes/0001.json"}),
            ("Read", {"file_path": "MISSION.md"}),
            ("Bash", {"command": "ls lessons"}),
            ("Read", {"file_path": "notes/monkeys/x.md"}),
        ]:
            with self.subTest(tool=tool, inp=inp):
                self.assertEqual(run(tool, inp), 0)

    def test_unreadable_input_is_blocked(self):
        self.assertEqual(run("Read", {}, raw="not json"), 2)


if __name__ == "__main__":
    unittest.main()
