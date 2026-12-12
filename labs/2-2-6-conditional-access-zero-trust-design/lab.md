# Validate a Zero Trust Conditional Access design for Alpine Ski House

| Field | Value |
| --- | --- |
| Objective | 2.2.6 Validate the alignment of Conditional Access policies with a Zero Trust strategy |
| Domain | Design security operations, identity, and compliance capabilities (`secops-identity`) |
| Category | identity |
| Exercise type | DESIGN+VALIDATE |
| MCRA (December 2026) | MCRA-ZEROTRUST, MCRA-ACCESS |
| MCSB v2 controls | IM-7 Restrict resource access based on conditions, IM-6 Use strong authentication controls, PA-5 Set up emergency access |
| Validation tier | ENTRA-P1 |
| Estimated time | 35 min (20 min design, 15 min validate) |

## Requirements brief

### Overview

Alpine Ski House runs resorts in three countries and uses Microsoft 365 with Microsoft Entra ID P1 licenses for every employee. The identity team drafted Conditional Access policies, and the CISO asked you to validate them against Zero Trust guidance before anything is enforced.

### Existing environment

- Tenant1 is the production Microsoft Entra tenant. Security defaults were turned off when Conditional Access licensing was purchased.
- The help desk still uses an IMAP-based ticketing integration that signs in with a username and password.
- Admin1 holds the Global Administrator role and signs in with a password plus Microsoft Authenticator push notifications.
- Two emergency access accounts exist, but no draft policy excludes them.
- The draft baseline policy targets only Office 365 and requires multifactor authentication.

### Problem statement

The CISO is concerned that the draft policies leave gaps an attacker could use, and that turning them on could lock out every administrator.

### Requirements

1. Sign-ins that use protocols which cannot perform multifactor authentication must be stopped.
2. Accounts that hold privileged directory roles must use authentication methods that resist phishing.
3. A policy misconfiguration must never lock every administrator out of Tenant1.
4. Every new policy must be evaluated against real sign-ins before it is enforced.
5. Administrators must be able to simulate how policies apply to a specific user and sign-in condition before enforcement.
6. The baseline multifactor authentication policy must follow the Microsoft recommendation for its target resources.

## Design worksheet

Record your answer for each decision in `labs/2-2-6-conditional-access-zero-trust-design/submission.json` by using the check ID shown.

### Decision 1 (`legacy_auth_control`) -- Which Conditional Access policy should you recommend to meet Requirement 1? (MCSB v2: IM-6)

Your notes on why:

### Decision 2 (`admin_auth_strength`) -- Which built-in authentication strength should you require for privileged roles to meet Requirement 2? (MCSB v2: IM-6)

Your notes on why:

### Decision 3 (`policy_exclusion`) -- Which accounts should every policy exclude to meet Requirement 3? (MCSB v2: PA-5)

Your notes on why:

### Decision 4 (`rollout_state`) -- Which policy state should every new policy start in to meet Requirement 4? (MCSB v2: IM-7)

Your notes on why:

### Decision 5 (`simulation_tool`) -- Which Conditional Access tool should administrators use to meet Requirement 5? (MCSB v2: IM-7)

Your notes on why:

### Decision 6 (`baseline_target_resources`) -- Which target resources should the baseline multifactor authentication policy include to meet Requirement 6? (MCSB v2: IM-7)

Your notes on why:

## Validate the design (optional)

