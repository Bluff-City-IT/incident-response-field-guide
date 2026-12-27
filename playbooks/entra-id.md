# Microsoft Entra ID compromise

**Indicators.** Unexpected tenant role, app consent, authentication method, federation or access policy changes.

## Immediate priorities

Verify an independent emergency administrator and assess both human and application access.

**COLLECT · Evidence.** Export directory audit, sign-ins including service principals, grant IDs, policy changes and hybrid sync events before expiry.

**CAUTION · Avoid.** Assuming a user password reset stops an application or guarantees immediate token expiry.

**HIGH IMPACT · Containment.** Restrict the affected identity and revoke refresh sessions. Have the app owner contain malicious grants, credentials and app-issued sessions. Verify source-of-authority sync before changes.

**ESCALATE · Call for help.** Tenant-wide consent, federation, emergency account or sync compromise needs identity specialists and provider help.

**Recovery.** Reconcile roles, app owners, credentials, methods and policies with a trusted baseline. Confirm blocked access across apps and check for re-grants.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [Microsoft Entra emergency revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) · [Microsoft consent investigations](https://learn.microsoft.com/en-us/security/operations/incident-response-playbook-app-consent) · [Microsoft Entra data retention](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention). [Scope and dates](../references/authoritative-sources.md)
