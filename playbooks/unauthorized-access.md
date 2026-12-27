# Unauthorized remote access

**Indicators.** An unfamiliar support connection, VPN session or remote console outside a maintenance window.

## Immediate priorities

Verify the operator and change ticket by callback. Establish a separate recovery path before interrupting support.

**COLLECT · Evidence.** VPN lease, connection times, assigned address, authentication, remote tool history and gateway configuration.

**CAUTION · Avoid.** Using the open session to confront someone or removing a legitimate management agent on suspicion.

**HIGH IMPACT · Containment.** End confirmed unauthorized sessions, block the specific access route and revoke affected credentials. Validate other gateways and avoid stranding remote sites.

**ESCALATE · Call for help.** Privileged interaction, access to safety systems or persistent re-entry needs immediate specialist help.

**Recovery.** Reauthorize support paths, repair the entry mechanism and confirm only approved devices and operators can reconnect.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [MITRE ATT&CK T1133](https://attack.mitre.org/techniques/T1133/) · [Microsoft Entra emergency revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access). [Scope and dates](../references/authoritative-sources.md)
