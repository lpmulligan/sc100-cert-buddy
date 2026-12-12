# CLAUDE.md

Guidance for **Claude Code** when working in this repository.

## What this is

**SC-100 Cert Buddy (Claude Code edition).** An agentic study companion for **Exam SC-100: Microsoft Cybersecurity Architect**, the exam for **Microsoft Certified: Cybersecurity Architect Expert**. It generates exam-realistic practice questions and case studies, auto-gradable design exercises (with an optional hands-on validation section behind a license and cost gate), and personalized study plans, all grounded in **Microsoft Learn** through the **Microsoft Learn MCP server**.

This project is an SC-100 adaptation of SC-500 Cert Buddy, which was itself based on Tim Warner's AI-901 Cert Buddy for Claude Code (`timothywarner-org/ai901-cert-buddy-claude`), a Claude Code port of his GitHub Copilot "Cert Buddy". The structure and primitives are Tim's; the SC-100 content is new. See `README.md` for the full primitive map and credits.

There is no application to build. The artifacts are agent definitions, skills, slash commands, hooks, and MCP configuration.

## Where things live (Claude Code primitives)

| Primitive | Location |
| --- | --- |
| Memory (this file) | `CLAUDE.md` |
| Subagents | `.claude/agents/` |
| Slash commands | `.claude/commands/` |
| Agent Skills | `.claude/skills/` |
| Hooks | `.claude/settings.json` + `.claude/hooks/` |
| MCP servers | `.mcp.json` |
| Plugin packaging | `.claude-plugin/` |

## The grounding contract (non-negotiable)

1. **Microsoft Learn first.** Ground every fact about Zero Trust, the Microsoft Cybersecurity Reference Architectures (MCRA), the Microsoft cloud security benchmark (MCSB), the Cloud Adoption Framework (CAF), the Well-Architected Framework (WAF), Azure landing zones, Microsoft Entra, Microsoft Defender XDR, Microsoft Sentinel, Microsoft Defender for Cloud, Microsoft Security Exposure Management, Microsoft Purview, Microsoft Intune, and Azure security services in **Microsoft Learn**, accessed through the MCP server `mslearn`.
2. Use `microsoft_docs_search` for breadth, then `microsoft_docs_fetch` for full-page detail, and `microsoft_code_sample_search` when Azure CLI, Azure PowerShell, Microsoft Graph PowerShell, Bicep, or KQL syntax accuracy matters.
3. **Cite a real Microsoft Learn URL** for every question, case study, and design exercise. Never invent a URL. If you cannot ground a claim, say so and stop.
4. Pick objectives from `.claude/skills/_references/sc100-objective-domain.md` (a verbatim Microsoft Learn sync). The exercise type and validation tier for every objective live in `.claude/skills/_references/sc100-lab-requirements.md`.
5. **Align to MCRA and MCSB.** Every item, case study question, and design exercise aligns to the Microsoft Cybersecurity Reference Architectures (MCRA, December 2026 release) and the Microsoft cloud security benchmark (MCSB) v2, the 12-domain version that supersedes v1. The MCRA anchor vocabulary, the MCSB v2 control catalog, and the objective-to-framework map live in `.claude/skills/_references/sc100-framework-alignment.md`. Items reveal their tags in Phase 2 only; the `cert-buddy` MCP tool `validate_item` rejects an item without valid tags.

## SC-100 canonical facts

- **Exam:** SC-100, Microsoft Cybersecurity Architect.
- **Certification:** Microsoft Certified: Cybersecurity Architect Expert.
- **Skills measured as of:** October 21, 2026 (mirror synced 2026-12-12). **Pass score:** 700.
- **Domains:**
  - Design solutions that align with security best practices and priorities (**20-25%**)
  - Design security operations, identity, and compliance capabilities (**25-30%**)
  - Design security solutions for infrastructure (**25-30%**)
  - Design security solutions for applications and data (**20-25%**)
- **Domain keys** (used by `/quiz`, `/case-study`, `/plan`, and the cert-buddy MCP server): `best-practices`, `secops-identity`, `infrastructure`, `apps-data`.
- **Level:** Expert. Items test design judgment (recommend, evaluate, prioritize, specify), not click paths.

## Hard rules the skills depend on

- **Two-phase question delivery.** Present the scenario, stem, and choices ONLY. Stop. Wait for the learner's answer. THEN reveal the correct letter, a two-sentence rationale per choice, and the Microsoft Learn URLs. Never reveal the answer in the same message as the question. This also applies to every question in a case study.
- **Answer-letter randomization.** The correct answer must be randomized across A, B, C, and D. Never default to one position.
- **Fictional-company randomization.** Use only the WWL-approved company list in `.claude/skills/_references/fictional-companies.md`. Use the entire company name on every mention. Do not default to Contoso, Ltd.
- **Keyless auth default.** All commands and code use Microsoft Entra ID sign-in (`az login`, `Connect-AzAccount`, `Connect-MgGraph` with least-privileged scopes, `DefaultAzureCredential`, or managed identities). No account keys, SQL passwords, or client secrets unless an objective explicitly evaluates that mechanism.
- **Design exercises first.** `/lab` produces a design exercise (requirements brief, design worksheet, model reasoning, answer key). A hands-on **Validate the design** section is optional and appears only for objectives marked `DESIGN+VALIDATE`.
- **License and cost gate.** Every validate section opens with its requirement tier, the trial option, and the cleanup step that stops the cost, and offers a no-license path.
- **Lab safety.** Validate sections run only against a dedicated lab tenant and subscription. Conditional Access policies exclude a break-glass account and start in Report-only mode.
- **Style precedence.** Exam items follow the **Microsoft Worldwide Learning Exam Writing Style Guide (WWL)**; prose follows the **Microsoft Writing Style Guide (MWSG)**. When they conflict in an item, WWL wins (no contractions; key names in ALL CAPS). Full rules in `.claude/skills/_references/wwl-style-guide.md`.

