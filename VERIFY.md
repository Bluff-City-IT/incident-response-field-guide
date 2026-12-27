# Check your download

If you are responding now, use the [first actions](START-HERE.md) directly. No download, account or script is needed.

## Without the command line

1. Check that the address starts with **github.com/Bluff-City-IT/incident-response-field-guide** and that the owner and project names match exactly. Navigate from the [project](https://github.com/Bluff-City-IT/incident-response-field-guide) if you received an attachment.
2. Choose [Releases](https://github.com/Bluff-City-IT/incident-response-field-guide/releases) and look for **Immutable** on the release you want. Use v0.1.1 or a newer locked release. GitHub locks the tag and assets after publication. The earlier v0.1.0 predates this protection.
3. Under **Assets**, choose **first-15-minutes.pdf** for one page, **field-guide.pdf** for the full guide, or the named **incident-response-field-guide** ZIP for the editable materials. The two automatic “Source code” archives are separate. You do not need to run anything.
4. To check an existing local copy, use an approved file verification utility to compare its entire SHA-256 value with the matching filename in **SHA256SUMS** from the locked release. If a name, digest or publisher differs, stop. Keep any case evidence private. Use [Security](SECURITY.md) for a suspected distribution problem.

## Verify a file against GitHub’s signed release record

On a trusted machine with a current authenticated [GitHub CLI](https://cli.github.com/manual/gh_release_verify-asset), run these from the download directory. Substitute the matching version and filename for other releases or assets.

```sh
gh release verify v0.1.1 --repo Bluff-City-IT/incident-response-field-guide
gh release verify-asset v0.1.1 first-15-minutes.pdf --repo Bluff-City-IT/incident-response-field-guide
```

Check the owner, tag, filename and successful result. [GitHub documentation](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/verify-release-integrity) explains the signed record. [Release checks](https://github.com/Bluff-City-IT/incident-response-field-guide/actions/workflows/verify-release.yml) test the attached assets without running them.

**FILES.sha256** lists the files inside the project ZIP. First verify the ZIP and the manifest themselves. Extract to a fresh folder and compare the contents there. Keep the approved version and digests separately for offline use.

This check ties bytes to a release. GitHub does not evaluate incident decisions or guarantee software safety. Read the [limitations](DISCLAIMER.md), review code and test with invented data before use.
