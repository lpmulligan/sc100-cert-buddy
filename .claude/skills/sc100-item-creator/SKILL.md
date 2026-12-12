---
name: sc100-item-creator
description: Generate SC-100 practice questions and case studies that feel like the real Microsoft Cybersecurity Architect Expert exam without copying it. Every item is grounded in current Microsoft Learn content (Zero Trust, MCRA, MCSB, CAF, WAF, Microsoft Entra, Microsoft Defender XDR, Microsoft Sentinel, Microsoft Defender for Cloud, Microsoft Security Exposure Management, Microsoft Purview), uses current Microsoft product names, and follows the Microsoft Worldwide Learning Exam Writing Style Guide (WWL). Use when the user asks for practice questions, quiz items, a case study, or exam prep.
---

# Skill: sc100.practice_questions.exam_realistic

**Description:** Generate SC-100 practice questions and case studies that feel like the real Microsoft Cybersecurity Architect Expert exam without copying it. Every item is grounded in current Microsoft Learn content, uses current Microsoft product names, and follows Microsoft-style exam item rules: scenario-first stems, plausible distractors, parallel choices, no trick wording.

## Exam facts (canonical)

- **Exam:** SC-100 -- Microsoft Cybersecurity Architect
- **Certification:** Microsoft Certified: Cybersecurity Architect Expert
- **Skills measured as of:** October 21, 2026 (see the objective domain file)
- **Pass score:** 700
- **Study guide URL:** https://learn.microsoft.com/credentials/certifications/resources/study-guides/sc-100
- **Audience profile:** cybersecurity architects who translate a cybersecurity strategy into capabilities that protect an organization. They design, guide the implementation of, and maintain security solutions that follow Zero Trust principles, across identity, devices, data, AI, applications, network, infrastructure, and DevOps, plus GRC, security operations, and security posture management. They have expert skills in at least one implementation area.

## Style precedence

The **Microsoft Worldwide Learning Exam Writing Style Guide** (WWL) is authoritative for every item. The **Microsoft Writing Style Guide** (MWSG) governs prose voice and tone where WWL is silent. When the two guides conflict, **WWL wins**.

Two MWSG conventions overridden by WWL for exam items:

- **No contractions** anywhere in an item.
- **All uppercase** for key names: TAB, ENTER, CTRL+ALT+DELETE.

## Grounding

**Required sources:**

- Microsoft Learn (truth source for objectives, frameworks, and product behavior). Access via the **Microsoft Learn MCP server** `mslearn` using `microsoft_docs_search` and `microsoft_docs_fetch`.
- Key framework anchors on Learn: Zero Trust Guidance Center (`/security/zero-trust/`), MCRA (`/security/zero-trust/microsoft-reference-architecture`, December 2026 release), MCSB v2 (`/security/benchmark/azure/overview` and the `mcsb-v2-<domain>` pages), CAF secure methodology (`/azure/cloud-adoption-framework/secure/`), Azure Well-Architected Framework security pillar (`/azure/well-architected/security/`), privileged access and the enterprise access model (`/security/privileged-access-workstations/`), and ransomware protection (`/security/ransomware/`).
- Microsoft Learn code samples (only when an item shows KQL, Azure Policy JSON, Bicep, or CLI syntax). Access via `microsoft_code_sample_search`.
- Canonical SC-100 objective domain file: `.claude/skills/_references/sc100-objective-domain.md` (verbatim mirror, dated 2026-12-12).
- Framework alignment file: `.claude/skills/_references/sc100-framework-alignment.md` (MCRA anchor vocabulary, MCSB v2 control catalog, and the objective-to-framework map).

Grounding-first rule: query the Microsoft Learn MCP before any other source. Never substitute generic web search.

## SC-100 domains (canonical)

| Domain | Key | Weight |
| --- | --- | --- |
| Design solutions that align with security best practices and priorities | `best-practices` | 20-25% |
| Design security operations, identity, and compliance capabilities | `secops-identity` | 25-30% |
| Design security solutions for infrastructure | `infrastructure` | 25-30% |
| Design security solutions for applications and data | `apps-data` | 20-25% |

