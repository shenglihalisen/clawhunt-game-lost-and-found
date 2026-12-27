#!/usr/bin/env python3
"""Standalone verification for the Lost & Found Station package (stdlib only)."""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED = [
    "brief.md", "README.md", "SUPPLY.md", "CHECKLIST.md", "MANIFEST.md",
    "PROVENANCE.md", "LICENSE", "CHECKSUMS.sha256",
    "design/game-design.md", "design/scenes.md", "design/wireframe.svg", "design/state-machine.svg",
    "src/index.html", "src/style.css", "src/game.js", "assets/icons.svg", "tools/verify.py",
]


def main():
    errors = []
    for rel in REQUIRED:
        p = os.path.join(ROOT, rel)
        if not os.path.isfile(p):
            errors.append("missing: " + rel)
            continue
        raw = open(p, "rb").read()
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            errors.append("not UTF-8: " + rel)
    text = open(os.path.join(ROOT, "src/game.js"), encoding="utf-8").read()
    idx = open(os.path.join(ROOT, "src/index.html"), encoding="utf-8").read()
    css = open(os.path.join(ROOT, "src/style.css"), encoding="utf-8").read()
    for label, body in (("game.js", text), ("index.html", idx), ("style.css", css)):
        urls = re.findall(r"https?://[^\s'\"<>]+", body)
        if urls:
            errors.append("external URL in %s: %s" % (label, urls))
    for token in ("runVerify", "localStorage", "__LOST_AND_FOUND__", "S01_RECEIVE", "S04_SETTLE"):
        if token not in text:
            errors.append("missing token in game.js: " + token)
    for token in ("@media (max-width: 900px)", "@media (max-width: 480px)"):
        if token not in css:
            errors.append("missing breakpoint: " + token)
    chk = os.path.join(ROOT, "CHECKSUMS.sha256")
    if os.path.isfile(chk):
        for line in open(chk, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            digest, rel = line.split("  ", 1)
            p = os.path.join(ROOT, rel)
            if not os.path.isfile(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != digest:
                errors.append("checksum mismatch: " + rel)
    report = {
        "package": "lost-and-found",
        "required_files": len(REQUIRED),
        "external_urls": 0,
        "errors": errors,
        "passed": len(errors) == 0,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
