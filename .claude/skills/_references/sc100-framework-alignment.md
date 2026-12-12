# SC-100 framework alignment: MCRA and MCSB

Every practice item, case study question, design exercise, and study plan in this repository aligns to two Microsoft frameworks:

- **Microsoft Cybersecurity Reference Architectures (MCRA)**, December 2026 release.
- **Microsoft cloud security benchmark (MCSB) v2** (preview; supersedes v1).

This file is the controlled vocabulary for that alignment. Skills, agents, and the `cert-buddy` MCP server read it. Use only the anchor names and control IDs listed here.

## Sources (verified 2026-12-12)

| Source | Location |
| --- | --- |
| MCRA overview (Learn) | https://learn.microsoft.com/security/zero-trust/microsoft-reference-architecture |
| MCRA December 2026 deck (download linked from the Learn page) | https://download.microsoft.com/download/692e68d0-ddaf-44d7-8136-378f01d9f4a1/MCRA-December-2026.pptx |
| MCRA December 2026 deck (maintainer's local PDF, 93 pages, outside the repo) | `../MCRA-December-2026.pdf` |
| MCSB landing page | https://learn.microsoft.com/security/benchmark/azure/ |
| MCSB v2 overview (domains and control structure) | https://learn.microsoft.com/security/benchmark/azure/overview |
| MCSB v1 security baselines (per-service, still v1) | https://learn.microsoft.com/security/benchmark/azure/security-baselines-overview |

Page numbers below refer to the 93-page PDF export of the December 2026 deck. They help a maintainer find the slide. Never cite a slide page to a learner as a reference; cite the Learn URLs above.

## Rules

1. **Tag every item.** Each practice item, case study question, and design-exercise decision point carries:
   - `mcra`: one to three MCRA anchors from the vocabulary below (primary anchor first).
   - `mcsb`: one to four MCSB v2 control IDs (primary control first), for example `PA-2`.
2. **Pick tags from the objective map.** Start with the row for the item's objective in the objective map below. You can add a control from another domain only when the scenario clearly turns on it.
3. **Reveal tags in Phase 2 only.** An MCSB control title can give away the answer, so tags never appear in a Phase 1 message.
4. **Ground the claim, not the tag.** The tag says which framework element the item exercises. The correct answer is still grounded in a Learn page that proves the capability. When an item cites an MCSB control in the rationale, link the MCSB v2 domain page.
5. **Product names come from Learn.** The deck names some capabilities that are not yet documented on Learn. Use a product name from the deck only after `microsoft_docs_search` confirms it on Learn.
6. **MCSB v2 IDs, not v1.** v2 renumbers some controls and adds the DevOps (DS) and AI domains. Use v1 only when you cite a per-service security baseline, and label it "MCSB v1 baseline".

## MCRA anchor vocabulary (December 2026)

| Anchor | What it covers | Deck pages |
| --- | --- | --- |
| `MCRA-SAF` | Security Adoption Framework: end-to-end strategy, architecture, and implementation that uses Zero Trust principles; SAF workshops | 1, 6-7, 22, 61, 91-92 |
| `MCRA-BESTPRACTICE` | Security antipatterns (fragmented, technology-centric, off-balance, no lifecycle, neglected fundamentals, legacy patterns) and the matching best practices | 8-10, 13 |
| `MCRA-RAMP` | Security Rapid Modernization Plan top 10: collaborate, agentic operating model, Minimum Viable Company, critical systems, hardening, validated backups, IR retainer, IR exercises, phishing-resistant MFA, continuous remediation | 20 |
| `MCRA-ZEROTRUST` | Zero Trust principles (verify explicitly, least privilege, assume compromise), Zero Trust architecture, The Open Group and NIST models, Zero Trust commandments and operating model rules | 18-19, 21, 34-43 |
| `MCRA-CRITICALASSETS` | High value asset protection and monitoring; always prioritize critical business assets and direct paths to them; prevalent, proven, and potential attack techniques | 14-16, 58 |
| `MCRA-ATTACKCHAIN` | Threat environment, threat actors, attacker operations, and defense across the attack chain (email, endpoint, identity, cloud apps, AI and agent exploitation, IoT and OT) | 53-60 |
| `MCRA-CAPABILITIES` | Microsoft security capability mapping to The Open Group Zero Trust components and NIST CSF; capability summary | 25-27, 39, 51 |
| `MCRA-ROLES` | Security responsibilities, accountabilities, and disciplines across the organization; risk of neglect | 45-48 |
| `MCRA-AI` | AI security: securing AI apps and agents, AI shared responsibility, common AI architectural components and threat modeling, Zero Trust for AI adoption, responsible AI, key early AI security initiatives | 4-5, 52, 62-72 |
| `MCRA-ACCESS` | Zero Trust user access and access management: adaptive access for employees, partners, customers, workloads, and AI agent identities; Security Service Edge (ZTNA, SWG, CASB); devices and privileged access workstations; Identity and Adaptive Access Management (IAAM) building blocks | 31-33, 73-81 |
| `MCRA-IDGOV` | Identity governance and identity threat detection: provisioning, entitlement management, access reviews, PIM, terms of use, ID Protection, Defender for Identity | 86 |
| `MCRA-SECOPS` | Security operations: asset-centric SecOps, XDR plus SIEM plus SOAR, case management, threat intelligence, MTTR and dwell time, Security Copilot and agentic SecOps | 25-30, 82-83 |
| `MCRA-DATA` | Data security: data risk management, sensitive data assets, regulatory compliance, privacy, data security operations, and posture | 84 |
| `MCRA-OT` | Operational technology and industrial IoT security reference architecture | 85 |
| `MCRA-MULTICLOUD` | Multicloud and hybrid protection: Defender for Cloud across Azure, other clouds, and on-premises; Azure Arc; IaaS and PaaS | 87-89 |
| `MCRA-DEVSECOPS` | Infrastructure and development security: DevSecOps lifecycle, minimum viable product (MVP) security requirements, continuous improvement | 90 |

## MCSB v2 control catalog

Domains and IDs come from the MCSB v2 overview and domain pages on Learn. Link the domain page when you cite a control.

| Domain (page) | Controls |
| --- | --- |
| [Network security (NS)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-network-security) | NS-1 Establish network segmentation boundaries · NS-2 Secure cloud native services with network controls · NS-3 Deploy firewall at the edge of enterprise network · NS-4 Deploy intrusion detection/intrusion prevention systems (IDS/IPS) · NS-5 Deploy DDoS protection · NS-6 Deploy web application firewall · NS-7 Manage network security centrally and effectively · NS-8 Detect and disable insecure services and protocols · NS-9 Connect on-premises or cloud network privately · NS-10 Ensure Domain Name System (DNS) security |
| [Identity management (IM)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-identity-management) | IM-1 Centralize identity and authentication while ensuring isolation · IM-2 Protect identity and authentication systems · IM-3 Manage application identities securely and automatically · IM-4 Authenticate server and services · IM-5 Use single sign-on (SSO) for application access · IM-6 Use strong authentication controls · IM-7 Restrict resource access based on conditions · IM-8 Restrict the exposure of credentials and secrets |
| [Privileged access (PA)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-privileged-access) | PA-1 Separate and limit highly privileged/administrative users · PA-2 Avoid standing access for user accounts and permissions · PA-3 Manage lifecycle of identities and entitlements · PA-4 Review and reconcile user access regularly · PA-5 Set up emergency access · PA-6 Use privileged access solution · PA-7 Follow just enough administration (least privilege) principle · PA-8 Determine access process for cloud provider support |
| [Data protection (DP)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-data-protection) | DP-1 Discover, classify, and label sensitive data · DP-2 Monitor anomalies and threats targeting sensitive data · DP-3 Encrypt sensitive data in transit · DP-4 Enable data at rest encryption by default · DP-5 Use customer-managed key option in data at rest encryption when required · DP-6 Use a secure key management process · DP-7 Use a secure certificate management process · DP-8 Ensure security of key and certificate repository |
| [Asset management (AM)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-asset-management) | AM-1 Track asset inventory and their risks · AM-2 Use only approved services · AM-3 Ensure security of asset lifecycle management · AM-4 Limit access to asset management · AM-5 Use only approved applications in virtual machine |
| [Logging and threat detection (LT)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-logging-threat-detection) | LT-1 Enable threat detection capabilities · LT-2 Enable threat detection for identity and access management · LT-3 Enable logging for security investigation · LT-4 Enable network logging for security investigation · LT-5 Centralize security log management and analysis · LT-6 Configure log storage retention · LT-7 Use approved time synchronization sources |
| [Incident response (IR)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-incident-response) | IR-1 Preparation - update incident response plan and handling process · IR-2 Preparation - setup incident notification · IR-3 Detection and analysis - create incidents based on high-quality alerts · IR-4 Detection and analysis - investigate an incident · IR-5 Detection and analysis - prioritize incidents · IR-6 Containment, eradication and recovery - automate the incident handling · IR-7 Post-incident activity - conduct lessons learned and retain evidence |
| [Posture and vulnerability management (PV)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-posture-vulnerability-management) | PV-1 Define and establish secure configurations · PV-2 Audit and enforce secure configurations · PV-3 Define and establish secure configurations for compute resources · PV-4 Audit and enforce secure configurations for compute resources · PV-5 Perform vulnerability assessments · PV-6 Rapidly and automatically remediate vulnerabilities · PV-7 Conduct regular red team operations |
| [Endpoint security (ES)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-endpoint-security) | ES-1 Use Endpoint Detection and Response (EDR) · ES-2 Use modern anti-malware software · ES-3 Ensure anti-malware software and signatures are updated |
| [Backup and recovery (BR)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-backup-recovery) | BR-1 Ensure regular automated backups · BR-2 Protect backup and recovery data · BR-3 Monitor backups · BR-4 Regularly test backup |
| [DevOps security (DS)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-devops-security) | DS-1 Conduct threat modeling · DS-2 Secure the software supply chain · DS-3 Secure the DevOps infrastructure · DS-4 Integrate Static Application Security Testing (SAST) · DS-5 Integrate Dynamic Application Security Testing (DAST) · DS-6 Secure the workload lifecycle · DS-7 Implement DevOps logging and monitoring |
| [Artificial intelligence security (AI)](https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-artificial-intelligence-security) | AI-1 Ensure use of approved models · AI-2 Implement multi-layered content filtering · AI-3 Adopt safety meta-prompts · AI-4 Apply least privilege for agent functions · AI-5 Ensure human-in-the-loop · AI-6 Establish monitoring and detection · AI-7 Perform continuous AI Red Teaming |

Each MCSB v2 control also maps to NIST SP 800-53 Rev.5, PCI-DSS v4, CIS Controls v8.1, NIST CSF v2.0, ISO 27001:2022, and SOC 2 on its Learn page. Use those mappings for objective 2.4.1 (translate compliance requirements into controls).

## Objective map

Primary anchor and primary control first. Objective numbers match `.claude/skills/_references/sc100-objective-domain.md`.

### Domain 1 -- best-practices

| Objective | MCRA | MCSB v2 |
| --- | --- | --- |
| 1.1.1 Resiliency strategy, prioritize threats to business-critical assets | `MCRA-CRITICALASSETS`, `MCRA-RAMP` | AM-1, BR-1, IR-1 |
| 1.1.2 BCDR, secure backup and restore for hybrid and multicloud | `MCRA-RAMP`, `MCRA-MULTICLOUD` | BR-2, BR-1, BR-3, BR-4 |
| 1.1.3 Mitigate ransomware, prioritize BCDR and privileged access | `MCRA-RAMP`, `MCRA-ATTACKCHAIN` | BR-2, PA-1, PA-2, IM-6 |
| 1.1.4 Evaluate solutions for security updates | `MCRA-RAMP`, `MCRA-BESTPRACTICE` | PV-6, PV-5, ES-3 |
| 1.2.1 Best practices for cybersecurity capabilities and controls | `MCRA-CAPABILITIES`, `MCRA-ZEROTRUST` | PV-1, AM-2 |
| 1.2.2 Protect against insider, external, and supply chain attacks | `MCRA-ATTACKCHAIN`, `MCRA-DATA`, `MCRA-DEVSECOPS` | DS-2, DP-2, LT-1, PA-1 |
| 1.2.3 AI solutions aligned to MCSB | `MCRA-AI` | AI-1, AI-2, AI-4, AI-6 |
| 1.2.4 Zero Trust adoption framework | `MCRA-ZEROTRUST`, `MCRA-RAMP`, `MCRA-SAF` | IM-7, PA-2, NS-1 |
| 1.3.1 Strategy for secure AI adoption | `MCRA-AI`, `MCRA-SAF` | AI-1, AI-4, AI-5, AM-2 |
| 1.3.2 Design or evaluate a security and governance strategy (CAF, WAF) | `MCRA-SAF`, `MCRA-BESTPRACTICE`, `MCRA-ROLES` | PV-1, PV-2, AM-2 |
| 1.3.3 Recommend security and governance solutions (CAF, WAF) | `MCRA-SAF`, `MCRA-CAPABILITIES` | PV-2, AM-2, LT-5 |
| 1.3.4 Implement and govern security by using Azure landing zones | `MCRA-MULTICLOUD`, `MCRA-ZEROTRUST` | PV-2, NS-1, AM-2, PA-7 |
| 1.3.5 DevSecOps process aligned with CAF | `MCRA-DEVSECOPS` | DS-1, DS-2, DS-3, DS-4 |

### Domain 2 -- secops-identity

| Objective | MCRA | MCSB v2 |
| --- | --- | --- |
| 2.1.1 Detection and response with XDR and SIEM | `MCRA-SECOPS`, `MCRA-ATTACKCHAIN` | LT-1, LT-2, LT-5, IR-3 |
| 2.1.2 Centralized logging and auditing, including Purview Audit | `MCRA-SECOPS`, `MCRA-DATA` | LT-3, LT-5, LT-6 |
| 2.1.3 Monitoring for hybrid and multicloud | `MCRA-SECOPS`, `MCRA-MULTICLOUD` | LT-5, LT-1, LT-4 |
| 2.1.4 SOAR with Microsoft Sentinel and Defender XDR | `MCRA-SECOPS` | IR-6, IR-2 |
| 2.1.5 Security workflows: incident response, hunting, incident management | `MCRA-SECOPS`, `MCRA-RAMP` | IR-4, IR-1, IR-5, IR-7 |
| 2.1.6 Threat detection coverage with MITRE ATT&CK (Enterprise, Mobile, ICS) | `MCRA-ATTACKCHAIN`, `MCRA-SECOPS`, `MCRA-OT` | LT-1, IR-3 |
| 2.2.1 Agent identities with Entra Agent ID and Conditional Access | `MCRA-ACCESS`, `MCRA-AI` | AI-4, IM-3, IM-7 |
| 2.2.2 Access to SaaS, PaaS, IaaS, hybrid, and multicloud resources | `MCRA-ACCESS`, `MCRA-ZEROTRUST` | IM-7, IM-1, IM-5, NS-2 |
| 2.2.3 Microsoft Entra ID for hybrid and multicloud | `MCRA-ACCESS` | IM-1, IM-2 |
| 2.2.4 External identities: B2B and decentralized identity | `MCRA-ACCESS` | IM-1, IM-7, PA-3 |
| 2.2.5 Modern authentication and authorization: CA, CAE, risk, protected actions | `MCRA-ACCESS`, `MCRA-ZEROTRUST` | IM-7, IM-6, LT-2 |
| 2.2.6 Validate CA policy alignment with Zero Trust | `MCRA-ZEROTRUST`, `MCRA-ACCESS` | IM-7, IM-6, PA-5 |
| 2.2.7 Harden AD DS | `MCRA-ACCESS`, `MCRA-ATTACKCHAIN` | IM-2, PA-1 |
| 2.2.8 Manage secrets, keys, and certificates | `MCRA-DATA`, `MCRA-ACCESS` | IM-8, DP-6, DP-7, DP-8 |
| 2.3.1 Enterprise access model for privileged roles | `MCRA-ACCESS`, `MCRA-ZEROTRUST` | PA-1, PA-7 |
| 2.3.2 Evaluate Entra governance: PIM, entitlement management, access reviews | `MCRA-IDGOV` | PA-2, PA-3, PA-4 |
| 2.3.3 Evaluate AD DS security and resilience | `MCRA-ATTACKCHAIN`, `MCRA-IDGOV` | IM-2, PA-1, LT-2 |
| 2.3.4 Secure administration of cloud tenants, SaaS, and multicloud | `MCRA-ACCESS`, `MCRA-MULTICLOUD` | PA-1, PA-6, PA-5, PA-8 |
| 2.3.5 Cloud infrastructure entitlement management (CIEM) | `MCRA-MULTICLOUD`, `MCRA-IDGOV` | PA-7, PA-4 |
| 2.3.6 Evaluate an access review management solution | `MCRA-IDGOV` | PA-4, PA-3 |
| 2.3.7 Secure workstations for privileged access, including remote access | `MCRA-ACCESS` | PA-6, ES-1 |
| 2.4.1 Translate compliance requirements into security controls | `MCRA-CAPABILITIES`, `MCRA-DATA` | PV-1, AM-2 (and the per-control industry mappings) |
| 2.4.2 Address compliance requirements with Microsoft Purview | `MCRA-DATA` | DP-1, LT-6 |
| 2.4.3 Azure Policy for security and compliance | `MCRA-MULTICLOUD`, `MCRA-ZEROTRUST` | PV-2, AM-2 |
| 2.4.4 Validate regulatory alignment with Defender for Cloud | `MCRA-MULTICLOUD` | PV-1, PV-2 |

### Domain 3 -- infrastructure

| Objective | MCRA | MCSB v2 |
| --- | --- | --- |
| 3.1.1 Evaluate posture with Defender for Cloud and MCSB | `MCRA-MULTICLOUD` | PV-1, PV-2, AM-1 |
| 3.1.2 Evaluate posture with Microsoft Secure Score | `MCRA-MULTICLOUD`, `MCRA-CRITICALASSETS` | PV-2, PV-1 |
| 3.1.3 Integrated posture management for hybrid and multicloud | `MCRA-MULTICLOUD` | AM-1, PV-2, PV-5 |
| 3.1.4 Select cloud workload protection solutions | `MCRA-MULTICLOUD`, `MCRA-ATTACKCHAIN` | LT-1, ES-1, PV-5 |
| 3.1.5 Integrate hybrid and multicloud with Azure Arc | `MCRA-MULTICLOUD` | AM-1, PV-4, ES-1 |
| 3.1.6 Defender EASM | `MCRA-ATTACKCHAIN`, `MCRA-CRITICALASSETS` | AM-1, PV-5 |
| 3.1.7 Exposure Management: attack paths, attack surface reduction, insights, initiatives | `MCRA-CRITICALASSETS`, `MCRA-ATTACKCHAIN` | AM-1, PV-5, PV-6 |
| 3.2.1 Security requirements for servers | `MCRA-MULTICLOUD`, `MCRA-ACCESS` | PV-3, PV-4, ES-1, ES-2 |
| 3.2.2 Security requirements for mobile devices and clients | `MCRA-ACCESS` | ES-1, ES-2, IM-7 |
| 3.2.3 Security requirements for IoT devices and embedded systems | `MCRA-OT` | NS-1, PV-3, AM-1 |
| 3.2.4 Evaluate OT and ICS security with Defender for IoT | `MCRA-OT` | NS-1, LT-1, AM-1 |
| 3.2.5 Security baselines for server and client endpoints | `MCRA-ZEROTRUST`, `MCRA-BESTPRACTICE` | PV-3, PV-4 |
| 3.2.6 Evaluate Windows LAPS | `MCRA-ACCESS`, `MCRA-ATTACKCHAIN` | PA-7, IM-8 |
| 3.3.1 Security baselines for SaaS, PaaS, and IaaS | `MCRA-MULTICLOUD` | PV-1, PV-2 (plus MCSB v1 service baselines) |
| 3.3.2 Security requirements for IoT workloads | `MCRA-OT` | NS-2, IM-3, PV-1 |
| 3.3.3 Security requirements for web workloads | `MCRA-ATTACKCHAIN`, `MCRA-DEVSECOPS` | NS-6, NS-5, IM-3 |
| 3.3.4 Security requirements for containers | `MCRA-DEVSECOPS`, `MCRA-MULTICLOUD` | PV-5, DS-2, ES-1 |
| 3.3.5 Security requirements for container orchestration | `MCRA-MULTICLOUD`, `MCRA-DEVSECOPS` | PV-3, PV-4, NS-2, PA-7 |
| 3.3.6 Evaluate Azure AI services security | `MCRA-AI` | AI-1, AI-2, AI-6, NS-2 |
| 3.4.1 Evaluate network designs | `MCRA-ZEROTRUST`, `MCRA-ACCESS` | NS-1, NS-3, NS-7, NS-9 |
| 3.4.2 Entra Internet Access as a secure web gateway | `MCRA-ACCESS` | NS-3, IM-7 |
| 3.4.3 Entra Internet Access for Microsoft Services, cross-tenant | `MCRA-ACCESS` | IM-7, NS-3 |
| 3.4.4 Entra Private Access | `MCRA-ACCESS`, `MCRA-ZEROTRUST` | NS-9, IM-7, NS-1 |

### Domain 4 -- apps-data

| Objective | MCRA | MCSB v2 |
| --- | --- | --- |
| 4.1.1 Evaluate Microsoft 365 posture with metrics, including Secure Score | `MCRA-CAPABILITIES`, `MCRA-ZEROTRUST` | PV-2, PV-1 |
| 4.1.2 Evaluate Defender for Office 365 and Defender for Cloud Apps | `MCRA-ATTACKCHAIN`, `MCRA-ACCESS` | LT-1, DP-2, AM-2 |
| 4.1.3 Evaluate device management with Intune | `MCRA-ACCESS` | PV-3, ES-1, IM-7 |
| 4.1.4 Evaluate Microsoft 365 data security with Purview | `MCRA-DATA` | DP-1, DP-2 |
| 4.1.5 Evaluate data security and compliance controls in Microsoft 365 Copilot | `MCRA-AI`, `MCRA-DATA` | AI-6, DP-1, DP-2 |
| 4.2.1 Evaluate posture of existing application portfolios | `MCRA-DEVSECOPS`, `MCRA-CRITICALASSETS` | AM-1, PV-5, DS-6 |
| 4.2.2 Threat modeling for business-critical applications | `MCRA-DEVSECOPS`, `MCRA-AI` | DS-1 |
| 4.2.3 Full lifecycle strategy for application security | `MCRA-DEVSECOPS` | DS-6, DS-1, DS-3, DS-7 |
| 4.2.4 Standards and practices for secure development | `MCRA-DEVSECOPS` | DS-4, DS-5, DS-2 |
| 4.2.5 Map technologies to application security requirements | `MCRA-CAPABILITIES`, `MCRA-DEVSECOPS` | NS-6, IM-3, DP-6 |
| 4.2.6 Workload identities for Azure resources | `MCRA-ACCESS` | IM-3, IM-8 |
| 4.2.7 API management and security | `MCRA-ACCESS`, `MCRA-DEVSECOPS` | NS-2, IM-3 |
| 4.2.8 Secure applications with Azure WAF | `MCRA-ATTACKCHAIN` | NS-6, NS-5 |
| 4.3.1 Evaluate data discovery and classification | `MCRA-DATA` | DP-1 |
| 4.3.2 Priorities for mitigating threats to data | `MCRA-DATA`, `MCRA-CRITICALASSETS` | DP-2, DP-1 |
| 4.3.3 Evaluate encryption at rest and in transit, Key Vault, infrastructure encryption | `MCRA-DATA` | DP-4, DP-3, DP-5, DP-6 |
| 4.3.4 Security for data used in AI workloads | `MCRA-AI`, `MCRA-DATA` | AI-4, AI-2, DP-1 |
| 4.3.5 Data security for Azure SQL, Synapse Analytics, and Cosmos DB | `MCRA-DATA` | DP-4, DP-2, NS-2 |
| 4.3.6 Data security for Azure Storage | `MCRA-DATA` | IM-8, DP-3, DP-4, NS-2 |
| 4.3.7 Defender for Storage and Defender for Databases | `MCRA-DATA`, `MCRA-MULTICLOUD` | DP-2, LT-1 |

## How to write an aligned item (checklist)

- The scenario reflects an MCRA idea, not just a product: a RaMP priority, a Zero Trust principle, a critical-asset path, an access pathway, an attack-chain stage, or a reference architecture building block.
- The correct answer satisfies the primary MCSB control's security principle. At least one distractor fails that control in a realistic way (wrong layer, wrong order, standing access where PA-2 needs just-in-time, and so on).
- The Phase 2 `framework_alignment` block names the anchors and controls, plus one sentence on how the correct answer satisfies the primary control.