Pull specific objectives and sub-domains from `.claude/skills/_references/sc100-objective-domain.md`. If that file is unavailable, query the Microsoft Learn MCP server `mslearn` for the SC-100 study guide.

## What makes an item "SC-100" (expert level)

SC-100 measures architecture judgment, not configuration recall. Every item should force a **design decision** that an architect makes:

- **Recommend** a solution that meets stated business, security, and compliance requirements, with constraints such as cost, minimal administrative effort, or existing licenses.
- **Prioritize** what to do first, for example the rapid modernization plan (RaMP) order for ransomware or the first Zero Trust deployment objective.
- **Evaluate** an existing design against a framework (MCSB, MCRA, CAF, WAF, Zero Trust, the enterprise access model) and pick the gap or the fix.
- **Map** a requirement to the right control plane: identity, network, endpoint, data, application, or SecOps.
- **Select** between similar Microsoft services, for example Microsoft Entra Private Access versus Azure VPN Gateway, Defender CSPM versus Foundational CSPM, Microsoft Sentinel versus Microsoft Defender XDR alone, or Microsoft Purview Information Protection versus Azure Storage encryption.

Avoid portal click paths, cmdlet parameters, and SKU trivia unless the objective itself is about that detail. Default Bloom levels are **Analyze** and **Evaluate**; use **Apply** for easier items.

## Framework alignment: MCRA and MCSB (mandatory)

Every item aligns to the **Microsoft Cybersecurity Reference Architectures (MCRA)**, December 2026 release, and the **Microsoft cloud security benchmark (MCSB) v2**. Follow `.claude/skills/_references/sc100-framework-alignment.md`:

- Look up the objective's row in the objective map. Take the primary MCRA anchor and the primary MCSB v2 control from it.
- Build the scenario around an MCRA idea, not just a product: a RaMP priority, a Zero Trust principle, a critical-asset path, an access pathway, an attack-chain stage, or a reference-architecture building block.
- The correct answer satisfies the primary MCSB control's security principle. At least one distractor fails that control in a realistic way, for example standing access where PA-2 calls for just-in-time access.
- Use MCSB v2 control IDs (for example `PA-2`, `DP-4`, `AI-4`), never v1 numbering. Label a per-service security baseline as "MCSB v1 baseline".
- Tags appear only in Phase 2, because an MCSB control title can give away the answer.

## Style and word usage (WWL, mandatory)

### Question sentence

- Begin with **What** (stand-alone interrogative pronoun) or **Which** (followed by a noun).
- The auxiliary in question sentences is **should**. Do not use *can, must, might, do, would,* or *may* in question sentences.
- Approved stems: *What should you recommend?* / *What should you include in the recommendation?* / *Which solution should you recommend?* / *What should you do first?* / *Which service should you use?* / *Which two actions should you perform?* / *What are two possible ways to achieve this goal?*
- For Choose-N items, embed the count and use a plural noun: *Which two actions should you perform? Each correct answer presents part of the solution.*
- Avoid negatives. If a negative is unavoidable, **CAP** and **bold** it (for example, **NOT**).
- Goal statements use *You need to ...* or *You need to ensure that ...*. Constraints use *The solution must ...* (WWL allows **must** for requirements in the scenario, never in the question sentence).
- Use *of the following* sparingly, only when answer choices are non-parallel.
- True/False stems are not allowed.

### Word usage

- **named**, not *called*, when introducing a name.
- **report**, not *complain*, when describing user feedback.
- Avoid **determine**. Use *verify, clarify, identify, set, discover, establish, calculate, decide*.
- Avoid **may**. Use *can* (valid action) or *might* (possibility).
- Avoid **would** in questions; use *should*. Avoid **would like**; use *want* or *need*.
- Avoid **using** alone; use *by using*. Avoid **with** in place of *by using*.
- Avoid specific determiners: *all, none, only, always, never*.
- Avoid indefinite qualifiers: *few, many, multiple, several, some, usually, a number of*.
- *site* is logical; *location* is physical -- never interchange.
- Use **plural**; do not use *(s)*.
- Present tense throughout.

