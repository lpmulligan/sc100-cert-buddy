# SC-100 design exercise matrix

SC-100 is an expert-level architect exam. Every objective is a **design**, **evaluate**, or **specify** skill, so every `/lab` for SC-100 is a **design exercise**. It has a requirements brief, a design worksheet with graded decision points, and model reasoning grounded in Microsoft Learn.

Some objectives also benefit from proving one design decision in a real tenant. Those exercises add an optional **Validate the design** section. That section is hands-on, so it keeps the full license and cost gate, the no-license path, the tenant safety rules, and cleanup.

This matrix tells the lab creator (and the learner) which objectives get a validate section and what it costs **before** the exercise starts.

Requirements were grounded in Microsoft Learn on **2026-12-12**. Licensing changes often. Re-verify through the `mslearn` MCP server before you publish an exercise, and update this file in the same change.

## Exercise types

| Type | Meaning |
| --- | --- |
| `DESIGN` | Requirements brief, design worksheet, model reasoning. No tenant, no cost. |
| `DESIGN+VALIDATE` | Everything in `DESIGN`, plus a short (10-20 minute) hands-on section that proves one decision. The validate section carries a requirement tier. |

## Requirement tiers (validate section only)

| Tier | Meaning |
| --- | --- |
| `FREE` | Any Azure subscription or Microsoft Entra tenant. No premium license. Little or no cost. |
| `PAYG` | Any Azure subscription, but the validation creates resources that bill while they exist. Cleanup stops the cost. |
| `TRIAL` | A paid Microsoft Defender for Cloud plan (or similar) that offers a free trial. Disable the plan before the trial ends. |
| `ENTRA-P1` | Microsoft Entra ID P1 (standalone, or in Microsoft 365 E3, E5, E7, or Business Premium). |
| `ENTRA-P2` | Microsoft Entra ID P2 or Microsoft Entra ID Governance (standalone, or in Microsoft 365 E5 or E7). |
| `ENTRA-SSE` | Microsoft Entra Internet Access, Microsoft Entra Private Access, or Microsoft Entra Suite, on top of Entra ID P1 or P2. |
| `M365` | A Microsoft 365 tenant with the listed Microsoft 365, Defender, Purview, or Copilot licensing. |
| `AGENT365` | Microsoft Agent 365 (included in Microsoft 365 E7, or an add-on paired with at least Entra ID P1 or Microsoft 365 E3). |
| `SCU` | Microsoft Security Copilot capacity (provisioned SCUs billed by the hour, unless auto-provisioned through Microsoft 365 E5 or E7). |

## Domain 1 -- Design solutions that align with security best practices and priorities

| Objective | Type | Validate tier | Validation idea and cost note |
| --- | --- | --- | --- |
| 1.1.1 Resiliency strategy, prioritize threats to business-critical assets | `DESIGN` | -- | -- |
| 1.1.2 BCDR, secure backup and restore for hybrid and multicloud | `DESIGN+VALIDATE` | `PAYG` | Turn on always-on soft delete and immutability on a Recovery Services vault. **Locked immutability and always-on soft delete cannot be reversed**; use a throwaway vault with no protected items so cleanup can delete it. |
| 1.1.3 Mitigate ransomware, prioritize BCDR and privileged access | `DESIGN` | -- | -- |
| 1.1.4 Evaluate solutions for security updates | `DESIGN` | -- | -- |
| 1.2.1 Best practices for cybersecurity capabilities and controls (MCRA) | `DESIGN` | -- | -- |
| 1.2.2 Protect against insider, external, and supply chain attacks | `DESIGN` | -- | -- |
| 1.2.3 AI solutions aligned to MCSB | `DESIGN` | -- | -- |
| 1.2.4 Zero Trust adoption framework | `DESIGN` | -- | -- |
| 1.3.1 Strategy for secure AI adoption | `DESIGN` | -- | -- |
| 1.3.2 Design or evaluate a security and governance strategy (CAF, WAF) | `DESIGN` | -- | -- |
| 1.3.3 Recommend security and governance solutions (CAF, WAF) | `DESIGN` | -- | -- |
| 1.3.4 Implement and govern security by using Azure landing zones | `DESIGN+VALIDATE` | `FREE` | Create a management group and assign a built-in Azure Policy initiative at that scope, then confirm inheritance. Remove the assignment and management group in cleanup. |
| 1.3.5 DevSecOps process aligned with CAF | `DESIGN` | -- | -- |

## Domain 2 -- Design security operations, identity, and compliance capabilities

