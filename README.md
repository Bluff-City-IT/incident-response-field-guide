# Incident Response Field Guide

**Is anyone in danger?** Follow your emergency procedure now. Involve the safety or clinical lead before interrupting critical equipment.

**Is harm continuing?** Stop the loss within your authority. For an ordinary workstation spreading damage, disconnect wired and wireless networking if safe. Keep power on when safe and check whether local damage continues. For a suspicious transfer, call the bank immediately on a known number. [Containment decisions](docs/containment-decisions.md)

**Call the duty lead on a trusted phone.** Use a clean device. Record the time and zone, what you saw and what you changed. If you are alone, start on paper.

**Pause before rebooting, deleting files, clearing logs, resetting everyone or reconnecting.** These can destroy evidence or reopen access. Never let collection delay urgent containment.

[First 15 minutes](START-HERE.md) · [Print one page](quick-reference/first-15-minutes.pdf) · [Mistakes to avoid](docs/critical-mistakes.md) · [Who to call](docs/escalation.md) · [Offline field guide](quick-reference/field-guide.pdf) · [Check a download](VERIFY.md)

## What are you seeing?

| Signal | Go directly to |
| --- | --- |
| Files changing or backups failing | [Encryption now](playbooks/ransomware.md) · [Warning signs](playbooks/ransomware-staging.md) · [Backup console](playbooks/backup-compromise.md) |
| Unexpected sign-in or admin change | [User](playbooks/account-compromise.md) · [Administrator](playbooks/privileged-account-compromise.md) · [Domain](playbooks/active-directory.md) · [Entra ID](playbooks/entra-id.md) |
| Fraud or unusual transfers | [Email and payments](playbooks/business-email-compromise.md) · [Data leaving](playbooks/data-exfiltration.md) · [Possible insider](playbooks/insider-threats.md) |
| Unfamiliar connection, process or job | [Remote access](playbooks/unauthorized-access.md) · [Persistence](playbooks/suspicious-persistence.md) · [Web application](playbooks/internet-facing-applications.md) |
| Suspicious update or host changes | [Software supplier](playbooks/supply-chain-compromise.md) · [Hypervisor](playbooks/virtualization-compromise.md) |

## Keep a record

[Start a case or hand off](templates/README.md) · [Evidence by source](docs/evidence-preservation.md) · [Native exports and hashing](toolkit/README.md) · [Safe return to service](docs/recovery.md)

**COLLECT** observes or copies with side effects. **CAUTION** requires a judgment call. **HIGH IMPACT** can interrupt service or destroy evidence. **ESCALATE** brings in authority or specialist help.

No central monitoring or specialist software is required to start. Use your approved plan and get help early. [Prepare before a call](docs/minimum-viable-readiness.md) · [Guidance sources](references/authoritative-sources.md) · [Limitations](DISCLAIMER.md) · [Contribute](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Licenses](LICENSE)

---

**Use within your authority.** This guide is provided as is for educational use. Actions can interrupt service or destroy evidence. Follow your safety procedures and seek qualified help when needed. [Disclaimer and limits of liability](DISCLAIMER.md)