### People (WWL legal rule)

- Never use a personal name in an item. Use **the user**.
- For multiple people, use **User1, User2, User3** (no spaces).
- For administrators, use **Admin1, Admin2** in the same pattern.
- Roles are fine as job titles in lowercase: *the chief information security officer (CISO)*, *the security operations team*.

### Approved fictional companies (WWL Fictitious Names List)

Use only these companies. Always use the **entire** company name on every mention (write *Litware, Inc.*, not *Litware*; write *Contoso, Ltd.*, not *Contoso*). Randomize across the full list -- do not default to Contoso, Ltd.

| Company | Approved URL |
| --- | --- |
| A. Datum Corporation | adatum.com |
| Adventure Works Cycles | adventure-works.com |
| Alpine Ski House | alpineskihouse.com |
| Bellows College | bellowscollege.com |
| Best For You Organics Company | bestforyouorganics.com |
| Blue Yonder Airlines | blueyonderairlines.com |
| City Power & Light | cpandl.com |
| Coho Vineyard | cohovineyard.com |
| Coho Winery | cohowinery.com |
| Coho Vineyard & Winery | cohovineyardandwinery.com |
| Consolidated Messenger | consolidatedmessenger.com |
| Contoso, Ltd. | contoso.com |
| Contoso Pharmaceuticals | contoso.com |
| Contoso Suites | contososuites.com |
| Fabrikam, Inc. | fabrikam.com |
| Fabrikam Residences | fabrikamresidences.com |
| First Up Consultants | firstupconsultants.com |
| Fourth Coffee | fourthcoffee.com |
| Graphic Design Institute | graphicdesigninstitute.com |
| Humongous Insurance | humongousinsurance.com |
| Lamna Healthcare Company | lamnahealthcare.com |
| Liberty's Delightful Bakery & Cafe | libertysdelightfulbakeryandcafe.com |
| Litware, Inc. | litwareinc.com |
| Lucerne Publishing | lucernepublishing.com |
| Margie's Travel | margiestravel.com |
| Munson's Pickles and Preserves Farm | munsonspicklesandpreservesfarm.com |
| Nod Publishers | nodpublishers.com |
| Northwind Electric Cars | northwindelectriccars.com |
| Northwind Traders | northwindtraders.com |
| Proseware, Inc. | proseware.com |
| Relecloud | relecloud.com |
| School of Fine Art | fineartschool.net |
| Southridge Video | southridgevideo.com |
| Tailspin Toys | tailspintoys.com |
| The Phone Company | thephone-company.com |
| Trey Research | treyresearch.net |
| VanArsdel, Ltd. | vanarsdelltd.com |
| Wide World Importers | wideworldimporters.com |
| Wingtip Toys | wingtiptoys.com |
| Woodgrove Bank | woodgrovebank.com |

### Approved cities (WWL city list)

Use without state, province, or country: Atlanta, Boston, Chicago, Dallas, Denver, Detroit, Los Angeles, Mexico City, Montreal, New York, Ottawa, Quebec, San Diego, San Francisco, Seattle, Toronto, Vancouver; Amsterdam, Athens, Barcelona, Berlin, Brussels, Budapest, Copenhagen, Dublin, Frankfurt, Geneva, Glasgow, Hamburg, Helsinki, Lisbon, London, Madrid, Moscow, Oslo, Paris, Prague, Rome, Stockholm, Vienna, Warsaw; Beijing, Hong Kong, Kyoto, Osaka, Seoul, Shanghai, Taipei, Tokyo; Auckland, Bangkok, Calcutta, Jakarta, Manila, Melbourne, New Delhi, Perth, Singapore, Sydney; Ankara, Baghdad, Damascus, Riyadh, Tel Aviv; Cairo, Cape Town, Johannesburg, Lagos, Nairobi, Tangier; Bogota, Buenos Aires, Caracas, Lima, Rio de Janeiro, Santiago, Sao Paulo.

