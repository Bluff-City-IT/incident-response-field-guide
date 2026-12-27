# Suspicious persistence

**Indicators.** An unexplained service, task or login grant reappears after an authorized change.

## Immediate priorities

Compare with approved deployment history and identify which identity owns the change.

**COLLECT · Evidence.** Task definition, service configuration, timestamps, signer or package source, creation event and parent management job.

**CAUTION · Avoid.** Running an unknown file to identify it or repeatedly deleting an item that returns.

**HIGH IMPACT · Containment.** Isolate the affected host or restrict the responsible identity. Pause central deployment only with its owner. Check other recipients before resuming.

**ESCALATE · Call for help.** System privileges, policy-driven reappearance or cross-host matches require specialist review.

**Recovery.** Correct the source of redeployment. Rebuild when trust is unclear. Verify the next normal schedule or login in isolation.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [MITRE ATT&CK TA0003](https://attack.mitre.org/tactics/TA0003/) · [Joint event logging guidance](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection). [Scope and dates](../references/authoritative-sources.md)
