<!-- Mirror of docs/sc100-glossary.md. Edit the docs copy, then re-copy this file. -->

# SC-100 glossary: Microsoft security architecture terms and the tools that provide them

A study glossary for **Exam SC-100: Microsoft Cybersecurity Architect**. It covers Microsoft frameworks and product-specific terms, not general security concepts.

- **Current as of:** 2026-12-12. Licensing and previews change often. Check the linked Microsoft Learn page before you buy or build.
- **Grounding:** Every entry was checked against Microsoft Learn through the `mslearn` MCP server. Every link points to a Microsoft Learn page.
- **Objective IDs** map to `.claude/skills/_references/sc100-objective-domain.md`, so you can pass them to `/quiz`, `/case-study`, `/lab`, or `/explain`.

Each term lists:

- **Definition:** what it is, in one or two sentences.
- **Provided by:** the Microsoft framework or service that delivers it.
- **Where you use it:** the portal, resource, or guidance set.
- **License or cost:** Free, Included, or Paid. "See Learn" means the licensing page should be checked directly.
- **Exam trap:** the detail most likely to cost you a point.
- **Objective:** the SC-100 objective ID.
- **Learn:** the Microsoft Learn source.

## Acronym index

ALZ · BCDR · CAE · CAF · CIEM · CSPM · CWPP · MCRA · MCSB · MTTR · MUA · PAW · WAF (Well-Architected Framework) · WAF (web application firewall)

---

## Domain 1: Design solutions that align with security best practices and priorities (20-25%)

### Ransomware protection phases

- **Definition:** The Microsoft three-step plan for ransomware: prepare a recovery plan, limit the scope of damage by protecting privileged roles, then make it harder to get in.
- **Provided by:** Microsoft security guidance.
- **Where you use it:** Security strategy and BCDR planning.
- **License or cost:** Free guidance.
- **Exam trap:** The order matters. Recovery comes first because it removes the incentive to pay. Making it harder to get in comes last and must not slow down the first two steps.
- **Objective:** 1.1.3
- **Learn:** https://learn.microsoft.com/security/ransomware/protect-against-ransomware

### Immutable backups

- **Definition:** Backup storage that neither an attacker nor the organization can modify or delete during the retention period. Microsoft calls online immutable storage or offline storage the strongest backup protection.
- **Provided by:** Azure Backup (immutable vault) and Azure Blob immutable storage.
- **Where you use it:** Recovery Services vault or Backup vault properties.
- **License or cost:** See Learn. Azure Backup and its storage are billed.
- **Exam trap:** Requiring MFA or a PIN before changes is *strong* protection, not the *strongest*. Only immutable or offline copies are the strongest.
- **Objective:** 1.1.2, 1.1.3
- **Learn:** https://learn.microsoft.com/azure/backup/backup-azure-immutable-vault-concept

### Multiuser authorization (MUA) and Resource Guard

- **Definition:** An Azure Backup control that requires approval from a separate Resource Guard before critical operations, such as disabling soft delete or reducing retention.
- **Provided by:** Azure Backup.
- **Where you use it:** A Resource Guard resource linked to the vault.
- **License or cost:** See Learn (Azure Backup pricing).
- **Exam trap:** Put the Resource Guard in a different tenant, and do not give the backup admin Contributor on it. Otherwise a compromised admin can approve their own request.
- **Objective:** 1.1.3
- **Learn:** https://learn.microsoft.com/azure/backup/multi-user-authorization-concept

### Microsoft Cybersecurity Reference Architectures (MCRA)

- **Definition:** Diagrams and guidance that show Microsoft security capabilities and how they integrate with each other and with non-Microsoft platforms, organized around Zero Trust.
- **Provided by:** Microsoft security architecture guidance.
- **Where you use it:** Security architecture design and capability mapping.
- **License or cost:** Free guidance.
- **Exam trap:** MCRA describes *capabilities and integration*. For control-by-control configuration baselines, use MCSB.
- **Objective:** 1.2.1
- **Learn:** https://learn.microsoft.com/security/cybersecurity-reference-architecture/mcra

### Microsoft cloud security benchmark (MCSB)

- **Definition:** A set of security controls with technical guidance for Azure and other clouds. It is the Defender for Cloud default initiative and is assessed automatically when Defender for Cloud is enabled.
- **Provided by:** Microsoft Defender for Cloud and Azure Policy.
- **Where you use it:** Defender for Cloud > Regulatory compliance.
- **License or cost:** Free, assessed by Foundational CSPM.
- **Exam trap:** MCSB maps to CIS, NIST, and PCI DSS, and it covers AWS and GCP as well as Azure. MCSB v2 (preview) adds an AI security domain.
- **Objective:** 1.2.3, 3.1.1
- **Learn:** https://learn.microsoft.com/security/benchmark/azure/introduction

