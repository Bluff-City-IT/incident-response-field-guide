# Backup infrastructure compromise

**Indicators.** Unplanned retention changes, deleted recovery points, failed jobs or unexpected repository administrator access.

## Immediate priorities

Contact the backup owner through a clean channel. Protect independent copies and their recovery keys from the affected control plane.

**COLLECT · Evidence.** Repository audit, retention settings, immutability status, job failures, restore history and storage-side events.

**CAUTION · Avoid.** Bringing offline media online, pruning old versions or using the suspect console to validate every copy.

**HIGH IMPACT · Containment.** Restrict compromised management and delete access independently. Coordinate replication holds if damage is propagating. Record the resulting protection gap.

**ESCALATE · Call for help.** Any threatened last clean copy, compromised keys or active deletion needs disaster recovery leadership and vendor help now.

**Recovery.** Recover trusted management first. Test an isolated restore from before plausible intrusion, verify application consistency and resume protected backups with monitoring.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [MITRE ATT&CK T1490](https://attack.mitre.org/techniques/T1490/) · [CISA and partners, #StopRansomware](https://www.cisa.gov/sites/default/files/2023-10/StopRansomware-Guide-508C-v3_1.pdf). [Scope and dates](../references/authoritative-sources.md)