| Objective | Type | Validate tier | Validation idea and cost note |
| --- | --- | --- | --- |
| 2.1.1 Detection and response with XDR and SIEM | `DESIGN` | -- | -- |
| 2.1.2 Centralized logging and auditing, including Purview Audit | `DESIGN+VALIDATE` | `M365` | Run a Purview Audit search in the Microsoft Defender portal. Needs a Microsoft 365 tenant with Purview Audit (Standard). No cost. |
| 2.1.3 Monitoring for hybrid and multicloud | `DESIGN` | -- | -- |
| 2.1.4 SOAR with Microsoft Sentinel and Defender XDR | `DESIGN` | -- | -- |
| 2.1.5 Security workflows: incident response, hunting, incident management | `DESIGN` | -- | -- |
| 2.1.6 Threat detection coverage with MITRE ATT&CK | `DESIGN+VALIDATE` | `TRIAL` | Open the Sentinel MITRE ATT&CK page and read coverage for active rules. Sentinel workspace trial; delete the workspace in cleanup (removing Sentinel alone does not delete it). |
| 2.2.1 Agent identities with Entra Agent ID and Conditional Access | `DESIGN` | (`AGENT365`) | Walkthrough only by default. Conditional Access for agents needs Microsoft Agent 365 (Microsoft 365 E7, or Agent 365 plus at least Entra ID P1 or Microsoft 365 E3). |
| 2.2.2 Access to SaaS, PaaS, IaaS, hybrid, and multicloud resources | `DESIGN` | -- | -- |
| 2.2.3 Microsoft Entra ID for hybrid and multicloud | `DESIGN` | -- | -- |
| 2.2.4 External identities: B2B and decentralized identity | `DESIGN` | -- | -- |
| 2.2.5 Modern authentication and authorization: CA, CAE, risk, protected actions | `DESIGN+VALIDATE` | `ENTRA-P1` | Create a Conditional Access policy in **Report-only** mode and use What If. Protected actions also need Entra ID P1. Risk-based policies need `ENTRA-P2`. **Exclude a break-glass account.** |
| 2.2.6 Validate CA policy alignment with Zero Trust | `DESIGN+VALIDATE` | `ENTRA-P1` | Same as 2.2.5. Review policies against the Zero Trust baseline in Report-only mode and the What If tool. Delete test policies in cleanup. |
| 2.2.7 Harden AD DS | `DESIGN` | -- | -- |
| 2.2.8 Manage secrets, keys, and certificates | `DESIGN+VALIDATE` | `PAYG` | Create a key vault that uses the Azure RBAC permission model and assign a least-privileged data plane role to a managed identity. Per-operation charges. Use soft delete without purge protection so cleanup can purge the vault. |
| 2.3.1 Enterprise access model for privileged roles | `DESIGN` | -- | -- |
| 2.3.2 Evaluate Entra governance: PIM, entitlement management, access reviews | `DESIGN` | (`ENTRA-P2`) | Walkthrough by default. PIM and access reviews need Entra ID P2 or Entra ID Governance. |
| 2.3.3 Evaluate AD DS security and resilience | `DESIGN` | -- | -- |
| 2.3.4 Secure administration of cloud tenants, SaaS, and multicloud | `DESIGN` | -- | -- |
| 2.3.5 Cloud infrastructure entitlement management (CIEM) | `DESIGN` | (`TRIAL`) | CIEM is in the Defender CSPM plan. Microsoft Entra Permissions Management retired on October 1, 2025; never recommend it. |
| 2.3.6 Evaluate an access review management solution | `DESIGN` | (`ENTRA-P2`) | Walkthrough by default. |
| 2.3.7 Secure workstations for privileged access, including remote access | `DESIGN` | -- | -- |
| 2.4.1 Translate compliance requirements into security controls | `DESIGN` | -- | -- |
| 2.4.2 Address compliance requirements with Microsoft Purview | `DESIGN` | (`M365`) | Walkthrough of Compliance Manager by default. |
| 2.4.3 Azure Policy for security and compliance | `DESIGN+VALIDATE` | `FREE` | Assign a built-in policy with the **Deny** or **Audit** effect and check compliance. Remove assignments and custom definitions in cleanup. |
| 2.4.4 Validate regulatory alignment with Defender for Cloud | `DESIGN+VALIDATE` | `FREE` / `TRIAL` | Review MCSB in the regulatory compliance dashboard (free with Foundational CSPM). Adding other standards needs Defender CSPM (30-day trial). Remove added standards in cleanup. |

## Domain 3 -- Design security solutions for infrastructure

