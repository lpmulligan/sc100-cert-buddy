# Design exercises and grading

SC-100 is a design-level exam, so `/lab` produces **design exercises** instead of click-through labs. Each exercise is saved here as its own folder, `labs/<slug>/`, so it can be auto-graded against a canonical answer key. Selected objectives add an optional **Validate the design** section, a short hands-on proof behind a license and cost gate.

## Files in an exercise folder

| File | Who writes it | Purpose |
| --- | --- | --- |
| `lab.md` | the buddy (`/lab`) | The learner-facing exercise: requirements brief, design worksheet, optional validate section, model reasoning, references |
| `answer-key.json` | the buddy (`/lab`) | The canonical key that the grader compares against |
| `submission.json` | the learner | The learner's answers, keyed by check `id` |

## Seed exercises

| Folder | Objective | Type | Validation tier |
| --- | --- | --- | --- |
| [`1-1-3-ransomware-resiliency-design`](1-1-3-ransomware-resiliency-design/lab.md) | 1.1.3 Ransomware mitigation, BCDR, and privileged access | `DESIGN` | -- |
| [`2-2-6-conditional-access-zero-trust-design`](2-2-6-conditional-access-zero-trust-design/lab.md) | 2.2.6 Validate Conditional Access alignment with Zero Trust | `DESIGN+VALIDATE` | `ENTRA-P1` |

The ransomware exercise includes a sample `submission.json`, so you can try `/grade 1-1-3-ransomware-resiliency-design` right away. It scores 70 of 100.

## answer-key.json schema

```json
{
  "lab_id": "2-2-6-conditional-access-zero-trust-design",
  "objective": "2.2.6 Validate the alignment of Conditional Access policies with a Zero Trust strategy",
  "domain": "secops-identity",
  "exercise_type": "DESIGN+VALIDATE",
  "framework": { "mcra": ["MCRA-ZEROTRUST", "MCRA-ACCESS"], "mcsb": ["IM-7", "IM-6", "PA-5"] },
  "total_points": 100,
  "checks": [
    { "id": "policy_exclusion", "description": "Accounts every policy excludes (Requirement 3)", "expected": "emergency access accounts", "accept": ["break-glass accounts", "break-glass"], "mcsb": "PA-5", "points": 14 },
    { "id": "rollout_state",    "description": "Initial state of every new policy (Requirement 4)", "expected": "report-only", "accept": ["report only"], "points": 14 },
    { "id": "policy1_state",    "description": "State shown for Policy1 in the policy list", "expected": "report-only", "points": 7, "hands_on": true, "requires_license": true },
    { "id": "cleanup_done",     "description": "Policy1 deleted from the lab tenant", "expected": "yes", "points": 3, "hands_on": true, "requires_license": true }
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | Stable key that the submission uses |
| `description` | yes | What the check measures, tied to a requirement number |
| `expected` | yes | The canonical short answer |
| `accept` | no | Extra values that also pass, such as abbreviations and alternative spellings |
| `points` | yes | Points for the check. The sum should equal `total_points` |
| `mcsb` | yes | The check's primary Microsoft cloud security benchmark (MCSB) v2 control ID, from `.claude/skills/_references/sc100-framework-alignment.md` |
| `hands_on` | no | `true` for checks in the **Validate the design** section |
| `requires_license` | no | `true` for checks that the no-license path cannot complete |

Design checks usually carry 70 to 100 percent of the points.

The top-level `framework` object lists the exercise's MCRA anchors and MCSB v2 controls (primary first). The grader echoes `framework` and each check's `mcsb`, so you can see which benchmark controls you missed.

## submission.json shape

A flat object that maps each check `id` to the learner's answer:

```json
{
  "policy_exclusion": "break-glass accounts",
  "rollout_state": "report-only",
  "policy1_state": "Report-only",
  "cleanup_done": "yes"
}
```

## Partial paths

Add one `_path` key to the submission when you skip part of the exercise:

| `_path` | Use it when | Checks left out of the score |
| --- | --- | --- |
| `"design-only"` | You completed the design worksheet but skipped **Validate the design** | Every check marked `hands_on` |
| `"no-license"` | You followed the no-license path of the validate section | Every check marked `requires_license` |

Skipped checks are removed from `total_points` too, so a perfect design-only submission scores 100 percent. The grader lists them in `skipped_hands_on` or `skipped_requires_license`.

## Grading

Run `/grade <slug>`. The command reads `answer-key.json` and `submission.json` and calls the **cert-buddy** MCP tool `grade_lab`. A submitted value passes when it matches `expected` or any value in `accept`, compared case-insensitively and trimmed. The tool returns the earned points, the percentage, and a per-check pass or fail list. Comparison is intentionally simple and transparent, so the grading is easy to audit and extend.
