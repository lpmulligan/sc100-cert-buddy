---
name: sc100-lab-creator
description: Create SC-100 design exercises (20-40 minutes) that build cybersecurity architect judgment and are auto-gradable. Each exercise has a requirements brief, a design worksheet of graded decision points, model reasoning grounded in Microsoft Learn, and, for selected objectives, an optional hands-on "Validate the design" section with a license and cost gate and cleanup. Scope covers Zero Trust, MCRA, MCSB, CAF, WAF, Azure landing zones, ransomware resiliency, SecOps (Microsoft Sentinel, Microsoft Defender XDR), Microsoft Entra, privileged access, compliance (Microsoft Purview, Azure Policy), posture management (Microsoft Defender for Cloud, Exposure Management), endpoints, network and SSE, Microsoft 365, applications, and data. Use when the user asks for a lab, design exercise, architecture exercise, or hands-on practice.
---

# Skill: sc100.design_exercises.gradable

**Description:** Create SC-100 design exercises that are short, realistic, and auto-gradable. Every exercise includes a requirements brief, a design worksheet, model reasoning with Microsoft Learn citations, and an answer key. Selected objectives add a short hands-on **Validate the design** section that keeps the full license and cost gate, safety rules, and cleanup.

## Why design exercises

SC-100 is an expert, design-level exam. Its objectives say *design*, *evaluate*, *specify*, and *recommend*. A 30-minute portal walkthrough rarely builds that skill. A design exercise does: the learner reads requirements, makes architecture decisions, records them, and is graded against a key with reasoning tied to Microsoft frameworks and documentation.

Some decisions are worth proving in a real tenant (for example, a Conditional Access policy in Report-only mode, or an Azure Policy assignment at management group scope). Those exercises add a validate section. The matrix in `.claude/skills/_references/sc100-lab-requirements.md` says which objectives get one.

## Audience profile

The SC-100 audience is an expert cybersecurity architect with hands-on depth in at least one area (identity and access, platform protection, security operations, data and AI security, application security, or hybrid and multicloud infrastructure). Exercise prose stays direct. Explain *why* a design choice wins against the requirements and frameworks, not *where* a button is.

## Style precedence

Follow the **Microsoft Worldwide Learning Exam Writing Style Guide** (WWL) for any text that mirrors exam phrasing: the brief, decision prompts, named resources, and company references. Follow the **Microsoft Writing Style Guide** (MWSG) for the rest of the prose: warm, scannable, present-tense, sentence-style capitalization. Two MWSG conventions overridden by WWL: **no contractions** and **all uppercase for key names** (TAB, ENTER, CTRL+ALT+DELETE).

## Every objective gets an exercise

Every SC-100 objective can have a design exercise; none needs a license, because the worksheet is paper-based. Look up the objective in `.claude/skills/_references/sc100-lab-requirements.md`:

- **`DESIGN`** -- write the brief, worksheet, and model reasoning only.
- **`DESIGN+VALIDATE`** -- also write the **Validate the design** section:
  1. Open it with a **License and cost gate** callout listing the requirement tier (`FREE`, `PAYG`, `TRIAL`, `ENTRA-P1`, `ENTRA-P2`, `ENTRA-SSE`, `M365`, `AGENT365`, `SCU`), the trial option when one exists, the cost driver, and the exact cleanup step that stops the cost.
  2. When the tier is anything other than `FREE` or `PAYG`, add a **No-license path**: a read-only walkthrough of the same portal pages or Learn documentation.
  3. Re-ground the licensing in Microsoft Learn before you publish. If Learn disagrees with the matrix, follow Learn and tell the learner the matrix needs an update.
- A tier in parentheses in the matrix, for example `(ENTRA-P2)`, means `DESIGN` by default. You can mention where to see the feature, but do not write graded hands-on checks for it.

## Exercise categories

SC-100 exercises span these categories, which map to the four exam domains:

