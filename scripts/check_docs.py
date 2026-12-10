#!/usr/bin/env python3
"""Check CIP metadata, ABI tables and links against locally fetched git objects."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def anchors(text):
    found = set()
    counts = {}
    for title in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        found.add(slug + (f"-{count}" if count else ""))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repos", type=Path, default=ROOT.parent)
    args = parser.parse_args()
    inventory = json.loads((ROOT / "docs/reference-artifacts.json").read_text())
    repos = {v["repository"]: args.repos / k for k, v in inventory["sources"].items()}
    repos["zkproofport/CIPs"] = ROOT
    repos["zkproofport/proofport-app"] = args.repos / "proofport-app"
    packages = {p["package_name"]: p for p in inventory["packages"]}
    errors = []
    links = set()
    tables = 0
    cips = 0

    @lru_cache(None)
    def object_exists(repo, revision, path):
        obj = revision + (":" + path if path else "^{tree}")
        return subprocess.run(["git", "-C", str(repos[repo]), "cat-file", "-e", obj],
                              capture_output=True).returncode == 0

    for file in sorted(ROOT.rglob("*.md")):
        if ".git" in file.parts:
            continue
        text = file.read_text()
        label = str(file.relative_to(ROOT))
        for target in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", text):
            target = unquote(target)
            links.add(target)
            parsed = urlsplit(target)
            if parsed.scheme:
                match = re.fullmatch(r"/([^/]+/[^/]+)/(blob|tree)/([0-9a-f]{40})(?:/(.*))?", parsed.path)
                if parsed.netloc == "github.com" and match and match[1] in repos:
                    if not object_exists(match[1], match[3], match[4] or ""):
                        errors.append(f"{label}: missing pinned object {target}")
                continue
            dest = (file.parent / parsed.path).resolve() if parsed.path else file
            if not dest.exists():
                errors.append(f"{label}: missing link {target}")
            elif parsed.fragment and dest.suffix == ".md":
                if parsed.fragment not in anchors(dest.read_text()):
                    errors.append(f"{label}: missing anchor {target}")

        layouts = []
        for name, block in re.findall(r"<!-- abi: ([\w]+) -->\n(.*?)<!-- /abi -->", text, re.S):
            tables += 1
            if name not in packages:
                errors.append(f"{label}: unknown ABI {name}")
                continue
            actual = []
            for line in block.splitlines():
                if re.match(r"\| \d+ \|", line):
                    cells = [v.strip().strip("`") for v in line.strip("|").split("|")]
                    actual.append({"offset": int(cells[0]), "name": cells[1],
                                   "type": cells[2], "fields": int(cells[3])})
            expected = packages[name]["public_inputs"]
            if actual != expected:
                errors.append(f"{label}: ABI mismatch for {name}")
            layouts.append(actual)

        if file.parent.name == "CIPS":
            cips += 1
            number = int(file.stem.split("-")[1])
            metadata = text.split("---", 2)[1]
            if not re.search(rf"^cip: {number}$", metadata, re.M):
                errors.append(f"{label}: CIP number mismatch")
            for field in ("title", "authors", "status", "category", "created", "updated", "implementation-status", "security-review"):
                if not re.search(rf"^{field}:", metadata, re.M):
                    errors.append(f"{label}: missing metadata {field}")
            if number:
                singular = re.search(r"^circuit-id: (.+)$", metadata, re.M)
                plural = re.search(r"^circuit-ids:\n((?:  - .+\n)+)", metadata, re.M)
                if bool(singular) == bool(plural):
                    errors.append(f"{label}: specify exactly one ID field")
                actual_ids = {singular[1]} if singular else set(re.findall(r"  - (.+)", plural[1])) if plural else set()
                family = [p for p in inventory["packages"] if p["cip"] == number]
                if actual_ids != {p["circuit_id"] for p in family}:
                    errors.append(f"{label}: circuit IDs differ from inventory")
                for package in family:
                    if package["public_inputs"] not in layouts:
                        errors.append(f'{label}: no matching ABI table for {package["package_name"]}')
                if not re.search(r"^profile-version: [1-9][0-9]*$", metadata, re.M):
                    errors.append(f"{label}: missing profile version")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {cips} CIPs, {tables} ABI tables and {len(links)} distinct links.")


if __name__ == "__main__":
    main()