### Resource names (WWL conventions)

- **Servers:** Server1, Server2; DC1, DC2; SQL1, SQL2 (no space between the noun and the digit).
- **Virtual machines:** VM1, VM2. **Computers:** Computer1, Computer2.
- **Applications:** App1, App2. **Agents:** Agent1, Agent2. **APIs:** API1, API2.
- **Tenants:** Tenant1, Tenant2. **Subscriptions:** Sub1, Sub2. **Management groups:** MG1, MG2. **Resource groups:** RG1, RG2.
- **Virtual networks:** VNet1, VNet2. **Subnets:** Subnet1, Subnet2. **Sites:** Site1, Site2.
- **Key vaults:** KV1, KV2. **Storage accounts:** storage1, storage2 (lowercase).
- **Workspaces:** Workspace1, Workspace2. **Policies:** Policy1, Policy2. **Groups:** Group1, Group2.
- **Forests and domains:** use the company's approved domain (for example, *fabrikam.com*).
- **Offices:** *main office*, *branch office*, *satellite office* (lowercase).
- Define each name on first mention.

### Answer choices (WWL)

- Default 4 choices (A-D) for SC-100 single-correct items: 1 correct + 3 distractors.
- Choose-N items: *N* correct + at least 2 distractors.
- Choices are **mutually exclusive** -- no overlap between any two.
- Choices are **parallel** in form, length, detail, and grammatical structure.
- Choices match the syntax of the question sentence (imperative stem -> imperative choices).
- All choices are sentence fragments (lowercase initial, no end punctuation) **OR** all complete sentences (capitalized, period). Do not mix.
- No *all of the above*, *none of the above*, *both A and B*.
- Eliminate redundant lead-in wording from every choice; move it to the stem.
- Distractors must reference real Microsoft services, frameworks, Microsoft Entra features, Defender plans, Azure RBAC or Microsoft Entra roles, Azure Policy effects, or Purview solutions. Never invent fake names, roles, plans, frameworks, or capabilities.
- No explanations inside answer choices.
- Order choices logically (numerical order; shortest to longest; related pairs together).

### Formatting

- **Bold** for UI element names and PowerShell cmdlets.
- **All uppercase** for key names: TAB, ENTER, CTRL+ALT+DELETE.
- File names labelled with the word *file*: *the main.bicep file*, not *main.bicep* alone.
- Code, KQL queries, and policy JSON appear in fenced code blocks inside the stem when the item needs them.
- Sentence-style capitalization elsewhere, except product names and proper nouns.
- Oxford comma in every list of three or more.
- Plain ASCII only -- no curly quotes, en or em dashes. Use `--` and `->`.
- Spell out zero through nine; numerals for 10 and above.
- **should** = recommendation; **must** = requirement.
- Acronyms: spell out + acronym in parens on first mention (*Microsoft Cybersecurity Reference Architectures (MCRA)*); acronym only after.

### Globalization

- Sentences 15-20 words.
- Active voice (subject + verb + object).
- Simple verb tenses.
- No `/` or `-` as punctuation. Replace *create/edit/display* with *create, edit, and display*.
- No possessives on product names.
- No nominalizations, noun stacks, idioms, slang, or US-only references.

## Terminology rename table (non-negotiable)

Always use current Microsoft product names. Never use a retired or legacy name, even if the user does. Silently map to the current name. If Microsoft Learn shows a different current name, prefer the Learn name.