### Zero Trust adoption framework

- **Definition:** Microsoft guidance that turns Zero Trust into five business scenarios, starting with "Rapidly modernize your security posture". Each scenario moves through the adoption lifecycle, from defining the strategy to governing and managing, in four implementation stages.
- **Provided by:** Microsoft Zero Trust guidance.
- **Where you use it:** Security strategy, roadmaps, and progress reporting.
- **License or cost:** Free guidance.
- **Exam trap:** The three Zero Trust principles are Verify explicitly, Use least privilege access, and Assume breach. Learn which one each control supports.
- **Objective:** 1.2.4
- **Learn:** https://learn.microsoft.com/security/zero-trust/adopt/zero-trust-adoption-overview

### Cloud Adoption Framework (CAF) Secure methodology

- **Definition:** Security guidance that applies to every CAF phase: strategy, plan, ready, adopt, govern, and manage. It covers posture modernization, incident preparation and response, and the CIA triad.
- **Provided by:** Microsoft Cloud Adoption Framework for Azure.
- **Where you use it:** Cloud adoption planning.
- **License or cost:** Free guidance.
- **Exam trap:** CAF governs the *organization's* journey to the cloud. WAF governs an individual *workload*.
- **Objective:** 1.3.2, 1.3.3
- **Learn:** https://learn.microsoft.com/azure/cloud-adoption-framework/secure/overview

### Well-Architected Framework (WAF) security pillar

- **Definition:** Workload design principles built on Zero Trust and the CIA triad: plan security readiness, and design to protect confidentiality, integrity, and availability.
- **Provided by:** Azure Well-Architected Framework.
- **Where you use it:** Workload design reviews.
- **License or cost:** Free guidance.
- **Exam trap:** Do not confuse the Well-Architected Framework with a web application firewall. The exam uses "WAF" for both, so read the context.
- **Objective:** 1.3.2, 1.3.3
- **Learn:** https://learn.microsoft.com/azure/well-architected/security/principles

### Azure landing zones

- **Definition:** A management group hierarchy, policy assignments, and platform subscriptions that give workloads a governed, secure foundation.
- **Provided by:** Microsoft Cloud Adoption Framework for Azure.
- **Where you use it:** Management groups, Azure Policy, and platform subscriptions.
- **License or cost:** Free design. Deployed resources are billed.
- **Exam trap:** Use policy-driven governance, such as DeployIfNotExists at the management group. Policy enforces guardrails; it does not deploy workloads.
- **Objective:** 1.3.4
- **Learn:** https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-principles

---

## Domain 2: Design security operations, identity, and compliance capabilities (25-30%)

### Microsoft Sentinel automation rules and playbooks

- **Definition:** Automation rules handle incidents centrally, for example to tag, assign, or close them. Playbooks are Azure Logic Apps workflows that run complex responses and integrate with external systems.
- **Provided by:** Microsoft Sentinel.
- **Where you use it:** Microsoft Defender portal > Microsoft Sentinel > Automation.
- **License or cost:** See Learn (Microsoft Sentinel and Azure Logic Apps pricing).
- **Exam trap:** If the requirement only says tag or assign, use an automation rule. If it names an external system such as ServiceNow, you need a playbook.
- **Objective:** 2.1.4
- **Learn:** https://learn.microsoft.com/azure/sentinel/automation/automation

### Conditional Access and Report-only mode

