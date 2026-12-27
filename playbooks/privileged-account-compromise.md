# Privileged account compromise

**Indicators.** Unexpected role assignments, policy edits or privileged sessions outside an approved change.

## Immediate priorities

Call the incident and identity leads. Confirm an independently secured administrator can still operate.

**COLLECT · Evidence.** Role history, session and token events, newly issued credentials, affected control planes and audit gaps.

**CAUTION · Avoid.** Signing in from the affected machine or disabling the sole recovery administrator without an alternative.

**HIGH IMPACT · Containment.** Limit the active principal or route immediately through trusted controls. Revoke sessions and restrict elevation. Coordinate dependent service rotations to avoid locking out responders.

**ESCALATE · Call for help.** Treat credible privileged misuse as urgent. Involve domain, cloud and backup owners as applicable.

**Recovery.** Review every action and new trust relationship. Re-establish clean administration before dependent credential rotation and service tests.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [Microsoft Entra emergency revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) · [Microsoft forest recovery guide](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide) · [CISA federal playbooks](https://www.cisa.gov/sites/default/files/publications/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C_1.pdf). [Scope and dates](../references/authoritative-sources.md)
