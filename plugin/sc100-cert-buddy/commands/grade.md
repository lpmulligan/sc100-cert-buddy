---
description: Grade a design exercise submission against its canonical answer key using the cert-buddy MCP server.
argument-hint: "[lab slug] (the folder name under labs/)"
allowed-tools: Read, mcp__cert-buddy__grade_lab
---

Grade the exercise named: $ARGUMENTS

1. Read `labs/<slug>/answer-key.json` (the canonical key) and `labs/<slug>/submission.json` (the learner's recorded answers). If the submission file is missing, explain its shape: a JSON object that maps each check `id` from the answer key to the learner's answer, for example `{ "first_priority": "C", "backup_protection": "immutable vault" }`. Explain the optional `_path` key:
   - `"_path": "design-only"` -- the learner skipped the **Validate the design** section; checks marked `hands_on` are left out of the score.
   - `"_path": "no-license"` -- the learner followed the no-license path; checks marked `requires_license` are left out of the score.
2. Call the **cert-buddy** MCP tool `grade_lab` with the answer key and the submission.
3. Report the earned points, the percentage, and a per-check pass or fail list. Say which checks were skipped and why. For any miss, show the expected value next to the submitted value, then point to the matching item in the exercise's **Model reasoning** section and its Microsoft Learn reference so the learner can close the gap. Keep the tone encouraging.