> **License and cost gate**
>
> - **Requirement tier:** `ENTRA-P1`. Conditional Access requires Microsoft Entra ID P1 or P2. A Microsoft Entra ID P2 trial is available from the Microsoft Entra admin center (https://aka.ms/azureadlicense).
> - **Cost:** No Azure consumption. Licenses are per user. See the Microsoft Entra pricing page; this exercise does not quote prices.
> - **Tenant safety:** Use a dedicated lab tenant, never Tenant1 or any production tenant. Create an emergency access account first and exclude it. Keep the policy in **Report-only**. Do not switch it to **On** in this exercise.
> - **Least privilege:** Sign in as a user who holds the **Conditional Access Administrator** role.
> - **Cleanup:** Delete the policy you create. The final cleanup step is graded.

### No-license path

Without Microsoft Entra ID P1 or P2, read the "Block legacy authentication" and "Require phishing-resistant multifactor authentication for administrators" policy articles listed in the references. Then add `"_path": "no-license"` to your submission. The grader skips every check in this section.

### Steps

1. In the lab tenant, sign in to the Microsoft Entra admin center (https://entra.microsoft.com) as the Conditional Access Administrator. Go to **Entra ID** > **Conditional Access** > **Policies** and select **New policy**. Name the policy **Policy1**.
2. Under **Users or workload identities**, include **All users** and exclude your emergency access account. Under **Target resources**, include **All resources**. Under **Grant**, select **Require authentication strength** > **Multifactor authentication strength**. Set **Enable policy** to **Report-only** and select **Create**.
   - *Validation gate (`policy1_state`):* Record the state that the policy list shows for Policy1.
3. Select **What If**. Choose the emergency access account as the user, choose **All resources**, and run the simulation.
   - *Validation gate (`whatif_breakglass`):* Record whether Policy1 appears under **Policies that will apply** or **Policies that will not apply**. Enter `will apply` or `will not apply`.
4. Run **What If** again for a test user named User1.
   - *Validation gate (`whatif_user1`):* Record whether Policy1 will apply to User1. Enter `yes` or `no`.

### Cleanup

5. Delete Policy1. Confirm it no longer appears in **Policies**.
   - *Validation gate (`cleanup_done`):* Enter `yes` when Policy1 is deleted.

## Model reasoning (open after you submit)

<details><summary>Show reasoning</summary>

**Decision 1.** Legacy protocols such as IMAP and SMTP basic authentication do not support multifactor authentication, and most password spray and credential stuffing attacks use them. A Conditional Access policy that blocks legacy authentication closes this gap. Move the help desk integration to modern authentication (OAuth 2.0) before you enforce the policy. (https://learn.microsoft.com/entra/identity/conditional-access/policy-block-legacy-authentication)

**Decision 2.** The Phishing-resistant MFA strength allows only Windows Hello for Business or a platform credential, FIDO2 security keys, and Microsoft Entra certificate-based authentication (multifactor). Admin1 currently uses push notifications, which satisfy multifactor authentication but are not phishing resistant. Microsoft recommends this strength for privileged roles such as Global Administrator and Conditional Access Administrator. (https://learn.microsoft.com/entra/identity/authentication/concept-authentication-strengths)

**Decision 3.** Microsoft recommends excluding emergency access (break-glass) accounts from Conditional Access policies. If a misconfiguration locks out every administrator, an emergency access account can still sign in and recover access. Audit the exclusion list regularly, because every exclusion is also a gap. (https://learn.microsoft.com/entra/identity/conditional-access/policy-block-example)

**Decision 4.** Report-only mode evaluates a policy during real sign-ins and logs the result without enforcing it. Administrators review the results in the sign-in logs, or in the Conditional Access insights workbook, and switch to **On** only after the impact is understood. (https://learn.microsoft.com/entra/identity/conditional-access/concept-conditional-access-report-only)

**Decision 5.** The What If tool simulates which policies apply to a specific user and set of conditions, before any real sign-in occurs. It complements report-only mode, which relies on real traffic. Microsoft recommends both tools before you enable a block or grant policy. (https://learn.microsoft.com/entra/identity/conditional-access/policy-block-example)

**Decision 6.** Microsoft recommends a baseline policy that targets all users and all resources, with no app exclusions, and requires multifactor authentication. The draft targets only Office 365, so sign-ins to the Azure portal and other resources would escape the baseline. In Zero Trust terms, the draft fails to verify explicitly for every resource. (https://learn.microsoft.com/entra/identity/conditional-access/policy-all-users-mfa-strength)

</details>

## References

- Microsoft Cybersecurity Reference Architectures (MCRA): https://learn.microsoft.com/security/zero-trust/microsoft-reference-architecture
- MCSB v2 Identity management (IM): https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-identity-management
- MCSB v2 Privileged access (PA): https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-privileged-access
- https://learn.microsoft.com/entra/identity/conditional-access/concept-conditional-access-report-only
- https://learn.microsoft.com/entra/identity/conditional-access/policy-block-example
- https://learn.microsoft.com/entra/identity/conditional-access/policy-admin-phish-resistant-mfa
- https://learn.microsoft.com/entra/identity/conditional-access/policy-block-legacy-authentication
- https://learn.microsoft.com/entra/identity/authentication/concept-authentication-strengths
- https://learn.microsoft.com/entra/identity/conditional-access/policy-all-users-mfa-strength
- https://learn.microsoft.com/entra/identity/conditional-access/concept-conditional-access-cloud-apps
- https://learn.microsoft.com/entra/identity/role-based-access-control/security-emergency-access
