# Internet-facing application compromise

**Indicators.** Unapproved deployment, changed files or web requests correlated with unexpected server activity.

## Immediate priorities

Identify affected versions and nodes. Ask operations to prepare a clean fallback and protect logs outside the host.

**COLLECT · Evidence.** Load balancer and application requests, deployment IDs, file metadata, cloud audit, database access and service identities.

**CAUTION · Avoid.** Deleting a suspicious file, testing an exploit, trusting the server’s own output alone or assuming a patch removes existing access.

**HIGH IMPACT · Containment.** Drain suspect nodes or restrict the affected route. Check direct origin access. Preserve instances before automatic replacement if safe. Balance capacity against continuing harm.

**ESCALATE · Call for help.** Execution, secret exposure, customer data access or no trusted fallback warrants responders and the provider.

**Recovery.** Deploy a verified clean build, fix the entry path and rotate exposed service secrets. Test normal requests and review access across replicas.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [CISA federal playbooks](https://www.cisa.gov/sites/default/files/publications/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C_1.pdf) · [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [AWS CloudTrail event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html). [Scope and dates](../references/authoritative-sources.md)