- **Definition:** The Microsoft Entra policy engine that evaluates signals and enforces grant or session controls. Report-only mode evaluates policies on real sign-ins and logs the result without enforcing it.
- **Provided by:** Microsoft Entra ID.
- **Where you use it:** Microsoft Entra admin center > Entra ID > Conditional Access.
- **License or cost:** Paid. Microsoft Entra ID P1 (see https://learn.microsoft.com/entra/fundamentals/licensing).
- **Exam trap:** Microsoft recommends a baseline policy that targets all users and all resources with no app exclusions. Always exclude emergency access accounts and start in Report-only.
- **Objective:** 2.2.5, 2.2.6
- **Learn:** https://learn.microsoft.com/entra/identity/conditional-access/policy-all-users-mfa-strength

### Authentication strengths

- **Definition:** A Conditional Access grant control that requires specific authentication method combinations. The built-in strengths are Multifactor authentication, Passwordless MFA, and Phishing-resistant MFA.
- **Provided by:** Microsoft Entra ID (Conditional Access).
- **Where you use it:** Microsoft Entra admin center > Authentication methods > Authentication strengths.
- **License or cost:** Paid. Microsoft Entra ID P1, because it is applied through Conditional Access.
- **Exam trap:** Push notifications satisfy MFA but are not phishing resistant. For admins, require the Phishing-resistant MFA strength (Windows Hello for Business, FIDO2, or certificate-based authentication).
- **Objective:** 2.2.5, 2.2.6
- **Learn:** https://learn.microsoft.com/entra/identity/authentication/concept-authentication-strengths

### Continuous access evaluation (CAE)

- **Definition:** A mechanism that lets CAE-capable services reject unexpired tokens after critical events, such as a disabled account, a password reset, or elevated user risk.
- **Provided by:** Microsoft Entra ID with CAE-capable services such as Exchange Online, Teams, and SharePoint Online.
- **Where you use it:** Conditional Access session controls.
- **License or cost:** See Learn.
- **Exam trap:** Both the client and the service must be CAE-capable. CAE sessions get long-lived tokens of up to 28 hours, because revocation is event-driven.
- **Objective:** 2.2.5
- **Learn:** https://learn.microsoft.com/entra/identity/conditional-access/concept-continuous-access-evaluation

### Microsoft Entra Agent ID

- **Definition:** An identity framework for AI agents. Agent identities are special service principals created from agent identity blueprints, and each can have a human sponsor.
- **Provided by:** Microsoft Entra ID.
- **Where you use it:** Microsoft Entra admin center > Entra ID > Agents.
- **License or cost:** See Learn. Licensing for agent security features differs from licensing for user identities.
- **Exam trap:** Agents do not use passwords or MFA. Credentials live on the blueprint, and agent identities are single-tenant even when the blueprint is multitenant.
- **Objective:** 2.2.1
- **Learn:** https://learn.microsoft.com/entra/agent-id/what-is-microsoft-entra-agent-id

### Microsoft Entra Verified ID

- **Definition:** A managed verifiable credentials service, based on open standards, that issues and verifies digital credentials such as proof of employment.
- **Provided by:** Microsoft Entra.
- **Where you use it:** Microsoft Entra admin center > Verified ID.
- **License or cost:** See Learn.
- **Exam trap:** The verifier needs no direct integration with the issuer. It validates the issuer's signature through the issuer's decentralized identifier (DID).
- **Objective:** 2.2.4
- **Learn:** https://learn.microsoft.com/entra/verified-id/decentralized-identifier-overview

### Workload identity federation

- **Definition:** Lets external workloads, such as GitHub Actions, exchange their own tokens for Microsoft Entra tokens without stored secrets.
- **Provided by:** Microsoft Entra Workload ID.
- **Where you use it:** Federated credentials on an app registration or user-assigned managed identity.
- **License or cost:** See Learn.
- **Exam trap:** When a requirement says "no secrets in the pipeline", the answer is federation, not a secret stored in Azure Key Vault.
- **Objective:** 1.3.5, 4.2.6
- **Learn:** https://learn.microsoft.com/entra/workload-id/workload-identity-federation

### Enterprise access model

- **Definition:** The Microsoft privileged access model that replaces the AD tier model with a control plane, a management plane, a data/workload plane, and user and app access.
- **Provided by:** Microsoft privileged access guidance.
- **Where you use it:** Privileged access strategy.
- **License or cost:** Free guidance.
- **Exam trap:** Identity administration, such as Microsoft Entra Global Administrator or AD domain admins, belongs to the control plane.
- **Objective:** 2.3.1
- **Learn:** https://learn.microsoft.com/security/privileged-access-workstations/privileged-access-access-model

### Privileged access workstation (PAW)

- **Definition:** A dedicated, hardened device used only for administrative tasks, isolated from email, web browsing, and productivity work.
- **Provided by:** Windows, Microsoft Intune, Microsoft Entra ID, and Microsoft Defender for Endpoint.
- **Where you use it:** Intune device profiles and Conditional Access device filters.
- **License or cost:** Device and Intune licensing apply.
- **Exam trap:** MFA protects authentication, not the device. A compromised workstation can steal tokens after MFA, which is why control plane admins need a PAW.
- **Objective:** 2.3.7
- **Learn:** https://learn.microsoft.com/security/zero-trust/adopt/implement-privileged-access-devices

### Protected actions

- **Definition:** Microsoft Entra permissions that require a Conditional Access authentication context, such as phishing-resistant MFA, at the time the action is performed.
- **Provided by:** Microsoft Entra ID.
- **Where you use it:** Microsoft Entra admin center > Roles and admins > Protected actions.
- **License or cost:** Paid. Microsoft Entra ID P1.
- **Exam trap:** Protected actions enforce step-up at the moment of the action, not at role activation. That is the difference from PIM.
- **Objective:** 2.2.5
- **Learn:** https://learn.microsoft.com/entra/identity/role-based-access-control/protected-actions-overview

### Privileged Identity Management (PIM)

- **Definition:** Just-in-time, time-bound, approval-based activation of Microsoft Entra roles, Azure roles, and group membership.
- **Provided by:** Microsoft Entra ID Governance.
- **Where you use it:** Microsoft Entra admin center > Identity Governance > Privileged Identity Management.
- **License or cost:** Paid. See Learn for the license requirements.
- **Exam trap:** PIM removes standing access. Protected actions add step-up at the time of use. Recommend both when the requirement asks for each.
- **Objective:** 2.3.2
- **Learn:** https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-getting-started

### Defender for Cloud regulatory compliance

- **Definition:** A dashboard that assesses resources against MCSB and other assigned standards, such as PCI DSS or ISO 27001.
- **Provided by:** Microsoft Defender for Cloud.
- **Where you use it:** Defender for Cloud > Regulatory compliance.
- **License or cost:** MCSB is free. Adding other standards requires a paid plan.
- **Exam trap:** Defender for Servers Plan 1 and Defender for APIs Plan 1 do not qualify as the paid plan for extra standards.
- **Objective:** 2.4.4
- **Learn:** https://learn.microsoft.com/azure/defender-for-cloud/assign-regulatory-compliance-standards

---

## Domain 3: Design security solutions for infrastructure (25-30%)

### Microsoft Security Exposure Management

- **Definition:** A unified view of the attack surface across endpoints, identities, cloud, and external assets, with critical asset management, attack paths, choke points, and security initiatives.
- **Provided by:** Microsoft Defender portal.
- **Where you use it:** Microsoft Defender portal > Exposure Management.
- **License or cost:** See Learn. Attack paths depend on the licensed workloads that feed them.
- **Exam trap:** A choke point is a node where many attack paths converge. Fixing it removes several paths at once, so prioritize it.
- **Objective:** 3.1.7
- **Learn:** https://learn.microsoft.com/security-exposure-management/microsoft-security-exposure-management

### Defender CSPM and CIEM

- **Definition:** The paid Defender for Cloud posture plan. It adds attack path analysis, cloud security explorer, and cloud infrastructure entitlement management (CIEM) for excess permissions across Azure, AWS, and GCP.
- **Provided by:** Microsoft Defender for Cloud.
- **Where you use it:** Defender for Cloud > Environment settings > Defender plans.
- **License or cost:** Paid (Defender CSPM). Foundational CSPM is free.
- **Exam trap:** Microsoft Entra Permissions Management was retired on 2025-10-01. CIEM now comes through Defender CSPM (see https://learn.microsoft.com/entra/fundamentals/whats-new-archive).
- **Objective:** 2.3.5, 3.1.3
- **Learn:** https://learn.microsoft.com/azure/defender-for-cloud/permissions-management

### Azure Arc-enabled servers for Defender for Cloud

- **Definition:** Projects on-premises, AWS, and GCP machines into Azure so that Defender for Servers and Azure Policy can protect and govern them.
- **Provided by:** Azure Arc and Microsoft Defender for Cloud.
- **Where you use it:** Azure Arc onboarding, or the AWS and GCP connectors, which deploy Arc automatically.
- **License or cost:** Defender for Servers is paid. See Learn for Azure Arc pricing.
- **Exam trap:** Arc is the recommended onboarding method for non-Azure machines, and the AWS and GCP connectors deploy it for you.
- **Objective:** 3.1.5, 3.2.1
- **Learn:** https://learn.microsoft.com/azure/defender-for-cloud/quickstart-onboard-machines

### Windows LAPS

- **Definition:** Built-in Windows management and backup of local administrator passwords to Microsoft Entra ID or Active Directory.
- **Provided by:** Windows and Microsoft Entra ID.
- **Where you use it:** Microsoft Intune or Group Policy, and Microsoft Entra device settings.
- **License or cost:** Backup to Microsoft Entra ID works with the Free license.
- **Exam trap:** Legacy Microsoft LAPS is blocked on Windows 11 23H2 and later. Recommend Windows LAPS.
- **Objective:** 3.2.6
- **Learn:** https://learn.microsoft.com/entra/identity/devices/howto-manage-local-admin-passwords

### Microsoft Entra Private Access

- **Definition:** The zero trust network access (ZTNA) part of Global Secure Access. It replaces VPNs with identity-aware access to private apps.
- **Provided by:** Microsoft Entra Suite (Global Secure Access).
- **Where you use it:** Microsoft Entra admin center > Global Secure Access.
- **License or cost:** Paid. See https://learn.microsoft.com/entra/global-secure-access/overview-what-is-global-secure-access for licensing.
- **Exam trap:** Quick Access is the VPN-replacement first step. Then use Application Discovery to move to per-app segmentation.
- **Objective:** 3.4.4
- **Learn:** https://learn.microsoft.com/entra/global-secure-access/how-to-private-access-segmentation-strategies

### Azure Web Application Firewall on Azure Front Door

- **Definition:** Layer 7 protection at the global edge, with managed rule sets, bot protection, and custom rules.
- **Provided by:** Azure Front Door.
- **Where you use it:** WAF policy associated with a Front Door profile.
- **License or cost:** Paid. Managed rule sets and bot protection require Front Door Premium.
- **Exam trap:** Front Door Standard supports custom rules only. If the requirement says OWASP managed rules or bot protection, recommend Premium.
- **Objective:** 3.3.3, 4.2.8
- **Learn:** https://learn.microsoft.com/azure/web-application-firewall/afds/afds-overview

---

## Domain 4: Design security solutions for applications and data (20-25%)

### Restricted Content Discovery

- **Definition:** A SharePoint Advanced Management setting that hides a site's content from Microsoft 365 Copilot without changing permissions.
- **Provided by:** SharePoint Advanced Management.
- **Where you use it:** SharePoint admin center, site settings.
- **License or cost:** See Learn.
- **Exam trap:** It does not remove access. Users who already have permissions can still open the content directly. Fix oversharing with permissions as well.
- **Objective:** 4.1.5
- **Learn:** https://learn.microsoft.com/sharepoint/get-ready-copilot-sharepoint-advanced-management

### Conditional Access app control

- **Definition:** Defender for Cloud Apps session policies that proxy sessions in real time, for example to block downloads from unmanaged devices.
- **Provided by:** Microsoft Defender for Cloud Apps with Microsoft Entra Conditional Access.
- **Where you use it:** A Conditional Access session control that routes to Defender for Cloud Apps policies.
- **License or cost:** See Learn.
- **Exam trap:** Allowing browser access while blocking downloads is a session control, not a grant control.
- **Objective:** 4.1.2
- **Learn:** https://learn.microsoft.com/defender-cloud-apps/proxy-intro-aad

### Infrastructure encryption

- **Definition:** A second layer of encryption at the Azure Storage infrastructure level, on top of default service-side encryption.
- **Provided by:** Azure Storage.
- **Where you use it:** Storage account creation settings.
- **License or cost:** Included.
- **Exam trap:** It can be enabled only when the account is created. An existing account needs a new account and a data migration.
- **Objective:** 4.3.3
- **Learn:** https://learn.microsoft.com/azure/storage/common/infrastructure-encryption-enable

### Defender for Storage on-upload malware scanning

- **Definition:** Scans blobs for malware as they are uploaded and publishes results that can trigger automated remediation through Event Grid.
- **Provided by:** Microsoft Defender for Cloud (Defender for Storage).
- **Where you use it:** Defender for Cloud > Defender plans > Storage.
- **License or cost:** Paid (Defender for Storage).
- **Exam trap:** For "quarantine or delete infected uploads automatically", combine the scan results with Event Grid to trigger remediation.
- **Objective:** 4.3.7
- **Learn:** https://learn.microsoft.com/azure/defender-for-cloud/on-upload-malware-scanning

---

## Free vs. paid summary

| Free or included | Paid (plan, SKU, or license) |
| --- | --- |
| Zero Trust, MCRA, MCSB, CAF, WAF guidance | Conditional Access, authentication strengths, protected actions (Microsoft Entra ID P1) |
| MCSB assessment (Foundational CSPM) | Defender CSPM, including attack paths and CIEM |
| Windows LAPS backup to Microsoft Entra ID | Additional compliance standards in Defender for Cloud |
| | Defender for Servers and Defender for Storage |
| | Microsoft Entra Private Access |
| | Front Door Premium WAF managed rules and bot protection |
