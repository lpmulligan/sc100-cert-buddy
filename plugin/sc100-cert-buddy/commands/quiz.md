---
description: Run a short SC-100 practice quiz (default 5 questions), one at a time, with progress and an end-of-quiz score. Use count=1 for a single question.
argument-hint: "[count=5] [domain: best-practices|secops-identity|infrastructure|apps-data] [bloom: Apply|Analyze|Evaluate] [difficulty: easy|medium|hard]"
allowed-tools: Read, Grep, Glob, mcp__mslearn__microsoft_docs_search, mcp__mslearn__microsoft_docs_fetch, mcp__mslearn__microsoft_code_sample_search
---

Use the **sc100-cert-buddy** subagent and the **sc100-item-creator** skill to run a short, exam-realistic SC-100 **quiz**.

Requested options (any may be blank): $ARGUMENTS

## How many questions

`count` sets the number of questions. **The default is 5.** Use `count=1` for a single question, up to `count=10`. This is a quiz, so deliver multiple questions by default and do not stop after the first one unless `count=1`. For a case study, use `/case-study` instead.

## If domain, bloom, or difficulty is missing, show the pick-list

When an option is not supplied, show this short menu in plain language, apply sensible defaults to the whole quiz, and say in one line which defaults you used.

**Domain** (which part of the exam):

- `best-practices` -- Design solutions that align with security best practices and priorities: ransomware resiliency, MCRA, MCSB, Zero Trust, CAF, WAF, landing zones (20-25%)
- `secops-identity` -- Design security operations, identity, and compliance capabilities (25-30%)
- `infrastructure` -- Design security solutions for infrastructure: posture, endpoints, SaaS, PaaS, and IaaS, network and SSE (25-30%)
- `apps-data` -- Design security solutions for applications and data, including Microsoft 365 (20-25%)
- *default:* a mix weighted by exam percentage across the quiz

**Bloom level** (how hard you have to think): `Apply`, `Analyze` *(default)*, `Evaluate`.

**Difficulty:** `easy` | `medium` *(default)* | `hard`.

## Run the quiz, one question at a time

For each question from 1 to `count`:

1. Show progress as a header: **"Question N of {count}"**.
2. Ground the correct design in Microsoft Learn through the `mslearn` MCP server.
3. **Phase 1:** present the metadata, the scenario stem, and the four answer choices ONLY. Then stop and wait for my answer (a letter, or `hint`, or `skip`).
4. **Phase 2:** after I answer, reveal the correct letter, a two-sentence rationale per choice, and the Microsoft Learn URLs. Keep a running tally, then continue to the next question.

Randomize the correct letter across A, B, C, and D, and the fictional company across the approved list, on every question. Do not repeat an objective within the same quiz.

## End-of-quiz summary

After the final question, show a summary:

- **Score: X of {count} correct**, plus the percentage.
- A per-domain breakdown (best-practices, secops-identity, infrastructure, apps-data).
- The two or three objectives to review next, each with a Microsoft Learn link, based on what I missed.
- One short, encouraging line on where to focus.
