"""Exercise navigation and check key cautions in disposable synthetic tabletop cases."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil

scenarios = [
    ("share changes", "ransomware", ["active writer", "local", "outages"], "decisions"),
    ("diverted invoice", "business-email-compromise", ["bank", "recall", "independently"], "initial"),
    ("persistent grant", "entra-id", ["app-issued sessions", "administrator"], "technical"),
    ("missing recovery points", "backup-compromise", ["offline media", "storage-side"], "executive"),
]
root = Path(__file__).resolve().parents[2]
with TemporaryDirectory() as directory:
    work = Path(directory)
    for folder in ("playbooks","templates","docs"):
        shutil.copytree(root/folder, work/folder)
    for case,slug,signals,form in scenarios:
        path = "playbooks/"+slug+".md"
        assert path in (root/"README.md").read_text(encoding="utf8")
        guide = (work/path).read_text(encoding="utf8")
        assert all(word in guide.lower() for word in signals)
        assert guide.index("Immediate priorities") < guide.index("COLLECT")
        assert "../docs/recovery.md" in guide and (work/"docs/recovery.md").exists()
        original = work/"templates"/(form+".md")
        answer = original.read_text(encoding="utf8").split("## Fictional")[0].replace("Case __________", "Case TEST")
        assert "Case TEST" in answer
        (work/(form+".md")).write_text(answer+"\nSimulation only - "+case, encoding="utf8")
        print("Synthetic walkthrough:",case)
