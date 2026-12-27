# Validation and limitations

**0.1.1 · 27 December 2026** | Review edition. This is an editorial review and a set of synthetic checks. No independent forensic certification, legal opinion or production exercise is implied.

## Walkthroughs

| Scenario | Decision checked | Failure to guard against |
| --- | --- | --- |
| One administrator, share changing, no central logs | First page → active ransomware → storage owner restricts the writer and checks local damage | Waiting for a memory image or assuming loss stopped when networking went down |
| Invoice diversion on an untrusted mailbox | Call the bank on a known number first, hold the transfer, independently verify the supplier | Letting the mailbox investigation consume the recall window |
| Tenant grant survives password reset | Check app principal, grants and app sessions from clean access | Losing the last administrator or assuming all sessions ended |
| Recovery console shows deletions | Separate copy stays isolated until independent management and a test restore exist | Reconnecting the only backup to an untrusted console |

**New administrator.** Checked direct links to every scenario, paper fallback and a concise handoff. Use trusted sources if local logs are missing.

**Responder.** Reviewed collection side effects, changing files, session persistence, safety exceptions and the separation of containment from recovery. Get qualified review for forensic acquisition, domain recovery, cloud revocation and safety-sensitive decisions.

**Director.** Checked control authority, continuity, insurance, notification ownership and return criteria. Have local counsel and safety leads review regulated uses and obligations. Run a tabletop with your service owners before adoption.

## Reproduce the checks

Run `python3 toolkit/tests/walkthroughs.py` for the four synthetic navigation checks. See [toolkit tests](toolkit/README.md#tests) and [workflow](.github/workflows/check.yml). Use a disposable checkout with invented inputs. The Bash and PowerShell tests cover a known digest, rejected paths, input preservation and refusal to overwrite. Linux also checks private mode and links. Unstable files, tampered directories, live log export, production identity, memory capture and actual restores remain outside the tests.

Review the [workflow results](https://github.com/Bluff-City-IT/incident-response-field-guide/actions) for the exact commit. Built-in checks catch common Markdown and link errors, suspicious key patterns, extra file types and unreviewed action references. No package manager is required by the helpers. Review any new command, runtime dependency and workflow pin manually. Online checks flag blocked, throttled and unreachable sources for review and fail on missing pages. Four CISA addresses returned HTTP 403 during initial direct checking. The insider guide later returned 404 in hosted checks and now links to the verified Government Publishing Office copy. Indexed official documents and the IC3 copy were consulted. Verify their current editions before operational reliance.

See [download verification](VERIFY.md) for GitHub release attestations and checksums. GitHub signs the release record. No personal signing key is used. Avoid unverified third-party binaries. Report unsafe instructions through [private disclosure](SECURITY.md).
