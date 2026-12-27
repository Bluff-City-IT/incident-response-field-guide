# Small exports and hash records

**COLLECT** Only act within authority. Start with the [preservation plan](../docs/evidence-preservation.md). Use a trusted console or prepared workstation, a separate local encrypted volume with restricted access, and a clean case directory outside any repository or sync service. Record what you did. A host can lie about its own state.

## Before an incident

1. Follow [Check your download](../VERIFY.md) and obtain the [versioned release](https://github.com/Bluff-City-IT/incident-response-field-guide/releases) on a trusted machine. Confirm the exact owner and tag through a separately trusted record. Compare each file with the release SHA256SUMS using Get-FileHash or sha256sum. A checksum downloaded alongside a file detects corruption but cannot authenticate a compromised source. If trust is uncertain, stop.
2. Read both short scripts. Run the synthetic test on the matching platform. Record the approved version, file digests, review date and owner separately. Store a verified offline copy with the PDF and a printed contact list. Recheck after updates.
3. Prepare a restricted local destination, case IDs, capacity and a handoff process. Linux directories should be owner-only. On Windows, check inherited access control before use. Test restoration of an encrypted sample. Do not install tools or relax execution policy during response.

## Native exports when safe

**CAUTION** Use existing authorized access. Each login and command can create events, change caches and access times, and trigger security tools. Reads and exports may increase disk load. Use a fresh filename, note source clock and offsets, and record failures. Do not use external storage that could bridge an infected machine to clean equipment.

- **Windows.** In Event Viewer select a channel and Save All Events As EVTX without clearing it. Alternatively, with read rights on System and a new local protected destination, use `wevtutil epl System "E:\Case01\System.evtx" /ow:false`. Repeat only for relevant channels. Security may require additional rights. Check size and first and last records on a trusted copy. Avoid logging in as an administrator just to gain access.
- **Linux with systemd.** From Bash with journal read rights, substitute an authorized UTC window and new protected path. Run `(umask 077 && set -C && journalctl --utc --since "2026-01-10 13:00:00 UTC" --until "2026-01-10 15:00:00 UTC" --output=export --no-pager > /mnt/case01/window.export)`. This exports entries visible to you. Check exit status, warnings, range and size. Preserve incomplete results as partial. For non-journal systems ask for rotated logs and upstream copies.
- **Identity and applications.** Use existing read-only export functions. Preserve the original download, query boundaries, tenant or account, region, page limits, retrieval time and missing intervals. Audit ingestion can lag. Recheck with the owner. Do not send data here.

## Hash one closed copy

These two helpers create a small evidence manifest for **one regular file**. Use an ordinary account with read access to the stable copy and permission to create a new record. No remediation, network calls or automatic uploads. They read the primary data stream once, may update access times, and write a new record. Cost scales with file size. No directory traversal or capture of permissions, streams, memory, disk layout or content beyond that file.

Never use live files, untrusted directories, links or junctions, network or cloud-backed paths, devices, volatile media or suspect consoles. Verify the full path yourself. Metadata checks cannot prevent races or hostile modification. If formal acquisition is required, stop and call an examiner.

**GNU/Linux** with Bash, GNU coreutils and a pre-created restricted directory.

```bash
bash toolkit/linux/hash-copy.sh E-01 /mnt/case01/window.export /mnt/case01/E-01.tsv
```

**Windows** with supported PowerShell 7.2 or later and built-in Get-FileHash. Use an approved execution policy and a restricted NTFS directory.

```powershell
pwsh -NoProfile -File .\toolkit\windows\Get-CopyDigest.ps1 E-02 E:\Case01\System.evtx E:\Case01\E-02.tsv
```

Accept only exit 0 and two tab-separated lines. START records UTC time and ID. The final row contains UTC time, OK, ID, bytes, SHA256 and lowercase digest. Neither stores a source path. Map the ID to source in the [inventory](../templates/evidence.md). Verify the digest on receipt and protect the record separately.

Nonzero, missing OK or a partial record means **unverified**. Keep stderr private, record time, step and failure in the timeline and retry only when safe with a new name. Failures before a record can open go to stderr. Interruptions can leave only START or no file. Stop on mismatch or unexpected load.

## Tests

In a disposable clean checkout use Python 3.10 or newer to run `python3 toolkit/tests/validate.py` and `python3 toolkit/tests/samples.py` (use `python` on Windows). Tests require no access to real evidence. The OS selects its native helper. [Test scope and limitations](../VALIDATION.md) · [Command references](../references/authoritative-sources.md)
