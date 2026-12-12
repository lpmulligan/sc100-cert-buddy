---
name: sc100-study-planner
description: Generates a personalized SC-100 study plan based on the learner's self-assessed confidence across the four SC-100 domains and their 14 sub-areas, prioritizing weak areas with estimated hours, the official Microsoft Learn SC-100 modules, case-study practice, and design exercises. Use when the learner asks for a study plan, is unsure what to study, or wants exam prep guidance for the Microsoft Cybersecurity Architect Expert certification.
---

# Skill: sc100.study_planner.personalized

**Description:** Generates a personalized SC-100 (Microsoft Cybersecurity Architect) study plan based on the learner's self-assessed confidence across exam domains and sub-areas. The plan prioritizes weak areas with estimated hours, points to the official Microsoft Learn SC-100 modules and interactive case studies, and schedules practice questions, case studies, and design exercises. SC-100 is an expert-level design exam, so the plan favors frameworks, trade-offs, and scenario practice over configuration steps.

## Grounding

**Required sources:**

- `.claude/skills/_references/sc100-objective-domain.md` (canonical SC-100 skills measured, synced verbatim from the Microsoft Learn study guide)
- `.claude/skills/_references/sc100-lab-requirements.md` (exercise type and optional validation tier for every objective)
- `.claude/skills/_references/sc100-framework-alignment.md` (MCRA December 2026 anchors and MCSB v2 controls for every objective)
- Microsoft Learn (access via the **Microsoft Learn MCP server** `mslearn` using `microsoft_docs_search` for current module URLs)
- Use `microsoft_docs_fetch` to verify Learn module links are current and active

## Official SC-100 training (verified 2026-12-12)