| Objective | Type | Validate tier | Validation idea and cost note |
| --- | --- | --- | --- |
| 3.1.1 Evaluate posture with Defender for Cloud and MCSB | `DESIGN+VALIDATE` | `FREE` | Review MCSB recommendations and secure score controls under Foundational CSPM. No cost. |
| 3.1.2 Evaluate posture with Microsoft Secure Score | `DESIGN+VALIDATE` | `FREE` / `M365` | Azure secure score is free in Defender for Cloud. Microsoft Secure Score in the Defender portal needs a Microsoft 365 tenant. |
| 3.1.3 Integrated posture management for hybrid and multicloud | `DESIGN` | -- | -- |
| 3.1.4 Select cloud workload protection solutions | `DESIGN+VALIDATE` | `TRIAL` | Compare plans on **Environment settings** and turn on one plan to see its trial. Each plan has its own 30-day trial; turn it off in cleanup. |
| 3.1.5 Integrate hybrid and multicloud with Azure Arc | `DESIGN+VALIDATE` | `PAYG` | Onboard one VM or local machine as an Azure Arc-enabled server. Arc itself is free; extensions and Defender plans can bill. Remove the machine in cleanup. |
| 3.1.6 Defender EASM | `DESIGN` | (`TRIAL`) | Walkthrough by default. Each new EASM resource gets a 30-day trial, then bills per billable asset. |
| 3.1.7 Exposure Management: attack paths, attack surface reduction, insights, initiatives | `DESIGN` | (`M365`) | Walkthrough by default. Exposure Management needs a qualifying license (for example, Microsoft 365 E5, Defender for Endpoint, or Defender for Cloud). |
| 3.2.1 Security requirements for servers | `DESIGN` | -- | -- |
| 3.2.2 Security requirements for mobile devices and clients | `DESIGN` | -- | -- |
| 3.2.3 Security requirements for IoT devices and embedded systems | `DESIGN` | -- | -- |
| 3.2.4 Evaluate OT and ICS security with Defender for IoT | `DESIGN` | -- | OT monitoring uses site-based licenses purchased in the Microsoft 365 admin center. Walkthrough only. |
| 3.2.5 Security baselines for server and client endpoints | `DESIGN` | -- | -- |
| 3.2.6 Evaluate Windows LAPS | `DESIGN+VALIDATE` | `FREE` | Turn on Windows LAPS in Entra device settings and review the role that reads passwords. Backup to Entra ID needs only Entra ID Free; devices must be Entra joined or hybrid joined. Restore the original setting in cleanup. |
| 3.3.1 Security baselines for SaaS, PaaS, and IaaS | `DESIGN` | -- | -- |
| 3.3.2 Security requirements for IoT workloads | `DESIGN` | -- | -- |
| 3.3.3 Security requirements for web workloads | `DESIGN` | -- | -- |
| 3.3.4 Security requirements for containers | `DESIGN` | -- | -- |
| 3.3.5 Security requirements for container orchestration | `DESIGN` | -- | -- |
| 3.3.6 Evaluate Azure AI services security | `DESIGN` | -- | -- |
| 3.4.1 Evaluate network designs | `DESIGN` | -- | -- |
| 3.4.2 Entra Internet Access as a secure web gateway | `DESIGN` | (`ENTRA-SSE`) | Walkthrough by default. Internet Access profile needs Entra ID P1 or P2 plus Entra Internet Access or Entra Suite. |
| 3.4.3 Entra Internet Access for Microsoft Services, cross-tenant | `DESIGN` | (`ENTRA-P1`) | The Microsoft traffic profile is included with Entra ID P1 or P2. |
| 3.4.4 Entra Private Access | `DESIGN` | (`ENTRA-SSE`) | Walkthrough by default. Private Access profile needs Entra ID P1 or P2 plus Entra Private Access or Entra Suite. |

## Domain 4 -- Design security solutions for applications and data

