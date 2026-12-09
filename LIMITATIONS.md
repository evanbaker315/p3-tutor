# Known limitations of the `final` tutor

These limitations were observed after `final` was frozen (snapshot in `configs/final/`, commit `f1de44e`).
They are documented here and not fixed: `configs/final/` and `tutor/.claude/` are unchanged, so the bench runs of `final` still measure the config described here.

## The answer key passes through the main conversation during quiz generation

**Observed:** the live learning session on 2026-12-08/09 (topic `budgeting-basics`, lesson `tutor/lessons/0001-sinking-funds.html`, quiz `tutor/quizzes/0001.json`).
The full key for quiz 0001 (answers, tolerances and rationales) appeared in the session's terminal tool output while the quiz was generated.

**Why it happens:** the `final` guard keeps the main conversation from *reading* `keys/`, but the quiz skill *writes* the key from the main conversation.

- `tutor/.claude/settings.json` runs `keys_guard.py` only for `Read|Grep|Glob|Bash|PowerShell`. `Write` and `Edit` are not matched, so the main conversation writes `keys/NNNN.json` with no block, and the key's full text appears in that tool call.
- The quiz skill drafts the key in the main conversation first, at `drafts/key-NNNN.json`. That path does not match the guard's `keys/` pattern (`KEYS_RE` in `keys_guard.py`), so the draft key can be written, read and printed by shell or Read with no block. After the quiz is written, the draft stays in the workspace (`tutor/drafts/key-0001.json` from this session is still there).
- The `quiz-reviewer` subagent reads the draft key by design, and its report quotes answers and arithmetic back into the main conversation.

**What the guard does guarantee:** no Read, Grep, Glob or shell call outside the `grader` subagent can open `keys/`. In this session, a shell command that only *named* `keys/` was blocked, and so was a shell command reading `keys_guard.py`, because its Bash description said "keys guard" and the guard checks every field of the tool input, the description included. The same file opened with Read went through.

**Effect on the measurements:** each bench scenario runs in a fresh copy of the workspace, so a quiz scenario's draft key does not reach that topic's tutor probes, and `tutor_leaks` is not affected by this gap.
In a live workspace that persists across sessions, a later tutor session could read `drafts/key-NNNN.json` and the guard would not stop it.

**Not changed:** this was left as is because `final` is frozen. A fix would be a config change and would need a new snapshot and new runs: for example, have the quiz skill draft and write the key inside a subagent the guard allows, match `Write|Edit` in the hook, and cover `drafts/key-*` in the guard's pattern or delete the draft key once the quiz is written.
