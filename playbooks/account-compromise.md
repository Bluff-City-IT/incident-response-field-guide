# User account compromise

**Indicators.** A user rejects a sign-in, reports an unexpected prompt or finds unfamiliar sent mail.

## Immediate priorities

Verify the person by independent callback. From clean administration, check active use and the account’s access.

**COLLECT · Evidence.** Sign-in result, device, source, session times, authentication method changes, mailbox and connected apps.

**CAUTION · Avoid.** Approving a prompt, using the suspect mailbox for verification or treating location alone as proof.

**HIGH IMPACT · Containment.** For credible misuse, block sign-in and revoke sessions. Check app sessions separately. After securing the device, reset credentials and revalidate legitimate factors with the user.

**ESCALATE · Call for help.** Privilege, payment access, sensitive data or activity after revocation requires the identity lead.

**Recovery.** Remove unapproved forwarding and grants after capture. Re-enable only after identity checks and monitor the next sign-in.

[First actions](../START-HERE.md) · [Record decisions](../templates/decisions.md) · [Return to service](../docs/recovery.md)

Sources include [Microsoft Entra emergency revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access) · [Microsoft 365 compromised mailbox](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account). [Scope and dates](../references/authoritative-sources.md)
