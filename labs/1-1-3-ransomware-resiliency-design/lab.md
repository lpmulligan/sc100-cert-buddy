# Design a ransomware-resilient recovery strategy for Wide World Importers

| Field | Value |
| --- | --- |
| Objective | 1.1.3 Design solutions for mitigating ransomware attacks, including prioritization of BCDR and privileged access |
| Domain | Design solutions that align with security best practices and priorities (`best-practices`) |
| Category | resiliency |
| Exercise type | DESIGN |
| MCRA (December 2026) | MCRA-RAMP, MCRA-ATTACKCHAIN |
| MCSB v2 controls | BR-2 Protect backup and recovery data, PA-1 Separate and limit highly privileged/administrative users, BR-1 Ensure regular automated backups, BR-4 Regularly test backup |
| Estimated time | 25 min |

## Requirements brief

### Overview

Wide World Importers is a distribution company with a main office in Seattle and two branch offices. The company runs its order management system on Azure virtual machines and Azure SQL, and it backs up the virtual machines to a Recovery Services vault named Vault1 by using Azure Backup.

### Existing environment

- Azure resources live in a single Microsoft Entra tenant named Tenant1.
- Admin1 and Admin2 are backup administrators. Both hold the Backup Contributor role on Vault1.
- Backups run nightly. Nobody has tested a full restore in the past year.
- Restoration procedures and network diagrams are stored on a file share in the same environment that they describe.

### Problem statement

A peer company in the same industry paid a ransom after attackers encrypted its servers and deleted its online backups. The CISO of Wide World Importers wants a mitigation plan that makes paying a ransom unnecessary, and wants it sequenced by the Microsoft ransomware guidance.

### Requirements

1. The plan must start with the work stream that most directly removes the need to pay a ransom.
2. The plan must name the work stream that comes second.
3. A compromised Backup Contributor account must not be able to disable soft delete, reduce retention, or delete backup data without approval from a separate security administrator.
4. The approval control in Requirement 3 must stay effective even if an attacker fully controls Tenant1.
5. The strongest available protection for backup data must ensure that neither an attacker nor Wide World Importers can modify stored backups.
6. Backup copies must follow the 3-2-1 rule.
7. Wide World Importers must verify, within a defined period, that its mean time to recover (MTTR) meets the business continuity and disaster recovery (BCDR) goal.

## Design worksheet

Record your answer for each decision in `labs/1-1-3-ransomware-resiliency-design/submission.json` by using the check ID shown.

### Decision 1 (`first_priority`) -- Which ransomware work stream should Wide World Importers start first to meet Requirement 1? (MCSB v2: BR-1)

Your notes on why:

### Decision 2 (`second_priority`) -- Which work stream should come second to meet Requirement 2? (MCSB v2: PA-1)

Your notes on why:

### Decision 3 (`backup_tamper_protection`) -- Which Azure Backup capability should you recommend to meet Requirement 3? (MCSB v2: BR-2)

Your notes on why:

### Decision 4 (`resource_guard_location`) -- Where should you place the resource that enforces the approval in Decision 3 to meet Requirement 4? (MCSB v2: BR-2)

Your notes on why:

### Decision 5 (`strongest_backup_protection`) -- What type of storage should you recommend for backups to meet Requirement 5? (MCSB v2: BR-2)

Your notes on why:

### Decision 6 (`offsite_copies`) -- How many offsite or offline copies does the 3-2-1 rule in Requirement 6 require? Answer with a number. (MCSB v2: BR-1)

Your notes on why:

### Decision 7 (`mttr_verification_days`) -- Within how many days should Wide World Importers verify that MTTR meets the BCDR goal to meet Requirement 7? Answer with a number. (MCSB v2: BR-4)

Your notes on why:

## Model reasoning (open after you submit)

<details><summary>Show reasoning</summary>

**Decision 1.** The Microsoft ransomware guidance orders the work in three steps, and the first step minimizes the attacker's monetary incentive. If the organization can restore the enterprise without paying, the main reason to pay disappears. Microsoft calls restoring from immutable storage the most immediate and effective action. (https://learn.microsoft.com/security/ransomware/protect-against-ransomware, https://learn.microsoft.com/security/ransomware/protect-against-ransomware-phase1)

**Decision 2.** The second step limits the scope of damage. Attackers who cannot gain privileged access across business-critical systems find it much harder to profit, and they are more likely to give up. The third step, making it hard to get in, matters, but Microsoft warns that it should not slow progress on the first two steps. (https://learn.microsoft.com/security/ransomware/protect-against-ransomware-phase2, https://learn.microsoft.com/security/ransomware/protect-against-ransomware)

**Decision 3.** Multiuser authorization uses an Azure resource named Resource Guard to require approval for critical operations on Recovery Services vaults and Backup vaults. Disabling soft delete and removing the protection itself are mandatory protected operations. Reducing retention and deleting protection are protected by default. Without this control, any compromised user with Backup Contributor access can perform these operations. (https://learn.microsoft.com/azure/backup/multi-user-authorization-concept)

**Decision 4.** A different user must own the Resource Guard, and the backup administrators must not hold Contributor, Backup MUA Admin, or Backup MUA Operator on it. Microsoft recommends creating the Resource Guard in a different tenant from the production tenant. Compromised credentials in Tenant1 then cannot perform protected operations unless a security administrator in the second tenant approves them. (https://learn.microsoft.com/azure/backup/azure-backup-data-protection-best-practices)

**Decision 5.** Microsoft separates strong protection, which requires out-of-band steps such as multifactor authentication or a PIN before online backups are modified, from the strongest protection. The strongest protection stores backups in online immutable storage, such as Azure Blob immutable storage, or fully offline. Only immutable or fully offline copies are out of reach of both the attacker and the organization. Because Wide World Importers wants online backups it can restore from quickly, immutable storage is the design answer, with the offline copy covered by the 3-2-1 rule. (https://learn.microsoft.com/security/ransomware/protect-against-ransomware-phase1)

**Decision 6.** The 3-2-1 rule means three copies (the original plus two backups), on two storage types, with one offsite or cold copy. The offsite copy survives an attack that reaches every online system in the environment. Wide World Importers should also protect the restoration procedures and network diagrams, because attackers deliberately target the documents that recovery depends on. (https://learn.microsoft.com/azure/security/fundamentals/backup-plan-to-protect-against-ransomware)

**Decision 7.** The Microsoft recovery plan sets an implementation result of 30 days to ensure that MTTR meets the BCDR goal, as measured during simulations and real operations. Wide World Importers has not tested a restore in a year, so it should start with a "recover from zero" exercise. (https://learn.microsoft.com/security/ransomware/protect-against-ransomware-phase1)

</details>

## References

- Microsoft Cybersecurity Reference Architectures (MCRA): https://learn.microsoft.com/security/zero-trust/microsoft-reference-architecture
- MCSB v2 Backup and recovery (BR): https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-backup-recovery
- MCSB v2 Privileged access (PA): https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-privileged-access
- https://learn.microsoft.com/security/ransomware/protect-against-ransomware
- https://learn.microsoft.com/security/ransomware/protect-against-ransomware-phase1
- https://learn.microsoft.com/security/ransomware/protect-against-ransomware-phase2
- https://learn.microsoft.com/azure/security/fundamentals/backup-plan-to-protect-against-ransomware
- https://learn.microsoft.com/azure/backup/multi-user-authorization-concept
- https://learn.microsoft.com/azure/backup/azure-backup-data-protection-best-practices
