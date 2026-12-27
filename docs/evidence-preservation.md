# Preserve what can disappear

**COLLECT** Start with an observation and a question. “Which account changed the share at 09:12?” is enough. Confirm authority, scope, free space and a protected destination. Do not delay safety measures or urgent containment.

1. **Record first.** Note case, collector, source, local time with offset and an independent UTC reading. Preserve the original timestamp, then add UTC separately. For example, 09:12 at UTC−05:00 is 14:12Z. Record clock skew without correcting the suspect clock. Note uncertainty around daylight saving.
2. **Prioritize by loss.** Memory, connections, running tasks and sessions can disappear in seconds. Use existing trusted views first. In parallel preserve short-lived upstream logs, cloud records and rotating buffers. A log about to roll over may be the best first target. Then preserve durable files and archives.
3. **Limit changes.** A login creates records. A command consumes memory. Copying can change access times or trigger scanning. Note tool version, operator, commands, time range, filters, errors, lost access and collection effects. Avoid broad scans. Stop if unsafe, unstable or outside scope.

## Where to look

| Source | Preserve when available | Gaps and alternatives |
| --- | --- | --- |
| RAM and live state | Record clock offset, active sessions, users, process IDs and parents, services and open connections from approved existing views. Stop before invasive capture. | Use gateway sessions, identity events and prior endpoint alerts. Power loss ends live state. A trusted responder decides on memory capture. |
| Windows | Export Security, System and Application as EVTX if authorized. Include relevant operational channels, log sizes and earliest event. Record missing auditing. | Check event forwarding, domain controllers and endpoint history. Clearing or busy channels can lose older entries. |
| Linux | Save journal records and boot identifiers or rotated system, auth.log or secure files where configured. Keep file ownership and timestamps. | Check remote syslog, bastion and service logs. A volatile journal may disappear after boot. |
| Directory and accounts | Preserve domain controller authentication, group membership, policy changes and object identifiers. Compare across controllers. | Use directory change records, backups and application sign-ins. Deletion can remove mappings and settings while audit records may persist. |
| Entra ID and Microsoft 365 | Export interactive and noninteractive sign-ins, service principals, directory audit, app consents, message trace, mail audit, forwarding and rule changes as available. | Request provider preservation. Check recipient headers and endpoint history. Licensing, export limits, ingestion delay and retention vary. |
| Firewall, VPN, DNS and DHCP | Correlate source and translated addresses, ports, lease interval, assigned user, query time and bytes. Map tunnels to sessions. | Check router buffers, resolver, ISP or provider records within authority. Shared IP addresses alone cannot identify a person. |
| Virtualization and storage | Save management tasks, console access, image changes, disk attachments, snapshots, host events and storage audit before rotation. | Use external management, network and storage records. Snapshots can change performance and consume datastore space. |
| Cloud and applications | Export account, region, principal, request IDs, control and data access events where enabled. Preserve web, proxy and deployment logs. | Use billing, object versions and provider support. For AWS, CloudTrail event history covers regional management events for 90 days. It does not cover object reads. |
| Endpoint and backup platforms | Save detection details, quarantine actions, exclusions, agent gaps, backup job, restore, deletion, retention and administrator history. | Compare notification mail, storage versioning, immutable copies and external monitoring. Cleanup can erase original paths. |
| Suspicious files | Record full path, size, owner, permissions, file times, original location and source alert. Isolate an approved copy without executing or previewing it. | Use quarantine reports or a prior backup. Reading may change access times or trigger security tools. Escalate deleted files and disk imaging. |

## After export

- **COLLECT** Assign an evidence ID. Record exact origin, acquisition method, raw times, bytes and SHA-256 for each closed export. Compare again at receipt. If different, preserve both, record the mismatch and investigate. A hash covers the bytes read, not the truth of a compromised source or uncollected metadata.
- **CAUTION** Keep originals read-only where possible in approved encrypted, access-logged storage separated from the affected environment. Restrict access, store a protected manifest separately and analyze a verified working copy. Record every handoff, purpose, parties, time, signature or acknowledgment and new location. Follow legal holds and agreed retention.
- **ESCALATE** An admin export is partial. Seek a qualified examiner for RAM, disk images, privileged systems, contested evidence or legal proceedings. Capture software can require drivers and privileged access. A snapshot is not a forensic image. Never upload artifacts to public scanners, chat or issue trackers.

[Small exports and hashing](../toolkit/README.md) · [Inventory](../templates/evidence.md) · [Custody](../templates/custody.md) · [Source register including FORENSICS, LOG, RAM, RETENTION and CLOUD](../references/authoritative-sources.md)
