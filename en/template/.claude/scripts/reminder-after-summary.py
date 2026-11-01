# -*- coding: utf-8 -*-
"""
SessionStart hook (matcher "compact"): right after the conversation is summarised,
remind the AI to check that the session's decisions are in the logbook.

Why: the automatic summary can erase a decision, a path or a clarification before
it has been logged. The stdout of a SessionStart hook is added to the model's context
(official hooks documentation); the stdout of a PreCompact hook is not.

Never blocks: on error, hands back control and says so.
"""
import sys

MESSAGE = (
    "The conversation has just been summarised. Before going on: reread the summary and check "
    "that every decision, clarification or correction from this session is in "
    "LOGBOOK.md (dated entry) and in the relevant note (AGENTS.md §4). "
    "Log whatever is missing now; ask about whatever the summary lost "
    "rather than guessing it."
)

try:
    sys.stdout.reconfigure(encoding="utf-8")
    print(MESSAGE)
except Exception as e:  # never block the session
    print(f"reminder-after-summary: error {e}", file=sys.stderr)
sys.exit(0)
