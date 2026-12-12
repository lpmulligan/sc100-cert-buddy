---
description: Run an SC-100 exam-style case study -- a fictional company brief followed by 4-6 two-phase questions -- with an end-of-case score.
argument-hint: "[domain: best-practices|secops-identity|infrastructure|apps-data|mixed] [questions=5] [difficulty: medium|hard]"
allowed-tools: Read, Grep, Glob, mcp__mslearn__microsoft_docs_search, mcp__mslearn__microsoft_docs_fetch, mcp__mslearn__microsoft_code_sample_search
---

Use the **sc100-cert-buddy** subagent and the **Case study format** section of the **sc100-item-creator** skill to run an SC-100 **case study**.

Requested options (any may be blank): $ARGUMENTS

## Defaults

- `domain`: `mixed` (questions drawn from at least three domains, weighted by exam percentage). A single domain key focuses the brief and questions on that domain.
- `questions`: 5 (allowed 4-6).
- `difficulty`: `hard` (case studies are the hardest part of the exam).

Say in one line which defaults you used.

## Step 1: Present the brief

Ground the scenario's technical facts in Microsoft Learn through the `mslearn` MCP server first. Then present the brief once, under these headings: **Overview**, **Existing environment**, **Problem statements**, **Planned changes**, **Business requirements**, and **Technical and security requirements** (numbered). Use one WWL-approved fictional company, by its full name, throughout. Do not reveal which requirements the questions will target.

## Step 2: Run the questions, one at a time

For each question from 1 to `questions`:

1. Header: **"Case study question N of {questions}"**, then the line *Refer to the <company> case study.*
2. **Phase 1:** metadata, the stem, and four answer choices ONLY. Stop and wait for my answer (a letter, `hint`, `skip`, or `brief` to see the brief again).
3. **Phase 2:** reveal the correct letter, a two-sentence rationale per choice that cites the requirement numbers from the brief, and Microsoft Learn URLs. Keep a running tally.

Every fact a question depends on must already be in the brief. Spread the questions across different objectives. Apply the batch balance rule so the correct letters cover A, B, C, and D.

## End-of-case summary

- **Score: X of {questions} correct**, plus the percentage.
- Answer position distribution (for example, A=1, B=2, C=1, D=1).
- A per-domain breakdown.
- The requirements I misread, if any, and the two or three objectives to review next, each with a Microsoft Learn link.
- One recommendation: the matching interactive case-study module on Microsoft Learn, or a `/lab` design exercise for the weakest objective.