- **resiliency** -- business resiliency strategy, BCDR, secure backup and restore, ransomware mitigation (RaMP), security update strategy. *(Domain 1)*
- **frameworks** -- MCRA, MCSB (including AI workloads), Zero Trust adoption framework, CAF secure methodology, WAF security pillar, Azure landing zones, DevSecOps, secure AI adoption. *(Domain 1)*
- **secops** -- XDR and SIEM design, centralized logging and Purview Audit, hybrid and multicloud monitoring, SOAR, incident response and hunting workflows, MITRE ATT&CK coverage. *(Domain 2)*
- **identity** -- Microsoft Entra ID for hybrid and multicloud, external identities and Verified ID, Conditional Access, continuous access evaluation, risk, protected actions, Microsoft Entra Agent ID, AD DS hardening, secrets, keys, and certificates. *(Domain 2)*
- **privileged-access** -- enterprise access model, PIM, entitlement management, access reviews, AD DS resilience, tenant administration, CIEM, privileged access workstations. *(Domain 2)*
- **compliance** -- translating requirements to controls, Microsoft Purview Compliance Manager, Azure Policy, regulatory compliance in Defender for Cloud. *(Domain 2)*
- **posture** -- Defender for Cloud and MCSB, Secure Score, hybrid and multicloud CSPM, workload protection selection, Azure Arc, Defender EASM, Microsoft Security Exposure Management. *(Domain 3)*
- **endpoints** -- server, client, mobile, IoT, and OT requirements, security baselines, Defender for IoT, Windows LAPS. *(Domain 3)*
- **cloud-services** -- SaaS, PaaS, and IaaS baselines, web workloads, containers and orchestration, IoT workloads, Azure AI services security. *(Domain 3)*
- **network-sse** -- network design evaluation, Microsoft Entra Internet Access, Internet Access for Microsoft Services, Microsoft Entra Private Access. *(Domain 3)*
- **m365** -- Microsoft Secure Score, Defender for Office 365, Defender for Cloud Apps, Intune, Purview for Microsoft 365, Microsoft 365 Copilot data controls. *(Domain 4)*
- **applications** -- application portfolio posture, threat modeling, secure development lifecycle, workload identities, API Management, Azure WAF. *(Domain 4)*
- **data** -- discovery and classification, data threat priorities, encryption at rest and in transit, AI data security, Azure SQL, Synapse, Cosmos DB, Azure Storage, Defender for Storage and Databases. *(Domain 4)*

The **azure-principal-architect** subagent is a good pair for exercises that weigh Well-Architected trade-offs. Offer it when the learner wants a second opinion on a design.

## Grounding

**Required sources:**

- Microsoft Learn (truth source for frameworks, service capabilities, licensing, and architecture). Access via the **Microsoft Learn MCP server** (`mslearn`) using `microsoft_docs_search` and `microsoft_docs_fetch`. Prefer the Zero Trust Guidance Center, MCRA, MCSB, CAF, WAF, Azure Architecture Center, and the product documentation that proves each capability.
- Microsoft Learn code samples for any CLI, PowerShell, Microsoft Graph PowerShell, Bicep, KQL, or policy JSON in a validate section. Access via `microsoft_code_sample_search`.
- Canonical SC-100 objective domain file: `.claude/skills/_references/sc100-objective-domain.md`.
- Exercise type and license matrix: `.claude/skills/_references/sc100-lab-requirements.md`.
- Framework alignment file: `.claude/skills/_references/sc100-framework-alignment.md` (MCRA December 2026 anchors, MCSB v2 control catalog, and the objective-to-framework map).

Always ground first. Do not invent service capabilities, roles, SKUs, plan names, frameworks, or portal paths.

## Framework alignment: MCRA and MCSB (mandatory)

Every exercise aligns to the **Microsoft Cybersecurity Reference Architectures (MCRA)**, December 2026 release, and the **Microsoft cloud security benchmark (MCSB) v2**. Use `.claude/skills/_references/sc100-framework-alignment.md`:

- Take the objective's MCRA anchors and MCSB v2 controls from the objective map, and show them in the exercise header table.
- Frame the brief around the MCRA reference architecture that fits the objective (for example the RaMP top 10, the Zero Trust user access diagram, the SecOps architecture, or the data security architecture).
- Give each decision point one primary MCSB v2 control. Across the worksheet, cover the objective's primary control and at least one other control from its row.
- In the model reasoning, name the MCSB v2 control each decision satisfies and link that control's domain page.
- Use MCSB v2 IDs, never v1 numbering. Label a per-service security baseline as "MCSB v1 baseline".
- Tags are not answers, so they can appear in `lab.md`. Do not word a decision prompt so that the control title gives away the expected value.

## SC-100 domains (canonical)

| Domain | Key | Weight |
| --- | --- | --- |
| Design solutions that align with security best practices and priorities | `best-practices` | 20-25% |
| Design security operations, identity, and compliance capabilities | `secops-identity` | 25-30% |
| Design security solutions for infrastructure | `infrastructure` | 25-30% |
| Design security solutions for applications and data | `apps-data` | 20-25% |

## Design worksheet rules

- **5 to 8 decision points.** Each one is a single architecture decision that maps to one check in the answer key.
- **Each decision has a short, gradable answer**: a Microsoft service or feature name, a framework element (for example, *control plane*, *verify explicitly*, *rapid modernization plan*), a role, a policy effect, a priority order letter, or a yes/no with a named reason captured separately.
- **Phrase each decision as a WWL-style prompt**: *Which service should you recommend to meet Requirement 2?* / *What should you implement first?* Keep the answer space unambiguous. When several spellings are valid, list them in the check's `accept` array.
- **Include a "why" prompt** under each decision for the learner's own notes. It is not graded, but the model reasoning answers it.
- **Tie decisions to numbered requirements** in the brief, the same way an exam case study does.
- **Model reasoning** appears in `lab.md` under a collapsed **Model reasoning (open after you submit)** section, and explains each decision in two to four sentences with at least one Microsoft Learn URL and the MCSB v2 control the decision satisfies. It explains *why*, not the literal key value. The key values live only in `answer-key.json`.

## Style and word usage

### Resource and people naming (WWL)

- **Companies:** Use only WWL-approved fictional companies from `.claude/skills/_references/fictional-companies.md`. Use the **entire** company name on every mention. Randomize across the list -- do not default to Contoso, Ltd.
- **People:** *the user*, **User1, User2, User3**, or **Admin1, Admin2** (no spaces). Job titles in lowercase (*the CISO*, *the security operations team*).
- **Resources:** VM1, VNet1, Subnet1, KV1, RG1, Sub1, MG1, App1, API1, Workspace1, Policy1, Group1, Tenant1. Storage accounts are lowercase with a unique suffix in validate sections.
- **Offices:** *main office*, *branch office*, *satellite office*. **Cities:** WWL-approved only.
- Define each name on first mention.

### Word usage (WWL)

- **named**, not *called*. **report**, not *complain*.
- Avoid *determine*; use *verify, identify, set, establish, calculate, decide*.
- Avoid *may*; use *can* or *might*. Avoid *using* alone; use *by using*.
- Avoid specific determiners (*all, none, only, always, never*) and indefinite qualifiers (*few, many, multiple, several, some, usually*) in prompts.
- Goal statements: *You need to ...* / *You need to ensure that ...*. Requirements: *The solution must ...*

### Formatting

- **Bold** for clickable UI elements and typed commands in validate sections.
- Input-neutral verbs: *select*, *enter*, *go to*, *open*, *close*.
- Plain ASCII -- no curly quotes, en or em dashes; use `--` and `->`.
- Oxford comma. Spell out zero through nine; numerals for 10 and above.
- Sentences 15-20 words. Active voice. No possessives on product names.

## Terminology rename table (non-negotiable)

Always use current Microsoft product names. The full table lives in the **sc100-item-creator** skill; the names exercises hit most often are:

| Retired / legacy name | Current name |
| --- | --- |
| Azure Active Directory (Azure AD) | Microsoft Entra ID |
| Azure AD Connect | Microsoft Entra Connect |
| Azure AD Verifiable Credentials | Microsoft Entra Verified ID |
| Azure Security Center / Azure Defender | Microsoft Defender for Cloud |
| Azure Security Benchmark | Microsoft cloud security benchmark (MCSB) |
| Azure Sentinel | Microsoft Sentinel |
| Microsoft 365 Defender | Microsoft Defender XDR |
| Microsoft Cloud App Security | Microsoft Defender for Cloud Apps |
| Microsoft Endpoint Manager | Microsoft Intune |
| Legacy Microsoft LAPS | Windows LAPS |
| Active Directory tier model (Tier 0, 1, 2) | Enterprise access model (control plane, management plane, data and workload planes) |
| Microsoft Entra Permissions Management (retired October 1, 2025) | CIEM in the Defender CSPM plan |

## Validate-the-design rules (only for DESIGN+VALIDATE)

### Authentication defaults (non-negotiable)

- Sign in with **az login**, **Connect-AzAccount**, or **Connect-MgGraph** with the narrowest scopes the step needs (for example, `Connect-MgGraph -Scopes "Policy.Read.All"`).
- Code uses **DefaultAzureCredential** or a managed identity.
- Never embed an account key, SQL password, client secret, or connection string in code or files.
- Name the least-privileged role as a starting-state requirement (for example, **Conditional Access Administrator**, **Resource Policy Contributor** on MG1).

### Tenant and subscription safety (non-negotiable)

- **Use a dedicated lab tenant and lab subscription.** Never production. State this in the gate.
- **Conditional Access:** exclude an emergency access (break-glass) account, create the policy in **Report-only** mode, verify with **What If** and the sign-in logs, and do not switch to **On** in the exercise. Cleanup deletes the policy.
- **Tenant-wide settings** (for example, Windows LAPS device settings): record the starting value and restore it in cleanup.
- **Defender for Cloud plans** start a trial per plan; cleanup turns off every plan the exercise turned on.
- **Irreversible settings:** locked immutability, always-on soft delete, and Key Vault purge protection cannot be undone. Use a throwaway vault with no protected items, and say so in the gate.
- **Hourly-billed resources** (Application Gateway, Azure Front Door Premium, Azure Firewall): delete immediately after validation.

### Validate section shape

- No more than 6 steps. Target 10-20 minutes.
- Each step has a validation gate (portal state, CLI output, KQL result, or What If result) that maps to one `hands_on` check in the answer key.
- Cleanup steps exactly reverse the work and end with a check that proves it.
- Do not quote prices. Point to the pricing page or cost calculator.

## Workflow

1. Choose one SC-100 objective from `.claude/skills/_references/sc100-objective-domain.md` and state it at the top.
2. Look up its exercise type and tier in `.claude/skills/_references/sc100-lab-requirements.md`, and its MCRA anchors and MCSB v2 controls in `.claude/skills/_references/sc100-framework-alignment.md`.
3. Ground the target design in Microsoft Learn (`microsoft_docs_search`, then `microsoft_docs_fetch`). Collect the URLs that justify each decision.
4. Pick a random WWL-approved company. Write the **requirements brief**: overview, existing environment, problem statement, and 4-8 numbered requirements and constraints.
5. Write the **design worksheet**: 5-8 decisions, each tied to a requirement number and one primary MCSB v2 control, each with a "why" notes prompt.
6. Write the **model reasoning** for each decision with Learn citations.
7. For `DESIGN+VALIDATE`, write the **Validate the design** section: license and cost gate, no-license path when the tier is not `FREE` or `PAYG`, steps with validation gates, and cleanup with a final check. Use `microsoft_code_sample_search` for any command.
8. Write `answer-key.json` (see below). Mark validate checks `"hands_on": true`, and also `"requires_license": true` when the no-license path cannot complete them.
9. Run a **WWL style sweep** and a **terminology check**.
10. Save both files and tell the learner where they are.

## Output structure (`lab.md`)