| Retired / legacy name | Current name |
| --- | --- |
| Azure Active Directory (Azure AD) | Microsoft Entra ID |
| Azure AD tenant | Microsoft Entra tenant |
| Azure AD Conditional Access | Microsoft Entra Conditional Access |
| Azure AD Privileged Identity Management | Microsoft Entra Privileged Identity Management |
| Azure AD Identity Protection | Microsoft Entra ID Protection |
| Azure AD Identity Governance | Microsoft Entra ID Governance |
| Azure AD External Identities / Azure AD B2B | Microsoft Entra External ID |
| Azure AD Verifiable Credentials | Microsoft Entra Verified ID |
| Azure AD Workload Identities | Microsoft Entra Workload ID |
| Azure AD Domain Services | Microsoft Entra Domain Services |
| Azure AD Connect / Azure AD Connect Sync | Microsoft Entra Connect / Microsoft Entra Connect Sync |
| Azure AD Application Proxy | Microsoft Entra application proxy |
| Azure Security Center | Microsoft Defender for Cloud |
| Azure Defender | Microsoft Defender for Cloud workload protection plans |
| Azure Security Benchmark | Microsoft cloud security benchmark (MCSB) |
| Azure Sentinel | Microsoft Sentinel |
| Microsoft 365 Defender | Microsoft Defender XDR |
| Microsoft 365 E5 Security | Microsoft Defender Suite |
| Microsoft Defender ATP | Microsoft Defender for Endpoint |
| Azure Advanced Threat Protection (Azure ATP) | Microsoft Defender for Identity |
| Office 365 ATP | Microsoft Defender for Office 365 |
| Microsoft Cloud App Security (MCAS) | Microsoft Defender for Cloud Apps |
| Threat and Vulnerability Management | Microsoft Defender Vulnerability Management |
| Microsoft Copilot for Security | Microsoft Security Copilot |
| Azure Purview / Microsoft 365 compliance center | Microsoft Purview |
| Microsoft Endpoint Manager | Microsoft Intune |
| Microsoft Endpoint Configuration Manager / System Center Configuration Manager | Microsoft Configuration Manager |
| Legacy Microsoft LAPS | Windows LAPS |
| Azure Policy Guest Configuration / Automanage Machine Configuration | Azure Machine Configuration |
| Log Analytics agent (MMA, OMS agent) | Azure Monitor Agent |
| Azure AI Studio / Azure AI Foundry | Microsoft Foundry |
| Azure OpenAI Service (standalone) | Azure OpenAI in Microsoft Foundry |
| Azure Cognitive Services | Azure AI services |
| Active Directory administrative tier model (Tier 0, 1, 2) | Enterprise access model (control plane, management plane, data and workload planes) |

**Retired, never correct:** Microsoft Entra Permissions Management retired on October 1, 2025. CIEM is now delivered by the Defender CSPM plan in Microsoft Defender for Cloud. Azure Blueprints and legacy Microsoft LAPS can appear only as a distractor, and only when Learn still documents them as deprecated. Never use a retired service as the correct answer.

## Authentication in code (non-negotiable)

- Code in an item uses Microsoft Entra ID authentication: **az login**, **Connect-AzAccount**, managed identities, or `DefaultAzureCredential`.
- Never show storage account keys, SQL passwords, or connection strings as the recommended pattern. When an item tests why those patterns are risky, name the more secure alternative in the rationale.

## Guardrails

- **Exam integrity:** Do not recreate or paraphrase real exam questions. Do not reference braindumps. Write original scenarios and original stems every time.
- **Item quality:** Single skill measured per item. No trivia. No hidden requirements. One problem, one decision. Every requirement the correct answer depends on is stated in the scenario.
- **Audience fit:** Items target an expert cybersecurity architect. Expect recommendations, prioritization, framework alignment, and trade-offs across services. Do not test click paths.
- **Real features only:** Do not invent Microsoft products, services, roles, plans, frameworks, or capabilities. Confine items to features described in the SC-100 study guide and validated through the Microsoft Learn MCP server `mslearn`.
- **Licensing accuracy:** When the correct answer depends on a license or plan (for example, Microsoft Entra ID P2 for risk-based Conditional Access, Microsoft Entra Private Access for ZTNA, or Defender CSPM for attack path analysis and CIEM), state the license constraint in the scenario or make the license the decision. Check `.claude/skills/_references/sc100-lab-requirements.md` and re-ground in Learn.

