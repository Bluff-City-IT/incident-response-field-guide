# Supply chain compromise

**Indicators.** Supplier alert, unexpected package provenance or a build differing from a trusted release.

## Immediate priorities

Verify the advisory through an independent supplier channel. Inventory exact versions and distinguish downloaded, installed and executed copies.

**COLLECT · Evidence.** Package digest, signature details, build and distribution records, release time and recipient inventory.

**CAUTION · Avoid.** Installing an emergency replacement from the suspect channel or assuming a valid signature proves safety.

**HIGH IMPACT · Containment.** Pause distribution of the affected artifact. Restrict systems showing misuse and protect build identities. Consider service and security effects of rolling back.

**ESCALATE · Call for help.** Compromised signing, production builds, downstream recipients or privileged execution require vendor and responder coordination.

**Recovery.** Rebuild from independently validated inputs. Rotate potentially exposed build and runtime secrets. Pilot an approved replacement and reconcile every recipient.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [MITRE ATT&CK T1195](https://attack.mitre.org/techniques/T1195/) · [CISA federal playbooks](https://www.cisa.gov/sites/default/files/publications/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C_1.pdf). [Scope and dates](../references/authoritative-sources.md)