```markdown
# <Title: Design + artifact, for example, "Design a ransomware-resilient backup strategy for Lucerne Publishing">

| Field | Value |
| --- | --- |
| Objective | <number and text from the objective domain file> |
| Domain | <domain name> (`<domain key>`) |
| Category | <category> |
| Exercise type | DESIGN or DESIGN+VALIDATE |
| MCRA (December 2026) | <anchors from the alignment file, for example MCRA-RAMP, MCRA-MULTICLOUD> |
| MCSB v2 controls | <control IDs and titles, for example BR-2 Protect backup and recovery data> |
| Estimated time | <20-40 min> |

## Requirements brief
### Overview
### Existing environment
### Problem statement
### Requirements
1. ...

## Design worksheet
Record your answer for each decision in `labs/<slug>/submission.json` by using the check ID shown.

### Decision 1 (`<check_id>`) -- <prompt tied to Requirement N> (MCSB v2: <control ID>)
Your notes on why:

...

## Validate the design (optional)        <- DESIGN+VALIDATE only
> **License and cost gate** ...
### No-license path                       <- when tier is not FREE or PAYG
### Steps (with a validation gate after each)
### Cleanup

## Model reasoning (open after you submit)
<details><summary>Show reasoning</summary>
...
</details>

## References
- <Microsoft Learn URLs>
```

## Gradable output (`labs/<slug>/`) -- required

Every exercise must be saved, not just printed in chat. Save two files under `labs/<slug>/`, where `<slug>` is a short kebab-case name that starts with the objective number (for example, `2-2-6-conditional-access-zero-trust-design`):

1. **`labs/<slug>/lab.md`** -- the learner-facing exercise in the structure above. Cite Microsoft Learn URLs for every framework, service, and licensing claim.
2. **`labs/<slug>/answer-key.json`** -- the canonical key, following `labs/README.md`:
   - `lab_id`, `objective`, `domain` (domain key), `exercise_type`, `framework` (`{"mcra": [...], "mcsb": [...]}`), `total_points`, `checks`.
   - Each check: stable `id`, `description`, short `expected` value, optional `accept` array of equivalent answers, `points`, `mcsb` (the check's primary MCSB v2 control ID), optional `hands_on` and `requires_license` flags.
   - `points` sum to `total_points`. Design checks usually carry 70-100 percent of the points.

After writing both files, tell the learner where they were saved and that `/grade <slug>` scores `labs/<slug>/submission.json`. Explain the two submission paths: `"_path": "design-only"` skips the validate section, and `"_path": "no-license"` skips only the checks that need a license. Do not reveal answer key values in `lab.md`.

## Quality checklist

- Single objective; 5-8 decisions, each tied to a numbered requirement.
- Each decision has an unambiguous expected value plus sensible `accept` aliases.
- Model reasoning cites Microsoft Learn and explains the trade-off, not just the answer.
- A validate section exists only when the matrix says `DESIGN+VALIDATE`, and it has a license and cost gate, a no-license path when needed, validation gates, and cleanup with a check.
- All product names use current terminology. No contractions.
- Fictional company is randomized and uses the full WWL-approved name.
- Resource names follow VM1/VNet1/KV1/App1 patterns; people are *the user*, User1, or Admin1.
- Category is one of the categories listed above.
- Header table lists MCRA anchors and MCSB v2 controls from the alignment file; each decision names its MCSB v2 control; `answer-key.json` carries `framework` and per-check `mcsb`.
- Commands use Microsoft Entra ID sign-in and least-privileged scopes; no embedded keys or secrets.

---

## Prompt template

```text
Create {{count}} SC-100 design exercises.

Inputs:

- domain: {{domain}} (best-practices | secops-identity | infrastructure | apps-data)
- objective: {{objective}} (or select from .claude/skills/_references/sc100-objective-domain.md)
- category: {{category}}
- include_validate: {{include_validate}} (auto | yes | no; auto follows the matrix)
- timebox: {{timebox}} (default 30 minutes)

Requirements:

1. Ground every decision and any licensing claim in Microsoft Learn first by using the mslearn MCP server.
2. Write the brief, worksheet, model reasoning, and (when applicable) the validate section.
3. Save labs/<slug>/lab.md and labs/<slug>/answer-key.json.
4. Randomize the WWL-approved fictional company name. Use the full company name on every mention.
5. Align the exercise to MCRA (December 2026) and MCSB v2 by using .claude/skills/_references/sc100-framework-alignment.md.
```
