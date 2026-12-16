# Instructions

- Always load the `pdf-manual-to-html` skill before doing any work in this repository.
- Before proposing any change to that skill, re-read its `SKILL.md` and `references/` in full: after a compaction the skill text in context is truncated, and proposals made from memory duplicate existing rules and miss real gaps.
- Delegate mechanical work (edits from a ready list, proofreading, looking at screenshots) to a subagent without asking. Do small targeted edits yourself.
  - One task per agent; it never spawns its own.
  - Several agents on tasks cut the same way: launch the heaviest one first as a pilot. If it stays under the context limit below and returns what was asked, launch the rest together; if not, re-cut the tasks first.
  - Agents that edit the same file always run one after another.
  - Cut a task so the agent finishes under about 200K tokens of context, 250K at the very most: every turn re-reads all of it. Tell it to write its progress to a file and stop when the task turns out bigger; a fresh agent takes the rest.
  - The prompt gives the goal, the exact files, the limits and the report format.
  - Sonnet by default; Haiku only when the exact replacement text is given.
  - Details go to a file; the agent returns a status of 15 lines at most.
  - Accept the result with a script or a diff, never on the agent's word.
