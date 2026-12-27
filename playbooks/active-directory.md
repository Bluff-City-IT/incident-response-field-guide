# Active Directory compromise

**Indicators.** Unapproved domain-wide policy, replication privileges, controller changes or administrator creation.

## Immediate priorities

Treat domain trust as uncertain. Establish independent communications and involve a forest recovery specialist.

**COLLECT · Evidence.** Controller Security and Directory Service logs, replication history, policy versions, privileged group changes and backup dates.

**CAUTION · Avoid.** Resetting domain trust secrets ad hoc, booting a copied controller on production or disconnecting every controller at once.

**HIGH IMPACT · Containment.** Constrain abusive accounts and management paths from trusted infrastructure. Check DNS, authentication and replication dependencies before isolating a controller.

**ESCALATE · Call for help.** Credible controller or forest privilege compromise needs specialist recovery planning immediately.

**Recovery.** Assess whether forest recovery is required. Validate trusted backups and recovery sequencing in isolation. Verify replication, policy, DNS and application authentication.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [Microsoft forest recovery guide](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide) · [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final). [Scope and dates](../references/authoritative-sources.md)
