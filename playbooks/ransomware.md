# Active ransomware

**Indicators.** Files change rapidly, users report unreadable shares or a ransom note appears. A note alone cannot establish current spread.

## Immediate priorities

Protect people. Identify the active writer from a trusted file server if immediately visible. Stop ongoing writes without waiting to collect.

**COLLECT · Evidence.** A sample filename and times, affected share, active file sessions, note in place, backup changes and endpoint alert.

**CAUTION · Avoid.** Opening the note’s links, deleting files, attaching backups or assuming network isolation stops local encryption.

**HIGH IMPACT · Containment.** Isolate affected clients. If the writer is unknown, the storage owner can restrict affected writes or the segment. Expect outages. Check local and remote changes. Last-resort power loss sacrifices RAM and needs a safety decision.

**ESCALATE · Call for help.** Call incident leadership, storage and external responders now. Notify privacy and insurance about possible data theft.

**Recovery.** Rebuild affected hosts, validate earlier backups offline and reconcile missing work. Test a small share before broader access.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [CISA and partners, #StopRansomware](https://www.cisa.gov/sites/default/files/2023-10/StopRansomware-Guide-508C-v3_1.pdf) · [Joint guide on IC3](https://www.ic3.gov/CSA/2023/230523.pdf) · [MITRE ATT&CK T1490](https://attack.mitre.org/techniques/T1490/). [Scope and dates](../references/authoritative-sources.md)