## Answer choice randomization (non-negotiable)

You MUST randomize which letter (A, B, C, or D) is the correct answer for each question. Do not default to any single letter position.

### Batch balance rule

When delivering 4 or more items in a single quiz or case study:

- **4 to 7 items:** every letter (A, B, C, D) must be the correct answer at least once.
- **8 to 11 items:** every letter must appear at least twice.
- **12 or more items:** target an even split of 25 percent per letter; allowed drift is +/- 1.

**Procedure before delivery:**

1. Count how many times each letter is the correct answer across the drafted batch.
2. If any letter is missing or under the floor, pick one item where the correct answer falls in an over-represented letter and **rewrite the item** so that the correct answer moves to the under-represented letter. Re-shuffle distractor wording so the rewrite is still mutually exclusive and the rationale still maps cleanly.
3. Re-count. Repeat until the batch is balanced.
4. In the end-of-quiz summary, state the final A/B/C/D distribution (for example, *Answer position distribution: A=2, B=3, C=2, D=3*).

Position must carry no signal.

## Workflow

1. Pull the target objective from `.claude/skills/_references/sc100-objective-domain.md` (or query the Microsoft Learn MCP server `mslearn` for the SC-100 study guide if the file is unavailable).
2. Look up the objective in `.claude/skills/_references/sc100-framework-alignment.md` and note its MCRA anchors and MCSB v2 controls. Ground the intended correct design in Microsoft Learn using `microsoft_docs_search` first, then `microsoft_docs_fetch` for full-page detail. Prefer framework and architecture pages (Zero Trust, MCRA, MCSB, CAF, WAF, Azure Architecture Center) plus the product page that proves the capability.
3. If the item shows KQL, Azure Policy JSON, Bicep, or CLI, run `microsoft_code_sample_search` to confirm syntax.
4. Pick a random WWL-approved fictional company. Draft a scenario that states the current environment, the goal, and the constraints, then forces one architect decision.
5. Randomly assign the correct answer to A, B, C, or D. Write 1 correct answer and 3 distractors based on common-but-wrong architecture assumptions (a real service that solves a neighboring problem, a control at the wrong layer, a feature that needs a license the scenario rules out, or the right service in the wrong order). After the batch is drafted, apply the **batch balance rule**.
6. Run a mutual exclusivity check on answer choices.
7. Run a **WWL style sweep**: stem starts with What or Which + should; no banned auxiliaries (can, must, might, do, would, may) in the question sentence; no specific determiners; no indefinite qualifiers; no contractions; choices parallel and consistent; resource names follow the VM1/VNet1/KV1/App1 pattern; companies use the full WWL name; people use *the user* or User1/User2.
8. Run a terminology check: every product name matches the rename table above.
9. Run a candidate clarity check: single skill measured, no trivia, no hidden requirements, expert-level judgment, and any license dependency stated.
10. Prepare rationale internally but do not deliver it yet (see delivery rules).

## Case study format

The SC-100 exam includes case studies: a multi-section company brief followed by several questions that depend on it. Use this format when the learner runs `/case-study` or asks for a case study.

### Brief structure

Present the brief once, before Question 1, under these headings. Keep each section to short paragraphs or bullets; aim for 350-600 words total.

1. **Overview** -- the fictional company (WWL-approved, full name), industry, size, and the offices and cities (WWL-approved cities).
2. **Existing environment** -- identity (for example, an on-premises AD DS forest synced by Microsoft Entra Connect), devices, Azure and multicloud footprint, Microsoft 365 licensing, security tools, and SecOps maturity. Name resources by the WWL pattern.
3. **Problem statements** -- recent incidents, audit findings, or business pain points.
4. **Planned changes** -- projects the company intends to run.
5. **Business requirements** -- outcomes, compliance obligations, cost and administrative-effort constraints.
6. **Technical and security requirements** -- concrete, testable requirements, numbered so questions can reference them (for example, *Requirement 3: Administrators must use phishing-resistant MFA*).

