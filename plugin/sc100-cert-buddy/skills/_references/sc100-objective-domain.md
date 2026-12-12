# SC-100 Objective Domain

Verbatim local mirror of the Microsoft Learn study guide for **Exam SC-100: Microsoft Cybersecurity Architect**, the exam for the **Microsoft Certified: Cybersecurity Architect Expert** certification. This file is the canonical exam-objective reference for this repo. When any content conflicts with this file, this file wins -- or re-sync it from Microsoft Learn and update affected content in the same change.

## Currency

| Field | Value |
| --- | --- |
| Source URL | [https://learn.microsoft.com/credentials/certifications/resources/study-guides/sc-100](https://learn.microsoft.com/credentials/certifications/resources/study-guides/sc-100) |
| Exam page | [https://learn.microsoft.com/credentials/certifications/exams/sc-100/](https://learn.microsoft.com/credentials/certifications/exams/sc-100/) |
| Certification page | [https://learn.microsoft.com/credentials/certifications/cybersecurity-architect-expert/](https://learn.microsoft.com/credentials/certifications/cybersecurity-architect-expert/) |
| Microsoft "skills measured as of" date | **October 21, 2026** |
| Local mirror revision date (last MCP sync) | **2026-12-12** |
| Synced by | Lawrence Mulligan via Microsoft Learn MCP server (`microsoft_docs_fetch`) |

If Microsoft updates the upstream study guide, re-fetch the page and update the **skills measured as of** date and the **local mirror revision date** above in the same PR. Note any wording deltas in the [Change log](#change-log) at the bottom.

As of the last sync, a Practice Assessment is available on AI Skills Navigator ([aka.ms/SC100-PA](http://aka.ms/SC100-PA)). The legacy Practice Assessment on Microsoft Learn ([aka.ms/SC100-LearnPA](https://aka.ms/SC100-LearnPA)) is no longer updated.

## Purpose of the exam

The exam measures the ability to design solutions that align with security best practices and priorities; design security operations, identity, and compliance capabilities; design security solutions for infrastructure; and design security solutions for applications and data.

A score of **700 or greater** is required to pass. Most questions cover features that are general availability (GA). The exam may contain questions on Preview features if those features are commonly used. The bullets that follow each skill illustrate how the skill is assessed; related topics may be covered in the exam.

## Audience profile

As a Microsoft cybersecurity architect, you translate a cybersecurity strategy into capabilities that protect the assets, business, and operations of an organization. You design, guide the implementation of, and maintain security solutions that follow Zero Trust principles and best practices, including security strategies for identity, devices, data, AI, applications, network, infrastructure, and DevOps. Plus, you design solutions for Governance, Risk, and Compliance (GRC), security operations, and security posture management.

As a cybersecurity architect, you continuously collaborate with leaders and practitioners in security, privacy, engineering, and other roles across an organization to plan and implement a cybersecurity strategy that meets the business needs of an organization.

As a candidate for this exam, you have experience implementing or administering solutions in the following areas: identity and access, platform protection, security operations, data and AI security, application security, and hybrid and multicloud infrastructures. You should have expert skills in at least one of those areas, and you should have experience designing security solutions that include Microsoft security technologies.

## Skills at a glance

| # | Functional group | Domain key | Weight |
| --- | --- | --- | --- |
| 1 | Design solutions that align with security best practices and priorities | `best-practices` | **20 -- 25%** |
| 2 | Design security operations, identity, and compliance capabilities | `secops-identity` | **25 -- 30%** |
| 3 | Design security solutions for infrastructure | `infrastructure` | **25 -- 30%** |
| 4 | Design security solutions for applications and data | `apps-data` | **20 -- 25%** |

The domain keys are local to this repo. The slash commands, the skills, and the cert-buddy MCP server use them.

## Domain 1 -- Design solutions that align with security best practices and priorities (20 -- 25%)

### 1.1 Design a resiliency strategy for ransomware and other attacks based on Microsoft Security Best Practices

- 1.1.1 Design a security strategy to support business resiliency goals, including identifying and prioritizing threats to business-critical assets
- 1.1.2 Design solutions for business continuity and disaster recovery (BCDR), including secure backup and restore for hybrid and multicloud environments
- 1.1.3 Design solutions for mitigating ransomware attacks, including prioritization of BCDR and privileged access
- 1.1.4 Evaluate solutions for security updates

### 1.2 Design solutions that align with the Microsoft Cybersecurity Reference Architectures (MCRA) and Microsoft Cloud Security Benchmark (MCSB)

- 1.2.1 Design solutions that align with best practices for cybersecurity capabilities and controls
- 1.2.2 Design solutions that align with best practices for protecting against insider, external, and supply chain attacks
- 1.2.3 Design AI solutions that align to the Microsoft Cloud Security Benchmark
- 1.2.4 Design solutions that align with the Zero Trust adoption framework

### 1.3 Design solutions that align with the Microsoft Cloud Adoption Framework for Azure (CAF) and the Azure Well-Architected Framework

- 1.3.1 Design a strategy for secure AI adoption
- 1.3.2 Design a new or evaluate an existing strategy for security and governance based on the Microsoft Cloud Adoption Framework for Azure (CAF) and the Azure Well-Architected Framework (WAF)
- 1.3.3 Recommend solutions for security and governance based on the Microsoft Cloud Adoption Framework for Azure (CAF) and the Azure Well-Architected Framework
- 1.3.4 Design solutions for implementing and governing security by using Azure landing zones
- 1.3.5 Design a DevSecOps process that aligns with best practices in the Microsoft Cloud Adoption Framework for Azure (CAF)

## Domain 2 -- Design security operations, identity, and compliance capabilities (25 -- 30%)

### 2.1 Design solutions for security operations

- 2.1.1 Design a solution for detection and response that includes extended detection and response (XDR) and security information and event management (SIEM)
- 2.1.2 Design a solution for centralized logging and auditing, including Microsoft Purview Audit
- 2.1.3 Design monitoring to support hybrid and multicloud environments
- 2.1.4 Design a solution for security orchestration, automation, and response (SOAR), including Microsoft Sentinel and Microsoft Defender XDR
- 2.1.5 Design and evaluate security workflows, including incident response, threat hunting, and incident management
- 2.1.6 Design and evaluate threat detection coverage by using MITRE ATT&CK matrices, including Enterprise, Mobile, and industrial control systems (ICS)

### 2.2 Design solutions for identity and access management

- 2.2.1 Design a solution for agent identities using Microsoft Entra Agent ID and conditional access policies
- 2.2.2 Design a solution for access to software as a service (SaaS), platform as a service (PaaS), infrastructure as a service (IaaS), hybrid/on-premises, and multicloud resources, including identity, networking, and application controls
- 2.2.3 Design a solution for Microsoft Entra ID, including hybrid and multi-cloud environments
- 2.2.4 Design a solution for external identities, including business-to-business (B2B) and decentralized identity
- 2.2.5 Design a modern authentication and authorization strategy, including Conditional Access, continuous access evaluation, risk scoring, and protected actions
- 2.2.6 Validate the alignment of Conditional Access policies with a Zero Trust strategy
- 2.2.7 Specify requirements to harden Active Directory Domain Services (AD DS)
- 2.2.8 Design a solution to manage secrets, keys, and certificates

### 2.3 Design solutions for securing privileged access

- 2.3.1 Design a solution for assigning and delegating privileged roles by using the enterprise access model
- 2.3.2 Evaluate the security and governance of Microsoft Entra ID, including Microsoft Entra Privileged Identity Management (PIM), entitlement management, and access reviews
- 2.3.3 Evaluate the security and governance of Active Directory Domain Services (AD DS), including resilience to common attacks
- 2.3.4 Design a solution for securing the administration of cloud tenants, including SaaS and multicloud infrastructure and platforms
- 2.3.5 Design a solution for cloud infrastructure entitlement management
- 2.3.6 Evaluate an access review management solution
- 2.3.7 Design a solution for secure workstations for privileged access, including remote access

### 2.4 Design solutions for regulatory compliance

- 2.4.1 Translate compliance requirements into security controls
- 2.4.2 Design a solution to address compliance requirements by using Microsoft Purview
- 2.4.3 Design Azure Policy solutions to address security and compliance requirements
- 2.4.4 Evaluate and validate alignment with regulatory standards and benchmarks by using Microsoft Defender for Cloud

## Domain 3 -- Design security solutions for infrastructure (25 -- 30%)

### 3.1 Design solutions for security posture management in hybrid and multicloud environments

- 3.1.1 Evaluate security posture by using Microsoft Defender for Cloud, including the Microsoft Cloud Security Benchmark (MCSB)
- 3.1.2 Evaluate security posture by using Microsoft Secure Score
- 3.1.3 Design integrated security posture management solutions that include Microsoft Defender for Cloud in hybrid and multi-cloud environments
- 3.1.4 Select cloud workload protection solutions in Microsoft Defender for Cloud
- 3.1.5 Design a solution for integrating hybrid and multicloud environments by using Azure Arc
- 3.1.6 Design a solution for Microsoft Defender External Attack Surface Management (Defender EASM)
- 3.1.7 Specify requirements and priorities for a posture management process that uses Microsoft Security Exposure Management attack paths, attack surface reduction, security insights, and initiatives

### 3.2 Specify requirements for securing server and client endpoints

- 3.2.1 Specify security requirements for servers, including multiple platforms and operating systems
- 3.2.2 Specify security requirements for mobile devices and clients, including endpoint protection, hardening, and configuration
- 3.2.3 Specify security requirements for IoT devices and embedded systems
- 3.2.4 Evaluate solutions for securing operational technology (OT) and industrial control systems (ICS) by using Microsoft Defender for IoT
- 3.2.5 Specify security baselines for server and client endpoints
- 3.2.6 Evaluate Windows Local Administrator Password Solution (Windows LAPS) solution

### 3.3 Specify requirements for securing SaaS, PaaS, and IaaS services

- 3.3.1 Specify security baselines for SaaS, PaaS, and IaaS services
- 3.3.2 Specify security requirements for IoT workloads
- 3.3.3 Specify security requirements for web workloads
- 3.3.4 Specify security requirements for containers
- 3.3.5 Specify security requirements for container orchestration
- 3.3.6 Evaluate solutions that include Azure AI services security

### 3.4 Evaluate solutions for network security and Security Service Edge (SSE)

- 3.4.1 Evaluate network designs to align with security requirements and best practices
- 3.4.2 Evaluate solutions that use Microsoft Entra Internet Access as a secure web gateway
- 3.4.3 Evaluate solutions that use Microsoft Entra Internet Access for Microsoft Services, including cross-tenant configurations
- 3.4.4 Evaluate solutions that use Microsoft Entra Private Access

## Domain 4 -- Design security solutions for applications and data (20 -- 25%)

### 4.1 Evaluate solutions for securing Microsoft 365

- 4.1.1 Evaluate security posture for productivity and collaboration workloads by using metrics, including Microsoft Secure Score
- 4.1.2 Evaluate solutions that include Microsoft Defender for Office 365 and Microsoft Defender for Cloud Apps
- 4.1.3 Evaluate device management solutions that include Microsoft Intune
- 4.1.4 Evaluate solutions for securing data in Microsoft 365 by using Microsoft Purview
- 4.1.5 Evaluate data security and compliance controls in Microsoft 365 Copilot

### 4.2 Design solutions for securing applications

- 4.2.1 Evaluate the security posture of existing application portfolios
- 4.2.2 Evaluate threats to business-critical applications by using threat modeling
- 4.2.3 Design and implement a full lifecycle strategy for application security
- 4.2.4 Design and implement standards and practices for securing the application development process
- 4.2.5 Map technologies to application security requirements
- 4.2.6 Design a solution for workload identities to authenticate and access Azure resources
- 4.2.7 Design a solution for API management and security
- 4.2.8 Design solutions that secure applications by using Azure Web Application Firewall (WAF)

### 4.3 Design solutions for securing an organization's data

- 4.3.1 Evaluate solutions for data discovery and classification
- 4.3.2 Specify priorities for mitigating threats to data
- 4.3.3 Evaluate solutions for encryption of data at rest and in transit, including Azure Key Vault and infrastructure encryption
- 4.3.4 Design security for data used in AI workloads
- 4.3.5 Design a security solution for data in Azure workloads, including Azure SQL, Azure Synapse Analytics, and Azure Cosmos DB
- 4.3.6 Design a security solution for data in Azure Storage
- 4.3.7 Design a security solution that includes Microsoft Defender for Storage and Microsoft Defender for Databases

## Coverage summary

| Domain | Sub-areas | Skills |
| --- | --- | --- |
| 1 -- Design solutions that align with security best practices and priorities | 3 | 13 |
| 2 -- Design security operations, identity, and compliance capabilities | 4 | 25 |
| 3 -- Design security solutions for infrastructure | 4 | 23 |
| 4 -- Design security solutions for applications and data | 3 | 20 |
| **Total** | **14** | **81** |

Design exercise types and the license and cost tiers for each objective's optional validation section are in [`sc100-lab-requirements.md`](sc100-lab-requirements.md).

## Official training

| Learning path | URL |
| --- | --- |
| Design solutions that align with security best practices and priorities | https://learn.microsoft.com/training/paths/sc-100-design-solutions-best-practices-priorities/ |
| Design security operations, identity, and compliance capabilities | https://learn.microsoft.com/training/paths/sc-100-design-operations-identity-compliance-capabilities/ |
| Design security solutions for infrastructure | https://learn.microsoft.com/training/paths/sc-100-design-security-solutions-infrastructure/ |
| Design security solutions for applications and data | https://learn.microsoft.com/training/paths/sc-100-design-security-solutions-applications-data/ |
| Instructor-led course SC-100T00-A | https://learn.microsoft.com/training/courses/sc-100t00 |

The learning paths include interactive case-study modules, which mirror the case-study format of the exam.

## Study resources (from the study guide)

- Microsoft security documentation: https://learn.microsoft.com/security/
- Microsoft Cybersecurity Reference Architectures: https://learn.microsoft.com/security/cybersecurity-reference-architecture/mcra
- Microsoft Defender for Cloud documentation: https://learn.microsoft.com/azure/defender-for-cloud/
- Zero Trust Guidance Center: https://learn.microsoft.com/security/zero-trust/
- Governance, risk, and compliance in Azure: https://learn.microsoft.com/security/compass/governance
- Exam Prep video: https://aka.ms/SC100-ExamPrep

## Source-of-truth precedence

When facts conflict across files in this repo:

1. The current Microsoft Learn study guide for SC-100 (re-fetch via MCP if uncertain).
2. This file (`.claude/skills/_references/sc100-objective-domain.md`) -- treated as the verbatim local mirror of the above.
3. Skill and command files.

If a skill drifts from this file, fix the skill, not this file.

## Change log

| Local mirror date | Microsoft "skills measured as of" date | Notes |
| --- | --- | --- |
| 2026-12-12 | October 21, 2026 | Initial SC-100 mirror, replacing the SC-500 mirror this repo was ported from. Four domains (20 -- 25% / 25 -- 30% / 25 -- 30% / 20 -- 25%), 14 sub-areas, 81 skills. The local 1.1.1 numbering is added for reference; Microsoft does not number the bullets. Microsoft's change log for this version lists minor changes to "Design solutions for security operations" and "Evaluate solutions for securing Microsoft 365". |
