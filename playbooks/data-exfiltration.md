# Suspected data theft

**Indicators.** Unexplained outbound volume, large exports or unexpected public sharing. Volume alone may reflect a backup.

## Immediate priorities

Identify the source, destination, time window and owner. Stop a credible unauthorized transfer in progress.

**COLLECT · Evidence.** Flow totals, proxy and DNS records, object access, export jobs, sharing changes and data classification. Separate observed bytes from assumed content.

**CAUTION · Avoid.** Declaring a record count from traffic volume or copying sensitive content to personal storage.

**HIGH IMPACT · Containment.** Revoke the specific share, session or job or block the confirmed destination. Shared cloud addresses may support essential traffic. Check alternate routes.

**ESCALATE · Call for help.** Contact privacy and counsel early if protected information may be involved. Get help if the path or scope is unclear.

**Recovery.** Validate sharing permissions, remove unauthorized access and monitor recurring exports. Document known access separately from confirmed transfer.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [MITRE ATT&CK T1567](https://attack.mitre.org/techniques/T1567/) · [AWS CloudTrail event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) · [Joint event logging guidance](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection). [Scope and dates](../references/authoritative-sources.md)
