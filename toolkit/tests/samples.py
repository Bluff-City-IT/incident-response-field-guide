"""Use a temporary, synthetic three-byte input. No incident data or network."""
import hashlib
import os
import stat
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
win = os.name == "nt"
cmd = (["pwsh", "-NoProfile", "-NonInteractive", "-File", str(root/"windows/Get-CopyDigest.ps1")]
       if win else ["/bin/bash", str(root/"linux/hash-copy.sh")])

with tempfile.TemporaryDirectory() as folder:
    base = Path(folder).resolve()
    src = base/"test copy.bin"
    src.write_bytes(b"abc")
    record = base/"new.tsv"

    def run(item, output, ok, label="E-01"):
        r = subprocess.run(cmd+[label, str(item), str(output)], cwd=base,
                           capture_output=True, text=True, timeout=25)
        assert (r.returncode == 0) == ok, (r.returncode, r.stderr)
        if not ok:
            assert "FAILED" in r.stderr, r.stderr

    run(src, record, True)
    lines = record.read_text().splitlines()
    assert len(lines) == 2 and lines[0].endswith("\tSTART\tE-01")
    assert lines[1].split("\t")[1:] == ["OK", "E-01", "3", "SHA256", hashlib.sha256(b"abc").hexdigest()]
    run(src, record, False)
    assert record.read_text().splitlines() == lines
    run(src, src, False)
    missing = base/"absent"
    run(missing, base/"bad1", False)
    run(base, base/"bad2", False)
    run(src, base/"bad3", False, "=unsafe")
    run(src, missing/"bad4", False)
    if not win:
        assert stat.S_IMODE(record.stat().st_mode) == 0o600
        link = base/"alias"
        link.symlink_to(src)
        run(link, base/"bad5", False)
        run(src, link, False)
    assert src.read_bytes() == b"abc" and not list(base.glob("bad*"))
    print("Passed synthetic digest, no overwrite, input integrity and failure paths", os.name)
