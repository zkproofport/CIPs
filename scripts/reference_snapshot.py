#!/usr/bin/env python3
"""Generate/check the reference inventory from pinned, locally fetched git objects.

python3 scripts/reference_snapshot.py [--check] [--repos /path/to/checkouts]
The directory contains circuits, proofport-app-sdk and kproof checkouts.
No checkout is changed and no network request is made.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "circuits": ("zkproofport/circuits", "f863434173489e402de18c70dedc6cef651b2dea"),
    "proofport-app-sdk": ("zkproofport/proofport-app-sdk", "9f0d22fdf6ebefe2198d01460c81d38c8664a1f7"),
    "kproof": ("masselabs/kproof", "2d70dfc57f85876b97aba8042c9efcbcfb7acbe5"),
}
FAMILIES = [
    (1, "coinbase_attestation", "coinbase-attestation-v2", "CoinbaseAttestationV2"),
    (2, "coinbase_country_attestation", "coinbase-country-attestation-v2", "CoinbaseCountryAttestationV2"),
    (3, "oidc_domain_attestation", "oidc-domain-attestation", "OidcDomainAttestation"),
    (4, "giwa_attestation", "giwa-attestation-v2", "GiwaAttestationV2"),
]
NETWORKS = {1: "Ethereum", 8453: "Base", 84532: "Base Sepolia", 11155111: "Ethereum Sepolia", 91342: "GIWA Sepolia"}


def packages():
    rows = []
    for cip, cid, path, deploy in FAMILIES:
        for variant, suffix, ds in [("standard", "", ""), ("android", "-android", "Android"), ("android_factory", "-android-factory", "AndroidFactory")]:
            rows.append((cip, cid, variant, "circuits", path + suffix, deploy + ds))
    rows.append((6, "human_passport_score", "standard", "circuits", "human-passport-score", "HumanPassportScore"))
    for kind in ("ownership", "age", "region"):
        rows.append((5, "mdl_kr_" + kind, kind, "kproof", "circuits/mdl/kr-" + kind, None))
    for tier in ("1k", "2k", "4k"):
        rows.append((7, "zktls_notary_" + tier, "body " + tier, "circuits", "zktls-notary-" + tier, None))
    for tier in ("512", "2k"):
        rows.append((7, "zktls_secret_header_" + tier, "header " + tier, "circuits", "zktls-secret-header-" + tier, None))
    rows.append((None, "oprf_request_auth", "request authentication", "circuits", "oprf-request-auth", None))
    return sorted(rows, key=lambda r: (r[0] or 99, r[1], r[2]))


def width(t):
    if t["kind"] == "array":
        return t["length"] * width(t["type"])
    if t["kind"] == "struct":
        return sum(width(f["type"]) for f in t["fields"])
    if t["kind"] == "tuple":
        return sum(width(f) for f in t["fields"])
    if t["kind"] == "string":
        return t["length"]
    return 1


def type_name(t):
    k = t["kind"]
    if k == "array":
        return f'[{type_name(t["type"])}; {t["length"]}]'
    if k == "integer":
        return ("u" if t["sign"] == "unsigned" else "i") + str(t["width"])
    if k == "field":
        return "Field"
    if k == "boolean":
        return "bool"
    if k == "struct":
        return "{" + ", ".join(f'{f["name"]}: {type_name(f["type"])}' for f in t["fields"]) + "}"
    return k


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--repos", type=Path, default=ROOT.parent)
    args = parser.parse_args()

    def git(repo, *cmd):
        return subprocess.check_output(["git", "-C", str(args.repos / repo), *cmd], stderr=subprocess.PIPE)

    def read(repo, path):
        return git(repo, "show", SOURCES[repo][1] + ":" + path)

    def url(repo, path="", tree=False):
        slug, sha = SOURCES[repo]
        return f'https://github.com/{slug}/{"tree" if tree else "blob"}/{sha}' + ("/" + path if path else "")

    files = {repo: set(git(repo, "ls-tree", "-r", "--name-only", sha).decode().splitlines()) for repo, (_, sha) in SOURCES.items()}
    for repo, path in (("circuits", "toolchain.env"), ("kproof", "circuits/toolchain.env")):
        versions = dict(re.findall(r"^(NARGO_VERSION|BB_VERSION)=([^\n]+)", read(repo, path).decode(), re.M))
        assert versions == {"NARGO_VERSION": "1.0.0", "BB_VERSION": "6.0.0"}, f"Toolchain changed: {repo}"
    sdk = read("proofport-app-sdk", "packages/core/src/pinnedVerifiers.generated.ts").decode()
    sdk_current = sdk.split("export const ACCEPTED_LEGACY_VERIFIERS")[0]
    current_addresses = set(re.findall(r"address: '(0x[0-9a-f]+)'", sdk_current))
    sdk_keys = {p: h for h, p in re.findall(r"sha256: '([0-9a-f]+)', path: '([^']+)'", sdk)}
    ksdk = read("kproof", "sdk/src/circuits.ts").decode()
    snapshot = {"as_of": "2026-12-11", "sources": {r: {"repository": s, "revision": h} for r, (s, h) in SOURCES.items()}, "packages": []}
    for cip, cid, variant, repo, path, deploy in packages():
        toml = read(repo, path + "/Nargo.toml").decode()
        name = re.search(r'^name\s*=\s*"([^"\n]+)"', toml, re.M).group(1)
        abi_path = f"{path}/target/{name}.json"
        vk_path = f"{path}/target/vk/vk"
        compiled = json.loads(read(repo, abi_path))
        assert compiled["noir_version"].startswith("1.0.0+"), f"Unexpected Noir compiler: {path}"
        vk_hash = hashlib.sha256(read(repo, vk_path)).hexdigest()
        if repo == "circuits" and cip in (1, 2, 3, 4, 6):
            assert vk_path in sdk_keys, f"SDK VK missing: {path}"
            assert vk_hash == sdk_keys[vk_path], f"SDK VK mismatch: {path}"
        layout = []
        offset = 0
        params = [p for p in compiled["abi"]["parameters"] if p["visibility"] == "public"]
        ret = compiled["abi"].get("return_type")
        if ret and ret.get("visibility") == "public":
            params.append({"name": "return", "type": ret["abi_type"]})
        for p in params:
            size = width(p["type"])
            layout.append({"name": p["name"], "offset": offset, "fields": size, "type": type_name(p["type"])})
            offset += size
        if repo == "kproof":
            block = re.search(r"\b" + re.escape(cid) + r": \{([\s\S]*?)\n  \}", ksdk).group(1)
            assert re.search(r"vkSha256: '([^']+)'", block).group(1) == vk_hash, cid
            assert int(re.search(r"publicInputs: (\d+)", block).group(1)) == offset, cid
        row = {"cip": cip, "circuit_id": cid, "package_name": name, "variant": variant, "repository": repo, "path": path, "abi": abi_path, "vk": vk_path, "vk_sha256": vk_hash, "public_input_count": offset, "public_inputs": layout, "noir_version": compiled["noir_version"], "deployments": []}
        if deploy:
            records = sorted(p for p in files[repo] if re.fullmatch(r"broadcast/Deploy" + deploy + r"\.s\.sol/\d+/run-latest\.json", p))
            for record in records:
                b = json.loads(read(repo, record))
                txs = [t for t in b["transactions"] if t.get("contractName") == "HonkVerifier" and t.get("transactionType") in ("CREATE", "CREATE2")]
                assert len(txs) == 1, record
                address = txs[0]["contractAddress"].lower()
                receipts = [r for r in b["receipts"] if r.get("transactionHash", "").lower() == txs[0]["hash"].lower()]
                assert len(receipts) == 1 and receipts[0]["status"] in ("0x1", 1), record
                chain = int(record.split("/")[2])
                row["deployments"].append({"chain_id": chain, "address": address, "record": record, "compatibility": "current" if address in current_addresses else "superseded"})
        elif repo == "kproof":
            record = f"circuits/deployments/giwa-sepolia/{cid}.json"
            b = json.loads(read(repo, record))
            assert b["address"].lower() in ksdk.lower(), cid
            assert hashlib.sha256(read(repo, "circuits/" + b["deployedFrom"])).hexdigest() == b["sourceSha256"], cid
            row["deployments"].append({"chain_id": b["chainId"], "address": b["address"].lower(), "record": record, "compatibility": "current"})
        snapshot["packages"].append(row)

    md = ["# Reference Artifacts and Deployments", "", "Generated from pinned repository objects by `python3 scripts/reference_snapshot.py`. Snapshot date: **2026-12-11**. Use `--check` to compare the committed tables with those objects; `--repos` selects their checkout directory.", "", "## Sources", "", "| Repository | Revision |", "|---|---|"]
    for r, (slug, sha) in SOURCES.items():
        md.append(f"| `{slug}` | [{sha}]({url(r, tree=True)}) |")
    md += ["", "All listed artifacts use **Noir 1.0.0 / Barretenberg 6.0.0**, UltraHonk with the EVM/Keccak transcript and zero knowledge enabled. Public field counts exclude proof-internal fields.", "", "Compatibility is recorded against the pinned ZKProofport SDK's accepted verifier tables; KProof rows are cross-checked with its SDK VK, field count, verifier address and recorded Solidity source hash. These are source-record checks, not a new live-chain execution.", "", "## Reference service configuration", "", "Wallet OPRF proofs use TACEO's test network in staging/local. Production keys and network are awaiting configuration in the pinned ZKProofport app/core. Test-network proof types share a key and its basic endpoint does not enforce wallet request authentication. The intended deployed profile uses authenticated evaluation and a separate key per proof type; see [OPRF](nullifiers.md#wallet-oprf).", "", "KProof's production and staging services both use GIWA Sepolia verifiers in the pinned release, with environment-specific issuer roots and status keys. Service environment and verification chain are separate settings. See [KProof SDK configuration](" + url("kproof", "sdk/src/circuits.ts") + ").", "", "Existing Ethereum and Base mainnet ZKProofport deployments use superseded keys and are listed in the historical table below. Current reference proofs use the current rows, or off-chain verification with the listed VKs."]
    for cip in list(range(1, 8)) + [None]:
        label = f"CIP-{cip}" if cip else "OPRF request authentication"
        rows = [r for r in snapshot["packages"] if r["cip"] == cip]
        md += ["", f"## {label}", "", "| Variant | Package / ABI | Public fields | VK SHA-256 |", "|---|---|---:|---|"]
        for r in rows:
            md.append(f'| {r["variant"]} | [{r["package_name"]}]({url(r["repository"], r["path"] + "/src/main.nr")}) · [ABI]({url(r["repository"], r["abi"])}) | {r["public_input_count"]} | [`{r["vk_sha256"]}`]({url(r["repository"], r["vk"])}) |')
        current = [(r, d) for r in rows for d in r["deployments"] if d["compatibility"] == "current"]
        if current:
            md += ["", "| Variant | Network | Chain ID | Verifier | Record |", "|---|---|---:|---|---|"]
            for r, d in current:
                md.append(f'| {r["variant"]} | {NETWORKS[d["chain_id"]]} | {d["chain_id"]} | `{d["address"]}` | [deployment]({url(r["repository"], d["record"])}) |')
        else:
            md += ["", "Compiled reference artifacts and VKs are published; no EVM verifier deployment for these packages is recorded in this snapshot."]
    md += ["", "## Superseded deployments", "", "These records remain useful for historical proofs. The current SDK excludes them from the current-profile verifier tables.", "", "| CIP | Variant | Network | Previous verifier | Record |", "|---|---|---|---|---|"]
    for r in snapshot["packages"]:
        for d in r["deployments"]:
            if d["compatibility"] == "superseded":
                md.append(f'| {r["cip"]} | {r["variant"]} | {NETWORKS[d["chain_id"]]} | `{d["address"]}` | [deployment]({url(r["repository"], d["record"])}) |')
    md += ["", "## Updating this snapshot", "", "Update the pinned revisions and package mapping in `scripts/reference_snapshot.py`, fetch those revisions into the three checkouts, then run the generator. Review changes to counts, keys, source hashes and deployment classification alongside the affected CIP profiles. The machine-readable [inventory](reference-artifacts.json) includes every public field's name, type and flattened offset.", ""]
    outputs = {ROOT / "docs/reference-artifacts.json": json.dumps(snapshot, indent=2) + "\n", ROOT / "docs/reference-deployments.md": "\n".join(md)}
    for path, data in outputs.items():
        if args.check:
            if not path.exists() or path.read_text() != data:
                raise SystemExit(f"Out of date: {path.relative_to(ROOT)}")
        else:
            path.write_text(data)
    print(f'{"Checked" if args.check else "Generated"} {len(snapshot["packages"])} packages and their deployment records.')


if __name__ == "__main__":
    main()