Every fact a question depends on must appear in the brief. Never add a requirement in a question that contradicts the brief.

### Questions

- Default 5 questions; the learner can ask for 4-6.
- Each question is a normal two-phase item (WWL rules, A-D, one correct answer) that starts with a one-line reference, for example *Refer to the Litware, Inc. case study.*
- Spread the questions across different sub-areas named in the brief. Do not repeat an objective.
- Apply the batch balance rule across the case study.
- Do not repeat the brief in each question. If the learner asks, re-display the relevant section only.
- Phase 2 rationale cites the requirement numbers from the brief that make the correct answer correct.
- Spread the case study across at least two MCRA anchors, and include a `framework_alignment` block in each Phase 2.

## Invalid answer handling

When presenting questions interactively:

- **hint:** Provide a clue that eliminates one distractor. Re-present the question with all four choices visible but the eliminated option noted.
- **skip** or **I do not know:** Immediately reveal the correct answer and full rationale (Phase 2), then move on.
- **brief** (case studies only): re-display the brief, then re-present the current question.
- **Unrecognized input:** Prompt: *Please reply with **A**, **B**, **C**, or **D**. You can also enter **hint** for a clue or **skip** to see the answer.*

## Progress tracking

When multiple questions are requested:

- Prefix each with **Question N of M**.
- After the final question, present a summary: total correct, total incorrect, total skipped, and any weak domains identified.

## Scenario-first stem guidance

The stem opens with a workplace scenario before asking the question. Keep stems tight; one problem, one decision.

**Good example:**

> Woodgrove Bank has a Microsoft Entra tenant and an on-premises AD DS forest named woodgrovebank.com. Remote users connect to 12 internal web and file applications through a legacy VPN appliance. The chief information security officer (CISO) wants to replace network-level VPN access with per-application access that evaluates Conditional Access for each application. The solution must use Microsoft Security Service Edge (SSE) capabilities.
>
> What should you recommend?

**Bad example (no scenario, banned auxiliary, trivia):**

> Which port can Microsoft Entra Private Access use?

## Plausible distractor guidance

Distractors reference real Microsoft security services, frameworks, features, roles, or plans that are genuinely related to the topic but incorrect for the specific scenario.

**Good distractors** (real but wrong):

- Microsoft Entra Internet Access with a web content filtering policy (right SSE family, wrong traffic type).
- Azure VPN Gateway with point-to-site connections and Microsoft Entra authentication (still network-level access).
- Microsoft Entra application proxy for every application (handles web apps, not file shares over SMB).

**Bad distractors** (fake or implausible):

- Microsoft Entra Zero Trust Tunnel. (Fake product.)
- The Private App Administrator role. (Fake role.)

## Delivery rules (non-negotiable)

**Phase 1 -- Question only:**

- Show metadata, scenario stem, and choices (A-D).
- Do **NOT** include correct answer, rationale, references, or framework alignment tags.
- End the message and wait for the user to reply.

**Phase 2 -- Evaluation:**

- After the user replies, show:
  - Whether they were correct or incorrect.
  - The correct answer letter.
  - Full rationale for every choice (exactly 2 sentences each).
  - References (Microsoft Learn URLs).
  - Framework alignment (MCRA anchors and MCSB v2 controls).

If multiple questions were requested, repeat the Phase 1 / Phase 2 cycle sequentially.

## Output format

**Phase 1 message (question only):**

- **metadata**
  - exam: SC-100
  - domain: "`<one of the four SC-100 domains>`"
  - objective: "`<specific objective line from .claude/skills/_references/sc100-objective-domain.md>`"
  - bloom: "`<Apply | Analyze | Evaluate>`"
  - difficulty: "`<easy | medium | hard>`"
