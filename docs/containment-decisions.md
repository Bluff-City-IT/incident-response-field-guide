# Containment decisions

**ESCALATE** Protect people and essential operations first. Call the appropriate owner for clinical, industrial, shared or safety systems. When delay could allow preventable loss, use the safest authorized restriction immediately. If uncertain, escalate while limiting exposure.

## 1. Host or network

[Decision tree and text](../decision-trees/network.md) · [Graphic](../decision-trees/network.svg)

- **HIGH IMPACT** Active encryption, spread or unauthorized transfer? Isolate the affected workstation or block the confirmed flow. For a server, consider restricting the writer, share or route before disconnecting the host. If spread outpaces host isolation, the network owner may need to separate a segment. Check dependencies, safety and independent management access. Loss of network can end remote evidence collection.
- **CAUTION** Network isolation may leave local destruction running. If less destructive options cannot prevent continuing harm, have the authorized safety and service leads weigh emergency shutdown against RAM loss, corruption and outage. Verify the result. Preserve the time and reason.
- **COLLECT** No active loss and scope unclear? Check a second source and coordinate related controls privately. Record who will decide and when. Avoid tipping off an observer during preparation. Stop waiting if harm develops. A broad block on a shared provider can interrupt legitimate work.

## 2. Account or application

[Decision tree and text](../decision-trees/identity.md) · [Graphic](../decision-trees/identity.svg)

- **HIGH IMPACT** From clean administration, restrict the affected account, privilege or application. Verify a separate recovery route where possible. For ongoing abuse, restrict upstream even while arranging recovery. Preserve the principal and history instead of deleting the account.
- **CAUTION** Terminate affected sessions and revoke refresh access. Existing access tokens and application sessions may survive. Coordinate local, cloud and service credential changes after controlling the entry point. Check mail rules, app grants, recovery methods and device registrations. Recheck rejected and successful activity from an independent log.

## 3. Backup or restoration

[Decision tree and text](../decision-trees/recovery.md) · [Graphic](../decision-trees/recovery.svg)

- **HIGH IMPACT** If management trust is uncertain, protect separate copies and restrict deletion through a clean control plane. Do not attach the last good copy. Document missed backups if replication is paused to stop damage.
- **ESCALATE** Containment limits current harm. Eradication removes the cause and remaining access. [Recovery](recovery.md) validates a clean service before staged return. A successful test alone is insufficient.

[Log the decision](../templates/decisions.md) · [Sources including RANSOM, REVOKE, BACKUP and FED](../references/authoritative-sources.md)
