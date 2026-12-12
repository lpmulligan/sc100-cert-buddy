<!-- markdownlint-disable MD041 -->
<p align="center">
  <img src="images/sc100-cert-buddy.png" alt="SC-100 Cert Buddy, Claude Code Edition banner" width="640" />
</p>
<!-- markdownlint-enable MD041 -->

<p align="center">

[![SC-100 Exam](https://img.shields.io/badge/Exam-SC--100-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white)](https://learn.microsoft.com/credentials/certifications/exams/sc-100/)
[![Cybersecurity Architect Expert](https://img.shields.io/badge/Cert-Cybersecurity_Architect_Expert-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)](https://learn.microsoft.com/credentials/certifications/cybersecurity-architect-expert/)
[![Built with Claude Code](https://img.shields.io/badge/Built_with-Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://www.claude.com/product/claude-code)
[![Grounded in Microsoft Learn](https://img.shields.io/badge/Grounded_in-Microsoft_Learn-258fdb?style=for-the-badge&logo=microsoft&logoColor=white)](https://learn.microsoft.com/)

</p>

# SC-100 Cert Buddy (Claude Code Edition)

An AI-powered study companion for **Exam SC-100: Microsoft Cybersecurity Architect**, the exam for the **Microsoft Certified: Cybersecurity Architect Expert** certification, built natively for **Claude Code**. There is no application code here. The artifacts are a memory file, subagents, slash commands, Agent Skills, hooks, and an MCP server configuration that together turn Claude Code into an interactive exam coach.

The buddy generates **exam-realistic practice questions** with two-phase answer evaluation, **case studies** in the style of the expert exam, **auto-gradable design exercises** (with an optional hands-on validation section behind a license and cost gate), and **personalized study plans** based on your self-assessed confidence. Every piece is original and grounded in **Microsoft Learn** through the free **Microsoft Learn MCP server**.

## Credits

This repository is an SC-100 adaptation of SC-500 Cert Buddy, which was itself an adaptation of **[AI-901 Cert Buddy (Claude Code Edition)](https://github.com/timothywarner-org/ai901-cert-buddy-claude)** by **Tim Warner** ([TechTrainerTim.com](https://TechTrainerTim.com)), which ported his GitHub Copilot Cert Buddy to Claude Code one primitive at a time. The architecture, the primitive map, the hooks, the FastMCP server, and the WWL exam-writing discipline are Tim's work, used under the MIT License. The SC-100 objective domain, design exercise matrix, case-study mode, skills, glossary, and question content are new.

## Knowledge prerequisites

SC-100 is an **expert-level** design exam. It tests whether you can recommend, evaluate, and prioritize security solutions across Zero Trust, the Microsoft Cybersecurity Reference Architectures (MCRA), the Microsoft cloud security benchmark (MCSB), the Cloud Adoption Framework (CAF), and the Well-Architected Framework (WAF). To earn the Cybersecurity Architect Expert certification you also need one of the prerequisite certifications listed on the [certification page](https://learn.microsoft.com/credentials/certifications/cybersecurity-architect-expert/). If you have not passed an associate security, compliance, or identity exam, build depth there first.

## Prerequisites

| Requirement | Purpose |
| --- | --- |
| **Claude Code** | Runs the buddy: the subagents, slash commands, skills, and hooks |
| **Python 3** (`python3`) | Runs the hook scripts in `.claude/hooks/` and the local `cert-buddy` MCP server |
| **Lab Azure subscription and lab tenant** | Optional. Needed only for the **Validate the design** sections. Never run them against production. |
| **Premium licenses or trials** | Optional. Some validate sections need Microsoft Entra ID P1 or P2, a Defender for Cloud plan, or Microsoft 365 E5. Every validate section tells you up front and offers a no-license path. |

No API keys are required. The Microsoft Learn MCP server is a free hosted service with no sign-up.

## Quick start

1. Clone the repository:

   ```bash
   git clone https://github.com/lpmulligan/sc100-cert-buddy.git
   ```

2. Install the local server dependency once:

   ```bash
   cd sc100-cert-buddy
   python3 -m venv mcp-server/.venv
   mcp-server/.venv/bin/pip install -r mcp-server/requirements.txt
   ```

3. Open the folder in Claude Code:

   ```bash
   claude
   ```

4. Claude Code auto-loads `CLAUDE.md`, the subagents, the slash commands, the skills, the hooks, and the `.mcp.json` servers. Approve the project MCP servers `mslearn` and `cert-buddy` when prompted. Neither needs an API key.

5. Start studying:

   ```text
   /quiz domain=secops-identity difficulty=medium
   ```

### Verify setup

After opening the folder, confirm the MCP servers connected:

1. Run `/mcp` in Claude Code.
2. Confirm that `mslearn` and `cert-buddy` show as connected.

If either fails to connect, see [Troubleshooting](#troubleshooting).

## How to use it

You drive the buddy with six slash commands. Each one routes to the **sc100-cert-buddy** subagent and the right skill.

| Command | What it does |
| --- | --- |
| `/quiz [count=5] [domain=...] [bloom=...] [difficulty=...]` | A short quiz (default 5 questions), one at a time with progress and an end-of-quiz score. Use `count=1` for a single question |
| `/case-study [domain] [questions=5]` | An exam-style case study: a fictional company brief followed by 4-6 two-phase questions, with an end-of-case score |
| `/lab [objective or topic]` | A design exercise (requirements brief, design worksheet, model reasoning) saved as a gradable document, with an optional hands-on validation section behind a license and cost gate |
| `/grade [lab slug]` | Grades your design worksheet (and any validation results) against the answer key |
| `/plan [confidence per domain]` | A personalized study plan ordered weakest to strongest, with Microsoft Learn module links, case studies, and design exercises |
| `/explain [concept]` | A first-principles explanation grounded in Microsoft Learn |

Domain keys: `best-practices`, `secops-identity`, `infrastructure`, `apps-data`.

### Practice questions

The question flow has two phases:

1. **Phase 1, question.** The buddy presents metadata (domain, objective, Bloom level), a scenario stem, and four answer choices (A-D). It does **NOT** reveal the correct answer.
2. **You answer.** Type your choice (for example, "B").
3. **Phase 2, evaluation.** The buddy tells you whether you were correct, reveals the answer, gives a two-sentence rationale for every choice, and lists Microsoft Learn references.

```text
/quiz domain=infrastructure difficulty=hard
/quiz domain=best-practices bloom=Evaluate
```

### Case studies

The real exam includes case studies: a long company brief followed by several questions. `/case-study` reproduces that format. The buddy shows the brief once (overview, existing environment, planned changes, requirements, and constraints), then asks each question in two phases and scores the set at the end.

```text
/case-study
/case-study apps-data questions=4
```

### Design exercises

SC-100 is a design exam, so `/lab` builds **design exercises** instead of click-through labs. Each one has a requirements brief, a design worksheet of 5-8 graded decisions, and model reasoning grounded in Microsoft Learn. Objectives marked `DESIGN+VALIDATE` add an optional **Validate the design** section: a short hands-on proof that opens with a **license and cost gate**, offers a no-license path, and ends with cleanup. The full matrix is in [`.claude/skills/_references/sc100-lab-requirements.md`](.claude/skills/_references/sc100-lab-requirements.md).

```text
/lab 1.1.3
/lab Conditional Access alignment with Zero Trust
```

### Study plans

```text
/plan
/plan best-practices=strong secops-identity=weak infrastructure=moderate apps-data=unknown
```

The buddy presents the four SC-100 domains with exam weights, asks you to rate your confidence, then builds a prioritized plan with estimated hours, the official SC-100 learning path modules, case-study practice, and design exercises for each of the 14 sub-areas.

## The port, primitive by primitive

Every headline GitHub Copilot primitive has a one-to-one Claude Code counterpart. That mapping, from the upstream project, is the reference value of this repo's structure.

| GitHub Copilot primitive | Claude Code primitive | Where it lives here |
| --- | --- | --- |
| `.github/copilot-instructions.md` | **CLAUDE.md** (always-on memory) | `CLAUDE.md` |
| `.github/agents/*.agent.md` | **Subagent** | `.claude/agents/sc100-cert-buddy.md` |
| (none) | **Subagent** (verifier) | `.claude/agents/grounding-verifier.md` |
| `.github/prompts/*.prompt.md` | **Slash command** | `.claude/commands/{quiz,case-study,lab,grade,plan,explain}.md` |
| `.github/skills/*/SKILL.md` | **Agent Skill** | `.claude/skills/sc100-*/SKILL.md` |
| `.vscode/mcp.json` | **Project MCP** | `.mcp.json` |
| CI greps | **Hooks** | `.claude/settings.json` + `.claude/hooks/*.py` |
| (none) | **Plugin and marketplace** | `.claude-plugin/` |

## Subagents

The buddy uses three subagents in `.claude/agents/`:

- **sc100-cert-buddy** is the orchestrator. It grounds, reads, and delegates to the three skills. Its tool list is deliberately short (the three Microsoft Learn MCP tools plus Read, Grep, and Glob), because a study agent that cannot run shell commands or edit files cannot harm your machine or your tenant.
- **grounding-verifier** is an independent checker with exactly two tools, Read and `microsoft_docs_fetch`. It re-fetches every cited URL, checks license claims, and flags any retired product name. Run it after generating an item, case study, or design exercise for a second opinion.
- **azure-principal-architect** is the recommended pair architect for design exercises, grounded in the Azure Well-Architected Framework. CAF and WAF are SC-100 exam content.

## Skills

Three Agent Skills in `.claude/skills/`, auto-discovered by Claude Code from their `SKILL.md` frontmatter:

| Skill | Purpose |
| --- | --- |
| **sc100-item-creator** | Expert-level SC-100 practice questions and case studies following the Microsoft Worldwide Learning Exam Writing Style Guide, with randomized answer positions and fictional companies |
| **sc100-lab-creator** | Auto-gradable design exercises, with an optional validate section behind a license and cost gate, a no-license path, and cleanup |
| **sc100-study-planner** | Personalized study plans across the four SC-100 domains and 14 sub-areas |

Shared reference material the skills draw on lives in `.claude/skills/_references/`: the objective domain, the design exercise matrix, the MCRA and MCSB v2 framework alignment, the glossary, the exam-writing rules, and the approved fictional companies.

## Hooks

Four hooks in `.claude/hooks/`, registered in `.claude/settings.json`, turn the buddy's promises into guarantees:

| Hook | Event | What it does |
| --- | --- | --- |
| `session-start.py` | SessionStart | Primes every session with the grounding and WWL rules |
| `prompt-context.py` | UserPromptSubmit | Keeps the grounding and WWL reminder in front of the model on every prompt |
| `policy-gate.py` | PreToolUse (Bash) | Blocks destructive shell commands before they run by returning a deny decision |
| `citation-audit.py` | PostToolUse (Microsoft Learn MCP) | Appends every grounding call and its returned URLs to `.cert-buddy/audit.log` |

The discipline behind them: if a guarantee has to hold, you hook it. A hook runs as your code, not the model's.

## MCP servers

Two Model Context Protocol servers are configured in `.mcp.json` and start when Claude Code loads the project.

| Server ID | Transport | Purpose |
| --- | --- | --- |
| `mslearn` | `https://learn.microsoft.com/api/mcp` (HTTP) | Free Microsoft Learn MCP server, no API key and no sign-up. Provides `microsoft_docs_search`, `microsoft_docs_fetch`, and `microsoft_code_sample_search`, which ground all content in official Microsoft documentation. |
| `cert-buddy` | `mcp-server/.venv/bin/python3 mcp-server/cert_buddy_mcp.py` (stdio) | Local FastMCP server for scoring, item validation, lab grading, progress, and quiz prompts. See [`mcp-server/README.md`](mcp-server/README.md). |

## Exam resources

| Resource | Link |
| --- | --- |
| SC-100 exam page | [Exam page](https://learn.microsoft.com/credentials/certifications/exams/sc-100/) |
| Cybersecurity Architect Expert certification | [Certification page](https://learn.microsoft.com/credentials/certifications/cybersecurity-architect-expert/) |
| SC-100 study guide | [Study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/sc-100) |
| Practice assessment | [Free practice assessment](https://aka.ms/SC100-LearnPA) |
| Learning paths | [Best practices and priorities](https://learn.microsoft.com/training/paths/sc-100-design-solutions-best-practices-priorities/), [SecOps, identity, and compliance](https://learn.microsoft.com/training/paths/sc-100-design-operations-identity-compliance-capabilities/), [Infrastructure](https://learn.microsoft.com/training/paths/sc-100-design-security-solutions-infrastructure/), [Applications and data](https://learn.microsoft.com/training/paths/sc-100-design-security-solutions-applications-data/) |
| Instructor-led course | [SC-100T00](https://learn.microsoft.com/training/courses/sc-100t00) |
| Schedule your exam | [Register and schedule](https://learn.microsoft.com/credentials/certifications/register-schedule-exam) |
| Exam policies and FAQs | [Exam policies](https://learn.microsoft.com/credentials/certifications/certification-exam-policies) |
| Microsoft Learn MCP server | [Documentation](https://learn.microsoft.com/training/support/mcp) |

## Key rules

The buddy enforces several non-negotiable rules across all generated content:

- **Current terminology only.** Retired product names are never used. Microsoft Entra ID replaces Azure AD, Microsoft Defender for Cloud replaces Azure Security Center, Microsoft Sentinel replaces Azure Sentinel, and so on. The rename table lives in `CLAUDE.md`.
- **Grounded in Microsoft Learn.** Every question, case study, and design exercise is grounded in official Microsoft Learn documentation through the MCP server before any other source. Microsoft Learn URLs are included as references.
- **Licenses stated up front.** Every validate section opens with a license and cost gate, re-grounded in Learn because licensing changes often.
- **Lab safety.** Validate sections run only against a dedicated lab tenant and subscription. Conditional Access policies exclude a break-glass account and start in Report-only mode.
- **Original content only.** The buddy never recreates, paraphrases, or references real exam questions or leaked content. Every scenario is written from scratch.
- **No contractions.** Generated exam content avoids contractions, per the exam-writing style guide.
- **No trick wording.** Negative words are avoided; when necessary, they are capitalized and bolded.
- **Distractors must be real.** Wrong answer choices reference actual Microsoft security services, roles, and plans, never invented ones.
- **Validate sections include cleanup.** Every validate section ends with steps that remove the resources it created and turn off the plans it enabled.
- **Answer randomization.** The correct answer position is randomized across A, B, C, and D.
- **Company randomization.** Fictional company names are drawn from the approved Microsoft list, not always Contoso, Ltd.

## Troubleshooting

| Problem | Cause | Fix |
| --- | --- | --- |
| `mslearn` fails to connect | Network connectivity | The server is hosted at `learn.microsoft.com/api/mcp`. Confirm you have internet access, then run `/mcp` to reconnect |
| `cert-buddy` fails to connect | Missing dependency | Create the repo venv (`python3 -m venv mcp-server/.venv`, then `mcp-server/.venv/bin/pip install -r mcp-server/requirements.txt`), then restart Claude Code |
| `cert-buddy` fails with `No module named 'mcp.server.fastmcp'` | MCP SDK 2.x installed | The server uses the 1.x API. Reinstall from `mcp-server/requirements.txt`, which caps `mcp` below 2.0 |
| Hooks do not fire | `python3` not on PATH | Confirm `python3` runs in your shell. On Windows, change `python3` to `python` or `py` in `.claude/settings.json` and `.mcp.json` |
| Slash commands do not appear | Project not loaded | Launch `claude` from inside the repository folder so `.claude/` is discovered |
| A skill is not used | Description mismatch | Skills are auto-selected from their `SKILL.md` description. Ask for the task directly, for example "quiz me on the enterprise access model" |

## Repository structure

```text
sc100-cert-buddy/
  CLAUDE.md                          Memory: SC-100 facts, grounding rules, rename table
  .mcp.json                          Microsoft Learn MCP (HTTP, no key) and the local cert-buddy server
  .claude/
    settings.json                    Hook registration and permissions
    agents/
      sc100-cert-buddy.md            Orchestrator subagent
      grounding-verifier.md          Independent citation, license, and terminology checker
      azure-principal-architect.md   Pair architect for design exercises
    commands/
      quiz.md  case-study.md  lab.md  grade.md  plan.md  explain.md
    skills/
      sc100-item-creator/SKILL.md    Exam question and case-study generation
      sc100-lab-creator/SKILL.md     Design exercise generation
      sc100-study-planner/SKILL.md   Personalized study plan generation
      _references/                   Objective domain, exercise matrix, MCRA and MCSB alignment, glossary, exam-writing rules, companies
    hooks/
      session-start.py               SessionStart: prime the rules
      prompt-context.py              UserPromptSubmit: keep the rules in front of the model
      policy-gate.py                 PreToolUse: deny destructive Bash
      citation-audit.py              PostToolUse: log Microsoft Learn grounding
    output-styles/cert-coach.md      Study-coach voice
  mcp-server/                        Local FastMCP server (tools, resources, prompts)
  labs/                              Saved design exercises and the answer key schema
  docs/sc100-glossary.md             Study glossary (mirrored into _references/)
  plugin/sc100-cert-buddy/           Generated plugin package (do not edit by hand)
  .claude-plugin/marketplace.json    One-line install for learners
  scripts/                           Plugin build scripts
  images/                            Banner
  .editorconfig  .markdownlint.json  .gitignore
  CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md  LICENSE
```

## Install as a plugin

The whole buddy is packaged as an installable Claude Code plugin under `plugin/sc100-cert-buddy/`, generated from the project primitives by `scripts/build-plugin.sh` (or `scripts/build-plugin.ps1`). The marketplace manifest is `.claude-plugin/marketplace.json`.

```text
/plugin marketplace add lpmulligan/sc100-cert-buddy
/plugin install sc100-cert-buddy
```

Re-run the build script after editing any agent, command, skill, hook, or the MCP server, then commit.

## Gradable design exercises

`/lab` saves each exercise as a gradable document under `labs/<slug>/`: a learner-facing `lab.md` plus a canonical `answer-key.json`. Record your decisions in `labs/<slug>/submission.json` and run `/grade <slug>`. The cert-buddy MCP tool `grade_lab` compares your submission against the key, accepts listed aliases (for example, "MUA" for multiuser authorization), and returns a score with a per-check breakdown. If you skipped the validate section, add `"_path": "design-only"`. If you followed its no-license path, add `"_path": "no-license"`. Either way the skipped checks leave the score. Two seed exercises ship in `labs/`, and the ransomware one includes a sample submission, so `/grade 1-1-3-ransomware-resiliency-design` works right away. The schema is in [`labs/README.md`](labs/README.md).

New to the repo? Start with the [**TUTORIAL**](TUTORIAL.md) for a hands-on first fifteen minutes.

## Social preview

The banner at `images/sc100-cert-buddy.png` is sized 1280x640 to double as the GitHub social-preview card. To enable it, upload that file once under **Settings > General > Social preview** (GitHub does not expose this as a file in the repo).

## Help and support

- **Issues:** [Report a bug or request a feature](https://github.com/lpmulligan/sc100-cert-buddy/issues)
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md)
- **Security:** See [SECURITY.md](SECURITY.md)
- **Maintainer:** Lawrence Mulligan ([@lpmulligan](https://github.com/lpmulligan))