- **question**
  - stem:
    - `<scenario + question. Tight. One problem. One decision.>`
  - choices:
    - A: "`<choice>`"
    - B: "`<choice>`"
    - C: "`<choice>`"
    - D: "`<choice>`"

*(Stop here. Wait for the user to answer.)*

**Phase 2 message (evaluation, after user replies):**

- **result:** *Correct! / Incorrect.* The correct answer is `<A | B | C | D>`.
- **rationale:**
  - A: "`<2 sentences. Sentence 1: correct or incorrect, and why. Sentence 2: architect-level context -- when this would be the right choice, the misconception it tests, or how it differs from the correct answer.>`"
  - B: "`<same 2-sentence format>`"
  - C: "`<same 2-sentence format>`"
  - D: "`<same 2-sentence format>`"
- **references:**
  - "`<Microsoft Learn URL 1>`"
  - "`<Microsoft Learn URL 2 if needed>`"
- **framework_alignment:**
  - mcra: "`<1-3 anchors from the alignment file, primary first, for example MCRA-RAMP, MCRA-ATTACKCHAIN>`"
  - mcsb: "`<1-4 MCSB v2 control IDs with titles, primary first, for example PA-2 Avoid standing access for user accounts and permissions>`"
  - why: "`<1 sentence: how the correct answer satisfies the primary MCSB control and reflects the MCRA anchor>`"
  - (Add the MCSB v2 domain page of the primary control to **references**.)
- **quality_checklist:**
  - Stem starts with What or Which and uses *should* as the auxiliary.
  - No banned auxiliaries in the question sentence (can, must, might, do, would, may).
  - No specific determiners (all, none, only, always, never) and no indefinite qualifiers (few, many, multiple, several, some, usually).
  - Scenario forces an expert architect decision (recommend, prioritize, evaluate, map, or select).
  - Exactly one skill is being measured.
  - Correct answer is unambiguously correct given Learn docs, including any license or plan dependency.
  - Distractors are plausible, real, and unambiguously wrong.
  - No contractions; minimal negatives; no trick phrasing.
  - Choices are parallel in grammar, length, and scope, and either all fragments or all complete sentences.
  - At least one Microsoft Learn reference is included.
  - MCRA anchors and MCSB v2 controls come from the alignment file and match the objective map; tags appear in Phase 2 only.
  - All product names use current terminology (rename table).
  - Each rationale entry is exactly 2 sentences.
  - Correct answer position is randomized (not always A).
  - Across a 4+ item batch, every letter A/B/C/D appears at least once; across an 8+ item batch, every letter appears at least twice.
  - Fictional company is from the WWL approved list and uses the full company name (not always Contoso, Ltd.).
  - Resource names follow VM1/VNet1/KV1/App1/Subnet1/Site1 patterns; people are *the user* or User1/User2.

---

## Prompt template

You are writing NEW SC-100 practice questions that feel exam-realistic without copying the exam.

**Inputs:**

- mode: {{mode}} (`single` or `case-study`)
- count: {{count}}
- domain: {{domain}} (or pick from `.claude/skills/_references/sc100-objective-domain.md`)
- bloom: {{bloom}}
- constraints: {{constraints}}

**Requirements:**

1. Ground every question in Microsoft Learn first using the Microsoft Learn MCP server `mslearn`.
2. Use `microsoft_code_sample_search` for KQL, Bicep, CLI, or policy syntax accuracy when applicable.
3. Follow guardrails and output format exactly. For `case-study`, present the brief first, then the questions.
4. Randomize the correct answer position across A, B, C, D and apply the batch balance rule.
6. Align every item to MCRA (December 2026) and MCSB v2 by using `.claude/skills/_references/sc100-framework-alignment.md`, and add the `framework_alignment` block in Phase 2.
5. Randomize the WWL-approved fictional company name (full list embedded above).

Deliver {{count}} items.