| Objective | Type | Validate tier | Validation idea and cost note |
| --- | --- | --- | --- |
| 4.1.1 Evaluate Microsoft 365 posture with metrics, including Secure Score | `DESIGN+VALIDATE` | `M365` | Review Microsoft Secure Score categories and recommended actions in the Defender portal. No cost. |
| 4.1.2 Evaluate Defender for Office 365 and Defender for Cloud Apps | `DESIGN` | -- | -- |
| 4.1.3 Evaluate device management with Intune | `DESIGN` | -- | -- |
| 4.1.4 Evaluate Microsoft 365 data security with Purview | `DESIGN` | -- | -- |
| 4.1.5 Evaluate data security and compliance controls in Microsoft 365 Copilot | `DESIGN` | -- | -- |
| 4.2.1 Evaluate posture of existing application portfolios | `DESIGN` | -- | -- |
| 4.2.2 Threat modeling for business-critical applications | `DESIGN` | -- | -- |
| 4.2.3 Full lifecycle strategy for application security | `DESIGN` | -- | -- |
| 4.2.4 Standards and practices for secure development | `DESIGN` | -- | -- |
| 4.2.5 Map technologies to application security requirements | `DESIGN` | -- | -- |
| 4.2.6 Workload identities for Azure resources | `DESIGN+VALIDATE` | `FREE` | Assign a managed identity a least-privileged role and confirm it with `az role assignment list`. The hosting resource might bill. |
| 4.2.7 API management and security | `DESIGN` | -- | -- |
| 4.2.8 Secure applications with Azure WAF | `DESIGN+VALIDATE` | `PAYG` | Create a WAF policy in Detection mode on Application Gateway WAF_v2 or Azure Front Door Premium. **Bills by the hour**; delete immediately after validation. |
| 4.3.1 Evaluate data discovery and classification | `DESIGN` | -- | -- |
| 4.3.2 Priorities for mitigating threats to data | `DESIGN` | -- | -- |
| 4.3.3 Evaluate encryption at rest and in transit, Key Vault, infrastructure encryption | `DESIGN` | -- | -- |
| 4.3.4 Security for data used in AI workloads | `DESIGN` | -- | -- |
| 4.3.5 Data security for Azure SQL, Synapse Analytics, and Cosmos DB | `DESIGN` | -- | -- |
| 4.3.6 Data security for Azure Storage | `DESIGN+VALIDATE` | `PAYG` | Turn off shared key authorization on a storage account and verify Entra ID data access. Low cost; delete the account in cleanup. |
| 4.3.7 Defender for Storage and Defender for Databases | `DESIGN+VALIDATE` | `TRIAL` | Turn on Defender for Storage on one account. 30-day trial; malware scanning bills per GB scanned after the trial. Turn the plan off in cleanup. |

A tier in parentheses, for example `(ENTRA-P2)`, means the exercise is `DESIGN` by default. The lab creator might offer an optional walkthrough of the licensed feature, but it does not write a graded hands-on section for it.

## How exercises handle a gate the learner cannot meet

The design worksheet never needs a license. For a `DESIGN+VALIDATE` exercise:

1. The **Validate the design** section opens with a **License and cost gate** callout: the tier, the trial option if any, the cost driver, and the cleanup step that stops the cost.
2. When the tier is not `FREE` or `PAYG`, the section adds a **No-license path**: a read-only walkthrough of the same portal screens or Learn documentation.
3. In `answer-key.json`, every validate check is marked `"hands_on": true`. Checks that also need the license are marked `"requires_license": true`. A learner who skips the validate section submits `"_path": "design-only"`; a learner who follows the no-license path submits `"_path": "no-license"`.

## Sources (Microsoft Learn, verified 2026-12-12)

- Conditional Access licensing: https://learn.microsoft.com/entra/identity/conditional-access/overview
- Entra licensing, Entra Suite, Conditional Access for agents: https://learn.microsoft.com/entra/fundamentals/licensing
- Conditional Access for agents: https://learn.microsoft.com/entra/identity/conditional-access/agent-id
- Protected actions licensing: https://learn.microsoft.com/entra/identity/role-based-access-control/protected-actions-overview
- PIM licensing: https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-getting-started
- Global Secure Access licensing: https://learn.microsoft.com/entra/global-secure-access/overview-what-is-global-secure-access
- Traffic forwarding profile licensing: https://learn.microsoft.com/entra/global-secure-access/concept-traffic-forwarding
- Windows LAPS licensing: https://learn.microsoft.com/windows-server/identity/laps/laps-overview
- Windows LAPS in Entra ID: https://learn.microsoft.com/entra/identity/devices/howto-manage-local-admin-passwords
- CIEM in Defender CSPM: https://learn.microsoft.com/azure/defender-for-cloud/permissions-management
- Permissions Management retirement: https://learn.microsoft.com/entra/fundamentals/whats-new-archive
- Exposure Management licensing: https://learn.microsoft.com/security-exposure-management/integration-licensing
- Defender for Cloud free trial: https://learn.microsoft.com/azure/defender-for-cloud/free-trial
- Defender CSPM plans: https://learn.microsoft.com/azure/defender-for-cloud/concept-cloud-security-posture-management
- Defender EASM billing: https://learn.microsoft.com/azure/external-attack-surface-management/understanding-billable-assets
- Defender for IoT licensing: https://learn.microsoft.com/azure/defender-for-iot/organizations/license-and-trial-license-extention
- Secure Azure Backup (MUA, soft delete, immutability): https://learn.microsoft.com/azure/backup/secure-backup
- Immutable vault: https://learn.microsoft.com/azure/backup/backup-azure-immutable-vault-concept
- Sentinel billing and trial: https://learn.microsoft.com/azure/sentinel/billing
- Purview Audit search in the Defender portal: https://learn.microsoft.com/defender-office-365/audit-log-search-defender-portal
