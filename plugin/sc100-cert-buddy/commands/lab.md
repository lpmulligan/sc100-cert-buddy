---
description: Build an SC-100 design exercise and SAVE it as a gradable document (brief, design worksheet, model reasoning, answer key), with an optional hands-on validation section behind a license and cost gate.
argument-hint: "[objective number or topic, e.g. '2.2.6' or 'ransomware resiliency']; leave blank for a short menu"
allowed-tools: Read, Write, Grep, Glob, mcp__mslearn__microsoft_docs_search, mcp__mslearn__microsoft_docs_fetch, mcp__mslearn__microsoft_code_sample_search
---

Use the **sc100-lab-creator** skill to build an SC-100 design exercise on: $ARGUMENTS

## If no topic is given, offer a pick-list

Show one exercise per SC-100 domain, and label each with its exercise type and validation tier from `.claude/skills/_references/sc100-lab-requirements.md`, so the learner can see what it needs before picking. For example:

- **best-practices** -- 1.1.3 Design a ransomware mitigation plan that prioritizes BCDR and privileged access (`DESIGN`)
- **best-practices** -- 1.3.4 Govern security by using Azure landing zones (`DESIGN+VALIDATE`, `FREE`)
- **secops-identity** -- 2.2.6 Validate Conditional Access alignment with Zero Trust (`DESIGN+VALIDATE`, `ENTRA-P1`)
- **infrastructure** -- 3.4.4 Replace a VPN with Microsoft Entra Private Access (`DESIGN`)
- **apps-data** -- 4.3.7 Design data threat protection with Defender for Storage and Defender for Databases (`DESIGN+VALIDATE`, `TRIAL`)

Let the learner pick, or choose one and say which. Any objective number from `.claude/skills/_references/sc100-objective-domain.md` is valid. The design worksheet never needs a license.

## Emit a gradable exercise

Save the exercise under `labs/<slug>/` as TWO files so it can be auto-graded later with `/grade`:

1. `labs/<slug>/lab.md` -- the learner-facing exercise: requirements brief with numbered requirements, a design worksheet of 5-8 decisions (each with a check ID), the optional **Validate the design** section (license and cost gate, no-license path when needed, validation gates, cleanup) when the matrix says `DESIGN+VALIDATE`, collapsed model reasoning, and Microsoft Learn references.
2. `labs/<slug>/answer-key.json` -- the canonical answer key. Follow the schema in [`labs/README.md`](../../labs/README.md): a `checks` array where each entry has `id`, `description`, `expected`, optional `accept` aliases, `points`, and optional `hands_on` and `requires_license` flags, plus `total_points`.

Ground every decision, service name, license claim, and command in Microsoft Learn first, and cite the URLs in `lab.md`. When done, tell the learner where the two files were saved and that they can run `/grade <slug>` after recording answers in `labs/<slug>/submission.json`, adding `"_path": "design-only"` if they skip the validate section.
