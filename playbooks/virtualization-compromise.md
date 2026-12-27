# Virtualization infrastructure compromise

**Indicators.** Unexpected console use, disk attachments, guest shutdowns, host tasks or datastore changes.

## Immediate priorities

Call platform and storage owners. Map guests to hosts, shared storage and management dependencies from independent records.

**COLLECT · Evidence.** Management tasks, host authentication, API audit, console events, storage changes, cluster health and affected guest times.

**CAUTION · Avoid.** Power cycling the cluster, mass snapshots, blind migration or cutting storage and quorum links.

**HIGH IMPACT · Containment.** Restrict suspect management sessions and interfaces while protecting cluster heartbeat, storage and emergency access. Check for guest impact separately.

**ESCALATE · Call for help.** Host privilege, shared storage exposure or uncertain cluster stability needs vendor and specialist assistance immediately.

**Recovery.** Re-establish trusted hosts and management before returning guests. Verify isolation, storage integrity, credentials and a staged guest restore.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [CISA federal playbooks](https://www.cisa.gov/sites/default/files/publications/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C_1.pdf) · [MITRE ATT&CK T1490](https://attack.mitre.org/techniques/T1490/) · [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final). [Scope and dates](../references/authoritative-sources.md)
