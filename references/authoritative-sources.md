# Guidance register

Reviewed 2026-12-27. This access date applies to every row. Dates indicate publication unless marked. Living and rolling pages have no stable original date established in this review. Check revisions and product versions before use.

| Source | Published or revised | Decision supported |
| --- | --- | --- |
| [NIST · NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | 2025-04 | Governance, response, recovery and lessons learned. Supersedes Rev. 2. |
| [FED · CISA federal playbooks](https://www.cisa.gov/sites/default/files/publications/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C_1.pdf) | 2021-11 | Scoping, coordinated containment and handoff. Federal reporting rules have a narrower audience. |
| [RANSOM · CISA and partners, #StopRansomware](https://www.cisa.gov/sites/default/files/2023-10/StopRansomware-Guide-508C-v3_1.pdf) | 2023-10 file | Isolation, out-of-band response, backup protection and staged recovery. See response checklist. |
| [POWER · Joint guide on IC3](https://www.ic3.gov/CSA/2023/230523.pdf) | 2023-05 | Checklist p. 20. Power loss sacrifices volatile artifacts. Reference for last-resort shutdown. |
| [FORENSICS · NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) | 2006-08 | Evidence handling, order of collection and analysis copies. For principles only. Use current tools and hashes. |
| [RAM · SANS digital evidence collection](https://www.sans.org/blog/best-practices-in-digital-evidence-collection) | 2009-09-12 | Why volatile evidence matters. Treat specific tooling as historical. |
| [PLAN · ACSC practitioner guidance](https://www.cyber.gov.au/publication/cyber-security-incident-response-planning-practitioner-guidance) | 2024-12 edition | Roles, plans, communications, contacts and exercises. |
| [LOG · Joint event logging guidance](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection) | 2024-08 | Time consistency, central storage, priority sources and integrity. |
| [KEV · CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Rolling | Prioritize exposed, affected versions with known exploitation. A listing cannot establish access to a specific installation. |
| [BEC · FBI IC3 business email compromise](https://www.ic3.gov/CrimeInfo/BEC) | Undated | Prompt recall request to originating institution and US reporting. |
| [MAIL · Microsoft 365 compromised mailbox](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account) | Updated 2026-12-05 | Block access, investigate rules, forwarding, grants and authentication changes. |
| [REVOKE · Microsoft Entra emergency revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) | Updated 2026-06-19 | Access and refresh token limits, hybrid identities, app-owned sessions. |
| [APP · Microsoft consent investigations](https://learn.microsoft.com/en-us/security/operations/incident-response-playbook-app-consent) | Updated 2026-11-15 | Identify unauthorized grants and affected principals. |
| [RETENTION · Microsoft Entra data retention](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention) | Updated 2026-03-25 | Report and license dependent retention. Expired history cannot be backfilled by an upgrade. |
| [AUDIT · Microsoft Purview audit export](https://learn.microsoft.com/en-us/purview/audit-log-export-records) | Updated 2026-12-08 | Search scope, permissions and export caveats. |
| [AD · Microsoft forest recovery guide](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide) | Updated 2026-02-16 | Domain controller recovery planning and specialized procedures. |
| [WIN · Microsoft wevtutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil) | Updated 2026-05-15 | Event channel export. Use epl only for this task. |
| [LINUX · systemd journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) | Rolling | Time filters, journal access and export format. Check the installed manual. |
| [SHA · GNU sha256sum manual](https://man7.org/linux/man-pages/man1/sha256sum.1%40%40coreutils.html) | Versioned manual | Compute and compare SHA-256 on Linux. |
| [PS · Microsoft Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash) | Updated 2025-03-24 | PowerShell stream hashing and SHA-256. |
| [CLOUD · AWS CloudTrail event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) | Living | Regional management events, limitations and time window. |
| [INSIDER · CISA insider threat mitigation](https://www.cisa.gov/sites/default/files/2022-11/Insider%20Threat%20Mitigation%20Guide_Final_508.pdf) | 2020-11 | Multidisciplinary assessment. Avoid individual attribution from one signal. |
| [SUPPLY · MITRE ATT&CK T1195](https://attack.mitre.org/techniques/T1195/) | 2018-04-18 | Supplier and build channel exposure. |
| [PERSIST · MITRE ATT&CK TA0003](https://attack.mitre.org/tactics/TA0003/) | 2018-10-17 | Durable access can survive a restart. |
| [BACKUP · MITRE ATT&CK T1490](https://attack.mitre.org/techniques/T1490/) | Living | Recovery infrastructure as a distinct target. |
| [EGRESS · MITRE ATT&CK T1567](https://attack.mitre.org/techniques/T1567/) | 2020-03-09 | Abuse of ordinary web services. Traffic alone cannot prove contents. |
| [REMOTE · MITRE ATT&CK T1133](https://attack.mitre.org/techniques/T1133/) | 2017-05-31 | Remote service access and monitoring leads. |

The time boxes, decision branches, priorities and templates are editorial aids. NIST gives a risk framework. CISA gives operational sequences for specific settings. ATT&CK helps classify observations, without establishing a diagnosis. Local safety plans, lawful authority and current platform guidance govern. Urgent safety or active loss overrides the normal volatile-first collection order.

[Disclosure sources and selection limits](2026-nov-dec-incident-timeline.md)
