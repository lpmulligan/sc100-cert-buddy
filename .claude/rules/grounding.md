# Grounding and style rules (imported into memory)

This file is imported into project memory from `CLAUDE.md`. It holds the rules
that must never drift, kept in one place so they are easy to audit and reuse.

## Ground at Microsoft Learn first

- Ground every SC-100 fact in **Microsoft Learn**, reached through the
  `mslearn` MCP server, before any other source.
- Use `microsoft_docs_search` for breadth, `microsoft_docs_fetch` for detail,
  and `microsoft_code_sample_search` for SDK, CLI, or Bicep accuracy.
- Cite a real Microsoft Learn URL for every question, case study, and design
  exercise. Never invent a URL. If a claim cannot be grounded, say so and stop.

## Microsoft Worldwide Learning (WWL) exam-writing rules

- Begin a question with **What** or **Which**, and use **should** as the
  auxiliary. Do not use can, must, may, would, or do in the question sentence.
- No contractions. Use current Microsoft product names only.
- Randomize the correct answer across A, B, C, and D, and randomize the
  fictional company across the approved list.
- Distractors must reference real Microsoft security services, features,
  roles, and plans, never invented ones.
- Keep items at expert architect level: recommend, evaluate, prioritize, and
  specify, tied to Zero Trust, MCRA, MCSB, CAF, or WAF. No click-path trivia.
- Align every item and design exercise to MCRA (December 2026 release) and
  MCSB v2 by using `.claude/skills/_references/sc100-framework-alignment.md`.
  Tag MCRA anchors and MCSB v2 control IDs, never v1 numbering, and reveal
  the tags in Phase 2 only.
- Deliver questions in two phases: stem and choices first, then the rationale
  and references after the learner answers.

## Keyless by default

- All commands and code use Microsoft Entra ID sign-in (`az login`,
  `Connect-AzAccount`, `Connect-MgGraph` with least-privileged scopes,
  `DefaultAzureCredential`, or managed identities). No account keys, SQL
  passwords, or client secrets unless an objective explicitly evaluates that
  mechanism.

## Licenses and lab safety

- Every optional **Validate the design** section opens with a license and cost
  gate from `.claude/skills/_references/sc100-lab-requirements.md`, re-grounded
  in Microsoft Learn, because licensing changes often.
- Validate sections run only against a dedicated lab tenant and subscription. Conditional
  Access policies exclude a break-glass account and start in Report-only mode.