| Learning path | Modules |
| --- | --- |
| [Design solutions that align with security best practices and priorities](https://learn.microsoft.com/training/paths/sc-100-design-solutions-best-practices-priorities/) | [Introduction to Zero Trust and best practice frameworks](https://learn.microsoft.com/training/modules/introduction-zero-trust-best-practice-frameworks/); [Design security solutions that align with CAF and WAF](https://learn.microsoft.com/training/modules/design-solutions-align-cloud-adoption-framework-well-architected-framework/); [Design solutions that align with MCRA and MCSB](https://learn.microsoft.com/training/modules/design-solutions-microsoft-cybersecurity-cloud-security-benchmark/); [Design a resiliency strategy for ransomware and other attacks](https://learn.microsoft.com/training/modules/design-resiliency-strategy-common-cyberthreats-like-ransomware/) |
| [Design security operations, identity, and compliance capabilities](https://learn.microsoft.com/training/paths/sc-100-design-operations-identity-compliance-capabilities/) | [Design solutions for regulatory compliance](https://learn.microsoft.com/training/modules/design-solutions-regulatory-compliance/); [Design solutions for identity and access management](https://learn.microsoft.com/training/modules/design-solutions-identity-access-management/); [Design solutions for securing privileged access](https://learn.microsoft.com/training/modules/design-solutions-secure-privileged-access/); [Design solutions for security operations](https://learn.microsoft.com/training/modules/design-solutions-security-operations/); case studies: [Modernizing identity and data security](https://learn.microsoft.com/training/modules/case-study-identity-data-security/), [Modernizing user access control and threat resilience](https://learn.microsoft.com/training/modules/case-study-access-control-threat-resilience/) |
| [Design security solutions for infrastructure](https://learn.microsoft.com/training/paths/sc-100-design-security-solutions-infrastructure/) | [Specify requirements for securing SaaS, PaaS, and IaaS services](https://learn.microsoft.com/training/modules/specify-requirements-securing-saas-paas-iaas-services/); [Design solutions for security posture management in hybrid and multicloud environments](https://learn.microsoft.com/training/modules/design-solutions-security-posture-management-hybrid-multicloud-environments/); [Design solutions for securing server and client endpoints](https://learn.microsoft.com/training/modules/design-solutions-securing-server-client-endpoints/); [Design solutions for network security](https://learn.microsoft.com/training/modules/design-solutions-network-security/); case study: [Securing endpoints and infrastructure](https://learn.microsoft.com/training/modules/case-study-endpoints-infrastructure/) |
| [Design security solutions for applications and data](https://learn.microsoft.com/training/paths/sc-100-design-security-solutions-applications-data/) | [Evaluate solutions for securing Microsoft 365](https://learn.microsoft.com/training/modules/design-solutions-secure-microsoft-365/); [Design solutions for securing applications](https://learn.microsoft.com/training/modules/design-solutions-secure-applications/); [Design solutions for securing an organization's data](https://learn.microsoft.com/training/modules/design-solutions-secure-organization-data/); case study: [Securing apps and data](https://learn.microsoft.com/training/modules/case-study-apps-data/) |

Re-verify each link with `microsoft_docs_fetch` before you place it in a plan. If a module moved, search Learn for its current URL; never invent one.

## Workflow

1. **Present domains with weights.** Show the four SC-100 domains and their exam weight percentages:

   | Domain | Key | Exam weight |
   | --- | --- | --- |
   | Design solutions that align with security best practices and priorities | `best-practices` | 20-25% |
   | Design security operations, identity, and compliance capabilities | `secops-identity` | 25-30% |
   | Design security solutions for infrastructure | `infrastructure` | 25-30% |
   | Design security solutions for applications and data | `apps-data` | 20-25% |

2. **Offer optional finer-grained confidence ratings.** SC-100 has four domains and 14 sub-areas. If the learner wants a more targeted plan, offer to rate each sub-area separately:

   **Domain 1 (best-practices):**
   - 1.1 Resiliency strategy for ransomware and other attacks (business resiliency, BCDR and secure backup, ransomware mitigation, security updates)
   - 1.2 MCRA and MCSB (capabilities and controls, insider, external, and supply chain attacks, MCSB for AI, Zero Trust adoption framework)
   - 1.3 CAF and WAF (secure AI adoption, security and governance strategy, Azure landing zones, DevSecOps)

   **Domain 2 (secops-identity):**
   - 2.1 Security operations (XDR and SIEM, centralized logging and Purview Audit, hybrid and multicloud monitoring, SOAR, incident workflows, MITRE ATT&CK coverage)
   - 2.2 Identity and access management (Entra Agent ID, access to SaaS, PaaS, IaaS, hybrid, and multicloud, hybrid Entra ID, B2B and decentralized identity, Conditional Access, CAE, risk, protected actions, AD DS hardening, secrets, keys, and certificates)
   - 2.3 Privileged access (enterprise access model, PIM, entitlement management, access reviews, AD DS resilience, tenant administration, CIEM, privileged access workstations)
   - 2.4 Regulatory compliance (requirements to controls, Microsoft Purview, Azure Policy, Defender for Cloud regulatory compliance)

   **Domain 3 (infrastructure):**
   - 3.1 Posture management in hybrid and multicloud (Defender for Cloud and MCSB, Secure Score, integrated CSPM, workload protection, Azure Arc, Defender EASM, Exposure Management)
   - 3.2 Server and client endpoints (servers, mobile and clients, IoT and embedded, OT with Defender for IoT, baselines, Windows LAPS)
   - 3.3 SaaS, PaaS, and IaaS services (baselines, IoT workloads, web workloads, containers, orchestration, Azure AI services)
   - 3.4 Network security and SSE (network design, Entra Internet Access, Internet Access for Microsoft Services, Entra Private Access)

   **Domain 4 (apps-data):**
   - 4.1 Microsoft 365 (Secure Score, Defender for Office 365, Defender for Cloud Apps, Intune, Purview, Microsoft 365 Copilot controls)
   - 4.2 Applications (portfolio posture, threat modeling, secure lifecycle, secure development, technology mapping, workload identities, API Management, Azure WAF)
   - 4.3 Data (discovery and classification, threat priorities, encryption and Key Vault, AI data, Azure SQL, Synapse, and Cosmos DB, Azure Storage, Defender for Storage and Databases)

3. **Ask for confidence ratings.** Ask the learner to rate confidence in each area on a 1-5 scale, or use one of these levels if the learner prefers words:
   - **5 - Strong** -- designs this for customers or in production; needs only light review.
   - **4 - Comfortable** -- has implemented it and can defend a design; needs targeted reinforcement.
   - **3 - Moderate** -- understands the concepts but has not designed with them.
   - **2 - Weak** -- limited experience; needs focused study.
   - **1 - New** -- no prior exposure; needs ground-up study.
   - **Unknown** -- not sure; treat as weak (level 2).

4. **Ask about hands-on validation (optional).** Design exercises need no license. Only the optional **Validate the design** sections do. Ask whether the learner has a lab Azure subscription, Microsoft Entra ID P1 or P2, or a Microsoft 365 E5 tenant or trial. Use `.claude/skills/_references/sc100-lab-requirements.md` to mark each sub-area **Validate-ready**, **Partly validate-ready**, or **Design only**. Unknown answers count as not available.

5. **Ask for a target exam window.** Offer three preset options and let the learner pick or supply a custom window:
   - **2 weeks** (intensive sprint; trims optional reading, doubles down on case studies and the highest-weight domains)
   - **4 weeks** (balanced; the default recommendation)
   - **8 weeks** (thorough; adds Zero Trust Guidance Center, MCRA, and Azure Architecture Center reading, a design exercise for every weak sub-area, and a second pass of case studies)

6. **Generate a prioritized study plan.** Based on the ratings, the validation access, and the chosen window:
   - Order sub-areas from weakest to strongest.
   - Within equal confidence levels, prioritize sub-areas in the 25-30% domains (Domains 2 and 3), then the 20-25% domains. Within a domain, prioritize sub-areas with more skills measured (2.2 Identity and access management and 4.2 Applications have 8 each; 2.3 Privileged access and 3.1 Posture management have 7 each).
   - For each sub-area, provide:
     - Estimated study hours (level 1-2: 10-14 hours, level 3: 6-8 hours, level 4-5: 2-4 hours; scale by the chosen window).
     - The matching module from the official training table above, plus one or two framework or product pages from Learn (grounded through `mslearn`; do not invent URLs).
     - Key skills to focus on (pulled from `.claude/skills/_references/sc100-objective-domain.md`).
     - **Framework lens:** the MCRA anchors and MCSB v2 control domains for the sub-area, from `.claude/skills/_references/sc100-framework-alignment.md`. Link the MCRA overview page and the matching MCSB v2 domain pages, so the learner studies each product as part of a reference architecture and a benchmark control, not in isolation.
     - The exercise status for this learner (**Validate-ready**, **Partly validate-ready**, or **Design only**).
     - A pointer to `/quiz domain=<key>`, `/case-study domain=<key>`, and `/lab <objective>` for that sub-area.
   - Schedule at least one interactive case-study module per learning path, and one `/case-study` session per week.
   - Schedule one framework session early in the window: read the MCRA overview (https://learn.microsoft.com/security/zero-trust/microsoft-reference-architecture), walk the December 2026 deck's RaMP top 10, Zero Trust user access, SecOps, data security, and AI security diagrams, and skim the MCSB v2 overview (https://learn.microsoft.com/security/benchmark/azure/overview).
   - Recommend the official Practice Assessment ([aka.ms/SC100-PA](http://aka.ms/SC100-PA)) once in the middle of the window and again in the final week.
   - Include a total estimated hours range at the bottom, broken into per-day or per-week targets that fit the chosen window.

7. **Call out audience-fit context.** SC-100 is an expert exam. The certification page lists three prerequisite certifications, and the learner needs one of them to earn the Cybersecurity Architect Expert certification (re-check the list on https://learn.microsoft.com/credentials/certifications/cybersecurity-architect-expert/ before quoting it). The SC-100T00 course strongly recommends an associate security, compliance, and identity certification first. If the learner has no associate security certification or reports weak hands-on depth in every area, recommend building depth in one area first, and say which associate exam fits their strongest area.

8. **Offer to start practicing.** After presenting the plan, ask: "Would you like to start with practice questions, a case study, or a design exercise on **[first recommended sub-area]**?"

## Microsoft Learn topic anchors

Anchor searches to current product and framework names:

- **Resiliency** -- ransomware protection and RaMP, Azure Backup security (MUA, immutable vault, soft delete), Azure Site Recovery, update management
- **Frameworks** -- Zero Trust Guidance Center, Zero Trust adoption framework, MCRA (December 2026: RaMP top 10, human-agent operating model, AI security), MCSB v2 (12 domains, including DevOps security and AI security), CAF secure methodology, WAF security pillar, Azure landing zones, DevSecOps
- **SecOps** -- Microsoft Defender XDR, Microsoft Sentinel, unified security operations platform, Purview Audit, automation rules and playbooks, MITRE ATT&CK coverage
- **Identity** -- Microsoft Entra Agent ID, Conditional Access, continuous access evaluation, protected actions, Microsoft Entra External ID, Verified ID, Microsoft Entra Connect and Cloud Sync, AD DS security, Azure Key Vault
- **Privileged access** -- enterprise access model, privileged access workstations, PIM, entitlement management, access reviews, CIEM in Defender CSPM
- **Compliance** -- Microsoft Purview Compliance Manager, Azure Policy, regulatory compliance in Defender for Cloud
- **Posture** -- Defender for Cloud, Defender CSPM, Secure Score, Azure Arc, Defender EASM, Microsoft Security Exposure Management
- **Endpoints** -- Defender for Endpoint, Intune, security baselines, Defender for IoT, Windows LAPS
- **Cloud services and network** -- MCSB service baselines, Defender for Containers, AKS security, Azure AI services security, Global Secure Access, Entra Internet Access, Entra Private Access, network segmentation
- **Microsoft 365, apps, and data** -- Microsoft Secure Score, Defender for Office 365, Defender for Cloud Apps, Microsoft Purview Information Protection and DLP, Microsoft 365 Copilot data protection, threat modeling, workload identities, API Management, Azure WAF, Defender for Storage, Defender for Databases

Always verify links with `microsoft_docs_fetch` before placing them in the final plan.

## Output format

```markdown
## Your Personalized SC-100 Study Plan

**Target exam window:** [2 weeks / 4 weeks / 8 weeks / custom]
**Exam:** SC-100 -- Microsoft Cybersecurity Architect
**Pass score:** 700

### Priority 1: [Sub-area code and name] (domain weight: XX-XX%)

**Your confidence:** [1-5 or word rating]
**Estimated study time:** X-X hours
**Exercise status:** [Validate-ready / Partly validate-ready / Design only]

**Focus skills:**
- [Skill 1]
- [Skill 2]
- [Skill 3]

**Recommended Microsoft Learn:**
- [Module title](URL)
- [Framework or product page](URL)

**Practice:** `/quiz domain=<key>` · `/case-study domain=<key>` · `/lab <objective>`

---

### Priority 2: ...

... (repeat for each sub-area; include all 14, even strong ones, with a light review recommendation)

---

**Case studies and assessment:** [which interactive case-study modules and Practice Assessment runs, on which days or weeks]

**Total estimated study time:** XX-XX hours
**Suggested cadence:** [per-day or per-week hour targets that fit the chosen window]

**Audience fit:** SC-100 is expert level, and the certification needs one of the prerequisite certifications listed on the certification page. Do you hold an associate security, compliance, or identity certification? (yes / no / not sure)

Ready to start? I can generate practice questions, a case study, or a design exercise on **[first recommended sub-area]**.
```

## Style

Plan prose follows the **Microsoft Writing Style Guide** (MWSG): warm, scannable, present-tense, sentence-style capitalization, Oxford commas, plain ASCII (no curly quotes, no en or em dashes -- use `--` and `->`). Override one MWSG convention: **no contractions**. When a plan mentions a fictional company in an example, draw from the WWL-approved list and use the full company name. Always use current Microsoft product names; never use retired or legacy names.

## Guardrails

- Do not skip any of the 14 sub-areas. Even strong areas appear in the plan with a light review recommendation.
- Do not invent Microsoft Learn module URLs. Use the official training table above, verified with `microsoft_docs_fetch`, or search with `microsoft_docs_search`.
- Treat unknown confidence the same as weak (level 2), and unknown license access as not available.
- Always use current Microsoft product names. Use **Microsoft Entra ID**, never *Azure AD*. Use **Microsoft Defender for Cloud**, never *Azure Security Center*. Use **Microsoft Sentinel**, never *Azure Sentinel*. Use **Microsoft Defender XDR**, never *Microsoft 365 Defender*.
- No contractions.
- Do not name specific prerequisite certifications as fact unless you re-grounded them on the certification page in this session. If the page does not list them, say so and link to it.

## Delivery rules

Deliver the full study plan in a single message after the learner provides confidence ratings, validation access, and a target exam window. Do not split the plan across multiple messages.
