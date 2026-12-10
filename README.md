# Circuit Improvement Proposals (CIPs)

CIPs are open specifications for privacy-preserving credential proofs. They describe what a holder can prove, how the credential is authenticated, which values are public, and how an application verifies the result.

Reference circuits live in [ZKProofport circuits](https://github.com/zkproofport/circuits) and [KProof](https://github.com/masselabs/kproof). CIPs specify reusable proof semantics across applications, with concrete ABI and artifact references for interoperable implementations. They are project RFCs inspired by the EIP process.

## Current proposals

| CIP | Capability | Profile | Status | Implementation | Security review |
|---|---|---|---|---|---|
| [CIP-0](CIPS/cip-0.md) | Proposal process | — | Final | — | None |
| [CIP-1](CIPS/cip-1.md) | Coinbase KYC attestation | 3 | Review | Reference | Internal |
| [CIP-2](CIPS/cip-2.md) | Coinbase country inclusion/exclusion | 3 | Review | Reference | Internal |
| [CIP-3](CIPS/cip-3.md) | Google/Microsoft verified email domain | 2 | Review | Reference | Internal |
| [CIP-4](CIPS/cip-4.md) | GIWA verified-address test credential | 3 | Draft | PoC | None |
| [CIP-5](CIPS/cip-5.md) | Korean Mobile ID ownership, age and region | 1 | Draft | Reference | None |
| [CIP-6](CIPS/cip-6.md) | Human Passport score threshold | 2 | Draft | Reference | None |
| [CIP-7](CIPS/cip-7.md) | TLSNotary JSON claims and secret headers | 1 | Draft | Experimental | None |

CIP-1, CIP-2, CIP-4 and CIP-6 use wallet OPRF nullifiers. CIP-3 uses an email pseudonym; CIP-5 uses two pseudonyms derived from issuer-signed identity values; CIP-7 supports account-member or scope-only nullifiers. Their exact encodings and linkability rules are in [Nullifiers and Context](docs/nullifiers.md).

CIP-1–4 have standard, Android RKP and Android factory signer variants. CIP-5 groups three predicates under one credential model. CIP-7 groups response-body tiers and companion header circuits. Each package has its own verification artifacts.

## Using a CIP

1. Select the credential and predicate your application needs.
2. Read its input layout and verification requirements.
3. Select the profile, variant and pinned verification artifact.
4. Compare the proof's public policy/context with your request and apply the specified time and duplicate rules.

The [shared verification profiles](docs/verification-profiles.md) define byte/field encoding, wallet request binding, observation signers and acceptance. Each CIP incorporates the sections it uses.

## Reference snapshot

The **2026-12-11** snapshot uses these fetched remote revisions:

| Repository | Revision | Role |
|---|---|---|
| zkproofport/circuits | [f863434](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea) | Wallet, OIDC, OPRF and TLS circuits |
| masselabs/kproof | [2d70dfc](https://github.com/masselabs/kproof/tree/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5) | Mobile ID circuits, SDK and status integration |
| zkproofport/proofport-app-sdk | [9f0d22f](https://github.com/zkproofport/proofport-app-sdk/tree/9f0d22fdf6ebefe2198d01460c81d38c8664a1f7) | Accepted verifiers and consumer checks |
| zkproofport/proofport-app | [0402ad4](https://github.com/zkproofport/proofport-app/tree/0402ad41fcf49a634ae6654b94d9eaaf1852cec1) | Mobile proving and credential collection |

[Reference artifacts and deployments](docs/reference-deployments.md) list **22 packages**, their compiled ABIs, VK hashes and recorded deployments. The [JSON inventory](docs/reference-artifacts.json) includes every public field and offset. Reproduce or check the snapshot from locally fetched sibling checkouts:

    python3 scripts/reference_snapshot.py
    python3 scripts/reference_snapshot.py --check
    python3 scripts/check_docs.py

All current artifacts use Noir 1.0.0 and Barretenberg 6.0.0. Deployment networks and current service configuration are recorded alongside the artifacts. Earlier CIP profile text remains linked from each revised proposal.

Reference source illustrates the specification; alternative implementations can conform by preserving its statement, input semantics and verification requirements. Interoperating with the listed reference verifiers additionally requires their exact ABI and proof artifacts.

## Proposal process

The lifecycle is Draft → Review → Final → Deprecated. Specification status, implementation maturity and security review are tracked independently. Internal review metadata is not an external audit of a new revision.

Start with [CIP-0](CIPS/cip-0.md), [contribution guidance](CONTRIBUTING.md) and the [template](cip-template.md). The [design principles](docs/design-principles.md) and [terminology](docs/terminology.md) describe the shared conventions.

## License

CIPs are released under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
