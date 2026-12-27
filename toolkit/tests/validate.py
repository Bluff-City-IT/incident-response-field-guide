"""Local structural, link, dependency and sensitive-data checks. No network by default."""
import json
from pathlib import Path
import re
import sys
import urllib.request
import urllib.parse
import urllib.error
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[2]
sources = set()
found = set()
checks = 0
blocked = re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,}|AKIA[A-Z0-9]{16}|(?i:password|api_key|client_secret)\s*[:=]\s*['\"][^'\"\s]{8,}")
for f in sorted(root.rglob("*")):
    if ".git" in f.parts or "__pycache__" in f.parts:
        continue
    assert not f.is_symlink(), f
    if not f.is_file():
        continue
    assert f.suffix in {".md",".sh",".ps1",".py",".yml",".pdf",".svg",".json"} or f.name in {"LICENSE",".gitignore","SHA256SUMS"}, f
    assert f.name not in {"package.json","composer.json","Pipfile","requirements.txt"}, f
    data = f.read_bytes()
    assert not blocked.search(data), f"Review possible sensitive material in {f.name}"
    if f.suffix == ".svg":
        xml = ET.fromstring(data)
        assert xml.tag.endswith("svg") and not re.search(rb"<script|href=|onload=", data, re.I)
    if f.suffix != ".md":
        continue
    s = data.decode("utf-8")
    assert s.endswith("\n") and not re.search(r"[ \t]+$", s, re.M), f
    assert s.count("```") % 2 == 0 and "undefined" not in s, f
    assert len(re.findall("^# ",s,re.M)) == 1, f
    current = 0
    for line in s.splitlines():
        if line.startswith("| "):
            current = current or line.count("|")
            assert line.endswith("|") and line.count("|") == current, (f,line)
        else:
            current = 0
    for target in re.findall(r"\]\(([^)]+)\)",s):
        u = urllib.parse.urlsplit(target)
        if u.scheme:
            assert u.scheme == "https" and u.hostname and not u.username, target
            sources.add(target)
            continue
        p = (f.parent/u.path).resolve() if u.path else f
        assert p.is_relative_to(root) and p.is_file(), (f,target)
        if u.fragment:
            assert any(h.lower().replace(" ","-") == u.fragment for h in re.findall(r"^#+ (.+)",p.read_text(encoding="utf-8"),re.M))
        checks += 1
    if f.parent.name == "playbooks":
        assert all(term in s for term in ["Indicators","Immediate priorities","COLLECT","CAUTION","HIGH IMPACT","ESCALATE","Recovery","Sources include"])
        found.add(f.name)
    if f.parent.name == "decision-trees":
        diagram = f.with_suffix(".svg").read_text(encoding="utf-8")
        assert s.count("-->") == 6
        for t in re.findall(r'"([^"]+)"',s.split("```")[1]):
            assert t in " ".join(re.sub("<[^>]+>"," ",diagram).split()), t
assert len(found)==15 and all("playbooks/"+f in (root/"README.md").read_text(encoding="utf-8") for f in found)
events = json.loads((root/"references/2026-nov-dec-incident-timeline.json").read_bytes())
for r in events["events"]:
    assert events["from"] <= r["disclosure"] <= events["through"] and r["url"] in sources
workflow = (root/".github/workflows/check.yml").read_text()
assert all(re.fullmatch(r"actions/checkout@[a-f0-9]{40}",item) for item in re.findall(r"uses: (\S+)",workflow))
assert "pull_request_target" not in workflow and "contents: read" in workflow
print("Validated",checks,"relative links,",len(found),"playbooks and",len(sources),"HTTPS references")
if "--online" in sys.argv:
    # Manual or trusted-branch check. No credentials. Distinguish blocked checks from missing pages.
    from concurrent.futures import ThreadPoolExecutor
    def probe(url):
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                return response.status
        except urllib.error.HTTPError as error:
            return error.code
        except OSError:
            return 0
    with ThreadPoolExecutor(max_workers=3) as pool:
        statuses = dict(zip(sorted(sources),pool.map(probe,sorted(sources))))
    for url,status in statuses.items():
        if status != 200:
            print("Review",status,url)
    assert not any(x in (404,410) for x in statuses.values()), "Broken external link"