## Current Microsoft product names (silently map retired names)

Always use current names, even if the user types a retired one.

| Retired / legacy name | Current name |
| --- | --- |
| Azure Active Directory (Azure AD) | Microsoft Entra ID |
| Azure AD Identity Protection | Microsoft Entra ID Protection |
| Azure AD Verifiable Credentials | Microsoft Entra Verified ID |
| Azure AD Connect | Microsoft Entra Connect |
| Azure Security Center / Azure Defender | Microsoft Defender for Cloud |
| Azure Security Benchmark | Microsoft cloud security benchmark |
| Azure Sentinel | Microsoft Sentinel |
| Microsoft 365 Defender | Microsoft Defender XDR |
| Microsoft Cloud App Security (MCAS) | Microsoft Defender for Cloud Apps |
| Microsoft Copilot for Security | Microsoft Security Copilot |
| Azure Purview | Microsoft Purview |
| Microsoft Endpoint Manager | Microsoft Intune |
| Legacy Microsoft LAPS | Windows LAPS |
| Active Directory tier model | Enterprise access model |
| Azure AI Studio / Azure AI Foundry | Microsoft Foundry |

Microsoft Entra Permissions Management retired on October 1, 2025. CIEM is now part of Defender CSPM. The full table lives in the **sc100-item-creator** skill. If Microsoft Learn shows a different current name, prefer the Learn name.

## How the agent and skills fit together

The **sc100-cert-buddy** subagent (`.claude/agents/sc100-cert-buddy.md`) is the orchestrator. It delegates to three skills based on the request:

- **sc100-item-creator** for practice questions and case studies.
- **sc100-lab-creator** for design exercises.
- **sc100-study-planner** for personalized study plans.

The **grounding-verifier** subagent independently checks that generated content cites live Microsoft Learn URLs, grounds its license claims, and uses no retired product names. The **azure-principal-architect** subagent is the recommended pair architect for design exercises, because CAF and WAF are exam content.

## Maintainer and credits

Maintained by Lawrence Mulligan (GitHub: `lpmulligan`). SC-100 adaptation of SC-500 Cert Buddy, itself based on AI-901 Cert Buddy by Tim Warner, TechTrainerTim.com. MIT licensed.

## Imported rules

@.claude/rules/grounding.md

## Project layout

Beyond the core `.claude/` primitives, this repository includes:

- A custom MCP server in `mcp-server/` (server id `cert-buddy`), built on the MCP Python SDK (FastMCP, 1.x). It exposes tools (`score_answer`, `validate_item`, `next_question`, `grade_lab`, and the optional `generate_item`), resources (`certbuddy://domains`, `certbuddy://progress`, `certbuddy://bank/{domain}`), and prompts (`quiz`, `exam`, `case_study`). It is the scoring and interaction layer; **Microsoft Learn remains the source of truth.**
- Seed design exercises in `labs/`. See `labs/README.md` for the answer-key schema (`accept`, `hands_on`, `requires_license`) and the `_path` partial-grading options.
- A study glossary at `docs/sc100-glossary.md`, mirrored to `.claude/skills/_references/sc100-glossary.md`.
- Two context hooks: `session-start.py` (**SessionStart**) and `prompt-context.py` (**UserPromptSubmit**), which keep the grounding and WWL rules in front of the model on every session and every prompt.
- A **Cert Coach** output style in `.claude/output-styles/`.
- A workspace MCP config at `.vscode/mcp.json` so the Microsoft Learn MCP is turnkey in VS Code as well as Claude Code.
- Hook commands use `python3` (macOS and Linux first). The `cert-buddy` MCP server runs from a repo venv at `mcp-server/.venv/bin/python3` (git-ignored; create it with `python3 -m venv mcp-server/.venv` and install `mcp-server/requirements.txt`). On Windows, change hooks to `python` or `py` and the MCP command to `mcp-server\.venv\Scripts\python.exe`.

## Turnkey grounding (non-negotiable)

The Microsoft Learn MCP connection **travels with this repository** in `.mcp.json` (Claude Code) and `.vscode/mcp.json` (VS Code). A clone is grounded out of the box with no API key. All SC-100 content is grounded **100 percent at Microsoft Learn first**, and every practice item follows the **Microsoft Worldwide Learning (WWL)** exam-writing rules. The agent and skills never substitute generic web search for Microsoft Learn.
