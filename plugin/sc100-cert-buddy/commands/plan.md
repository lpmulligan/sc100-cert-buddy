---
description: Build a personalized SC-100 study plan from your confidence ratings across the four exam domains, with the official Microsoft Learn modules, case studies, and design exercises.
argument-hint: "(optional) e.g. 'best-practices=moderate secops-identity=strong infrastructure=weak apps-data=unknown' (levels: strong|moderate|weak|unknown)"
allowed-tools: Read, Grep, Glob, mcp__mslearn__microsoft_docs_search, mcp__mslearn__microsoft_docs_fetch
---

Use the **sc100-cert-buddy** subagent and the **sc100-study-planner** skill to build a personalized SC-100 study plan.

Starting input (optional): $ARGUMENTS

## If no ratings are given, show the pick-list

Present the four SC-100 domains with their exam weights, and ask the learner to rate each on a simple scale, explained in plain language:

- **Domain 1** (`best-practices`) -- Design solutions that align with security best practices and priorities (20-25%)
- **Domain 2** (`secops-identity`) -- Design security operations, identity, and compliance capabilities (25-30%)
- **Domain 3** (`infrastructure`) -- Design security solutions for infrastructure (25-30%)
- **Domain 4** (`apps-data`) -- Design security solutions for applications and data (20-25%)

Confidence levels:

- `strong` -- designs this for real, needs light review only
- `moderate` -- understands it, needs targeted scenario practice
- `weak` -- limited experience, needs focused study
- `unknown` -- not sure, treat as weak

Optionally ask whether the learner has a lab Azure subscription, Microsoft Entra ID P1 or P2, or a Microsoft 365 E5 tenant, so the plan can mark which design exercises can include a hands-on validation section. Design exercises themselves need no license.

## Then plan

1. Order study from weakest to strongest; within equal confidence, prioritize the 25-30% domains.
2. For each area give estimated hours, the official SC-100 Microsoft Learn modules (grounded through the MCP server, never invented), and practice pointers (`/quiz`, `/case-study`, `/lab`).
3. Schedule the interactive case-study modules and the official Practice Assessment.
