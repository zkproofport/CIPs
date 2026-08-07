# Circuit Improvement Proposals (CIPs)

Circuit Improvement Proposals (CIPs) are open specifications for privacy-preserving credential proofs on Ethereum and EVM-compatible networks.

Each CIP defines what is proven, what remains private, the credential or trust source being relied upon, nullifier semantics, the verifier interface, and relevant security assumptions. Reference implementations are maintained separately in the [`zkproofport/circuits`](https://github.com/zkproofport/circuits) repository.

A CIP does not require the ZKProofport mobile application, SDK, hosted infrastructure, or any specific prover implementation. CIPs are project-level open RFCs inspired by proposal processes such as EIPs; they are not Ethereum standards or EIPs.

## What are CIPs?

A CIP specifies the semantics of a credential proof independently of any one implementation. A technical reviewer should be able to determine:

- the credential source and trust anchor;
- the exact statement or predicate;
- public and private inputs;
- nullifier, scope, and linkability behavior;
- freshness and revocation assumptions;
- the verification interface and conformance requirements;
- known limitations and security-review status; and
- a pinned reference implementation when one exists.

## Design goals

- selective disclosure and minimal public information;
- explicit trust assumptions and limitations;
- scope and domain separation;
- privacy-preserving duplicate detection where applicable;
- implementation independence and verifier interoperability;
- reproducible implementations and deployments; and
- credential-source neutrality where the underlying statement permits it.

A CIP should enable an independent implementer to understand exactly what is proven, what remains private, which external entities or cryptographic assumptions are trusted, and how a compatible proof can be verified.

## Specification vs. implementation

```text
Credential source
      ↓
CIP specification
      ↓
Reference Noir circuit
      ↓
ZK proof
      ↓
EVM verifier
      ↓
Any compatible application
```

The CIPs repository contains specifications. The [`circuits`](https://github.com/zkproofport/circuits) repository contains Noir source, shared libraries, tests, generated Solidity verifiers, scripts, and deployment records. Executable code is not duplicated here.

## CIP lifecycle

```text
Draft → Review → Final → Deprecated
```

| Status | Meaning |
|---|---|
| **Draft** | The specification is changing, important trust-model questions remain, or the implementation is incomplete or experimental. |
| **Review** | The specification is sufficiently complete for public review and has a reproducible implementation or test vector. Normative semantics may still change. |
| **Final** | Normative semantics are stable and no major backwards-incompatible changes are expected. |
| **Deprecated** | The CIP has been superseded or is no longer recommended for new implementations. |

Specification status is separate from implementation status, deployment status, and security review. `Final` does not automatically mean audited, deployed to mainnet, included in an SDK, or supported by a hosted service. See [CIP-0](CIPS/cip-0.md) for the full process.

## Current proposals

| CIP | Title | Status | Implementation | Security review | Reference verification |
|---|---|---|---|---|---|
| [CIP-0](CIPS/cip-0.md) | CIP Process | Final | — | None | — |
| [CIP-1](CIPS/cip-1.md) | Coinbase KYC Attestation | Review | Reference | Internal | Ethereum Sepolia, Base Sepolia, Base Mainnet |
| [CIP-2](CIPS/cip-2.md) | Coinbase Country Predicate | Review | Reference | Internal | Ethereum Sepolia, Base Sepolia, Base Mainnet |
| [CIP-3](CIPS/cip-3.md) | OIDC Domain Attestation | Review | Reference | Internal | Ethereum Sepolia, Base Sepolia, Base Mainnet |
| [CIP-4](CIPS/cip-4.md) | GIWA Dojang Verified Address Proof | Draft | PoC | None | GIWA Sepolia |
| [CIP-5](CIPS/cip-5.md) | Korean Mobile ID Selective Disclosure Profile | Draft | Experimental | None | Base Sepolia |

## Reference implementations

The current reference revision is [`28bbc303e04b732eb612d419b44dfd39d8a38a9a`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a). Each CIP pins its own implementation path and deployment records.

Reference implementations are informative rather than normative unless a CIP explicitly states otherwise. A conforming implementation may use another language, prover, or verifier as long as it preserves the statement and public/private input semantics defined by the CIP.

## How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CIP-0](CIPS/cip-0.md), and [cip-template.md](cip-template.md). New proposals should begin with a discussion of the credential source, trust assumptions, predicate, privacy goals, and known limitations.

Shared guidance is available in:

- [Design principles](docs/design-principles.md)
- [Terminology](docs/terminology.md)

## Related software — non-normative

ZKProofport maintains [mobile proving](https://github.com/zkproofport/proofport-app) and [SDK](https://github.com/zkproofport/proofport-app-sdk) software that consumes several CIP reference circuits. These integrations are examples built on top of the specifications and are not required for CIP compatibility.

## License

All CIPs are released under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
