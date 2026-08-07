---
cip: 0
title: CIP Process
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Final
category: Meta
created: 2026-02-13
implementation-status: None
security-review: None
---

# CIP-0: CIP Process

## Abstract

CIP-0 defines the open RFC process for Circuit Improvement Proposals. It separates normative specification maturity from implementation, deployment, and security-review status.

CIPs are project-level specifications for privacy-preserving credential circuits. They are not Ethereum EIPs, official Ethereum standards, industry standards, or official specifications of the credential providers referenced by individual proposals.

## Goals

The process is intended to:

1. make credential sources, trust assumptions, predicates, and privacy boundaries explicit;
2. support independent implementations and interoperable verifiers;
3. preserve reproducibility through pinned reference code and deployment records;
4. disclose unresolved security, freshness, revocation, and authenticity questions; and
5. provide a stable review path without coupling conformance to a specific app, SDK, or hosted service.

## Proposal categories

| Category | Scope |
|---|---|
| **Identity** | Identity, jurisdiction, age, or account-status predicates |
| **Qualification** | Membership, affiliation, achievement, or access predicates |
| **Financial** | Asset, balance, or financial-qualification predicates |
| **Social** | Reputation or relationship predicates |
| **Agent** | Credentials or delegated capabilities used by software agents |
| **Meta** | Changes to the CIP process or shared conventions |

Categories organize proposals; they do not imply regulatory or provider approval.

## Lifecycle

```text
Draft → Review → Final → Deprecated
```

### Draft

Use `Draft` when the specification is actively changing, important trust-model questions remain, or a reference implementation is incomplete or experimental. A reference implementation is optional.

### Review

Use `Review` when the specification is sufficiently complete for public review and a reproducible reference implementation or test vector exists. Normative semantics may still change. `Review` does not imply an external security audit.

### Final

Use `Final` when normative semantics are stable, independent implementers can reasonably depend on them, and no major backwards-incompatible changes are expected.

`Final` does not automatically mean:

- externally audited or formally verified;
- deployed to mainnet;
- included in a ZKProofport SDK or registry; or
- supported by a hosted service.

### Deprecated

Use `Deprecated` when a CIP is superseded or no longer recommended for new implementations. The proposal should identify its replacement when one exists.

## Independent metadata

Every CIP records these independently:

- `status`: specification lifecycle state;
- `implementation-status`: `None`, `Prototype`, `Experimental`, `PoC`, or `Reference`; and
- `security-review`: `None`, `Internal`, or `External`.

`External` requires evidence and a link to the review. Deployment information belongs in a dedicated section and does not change specification status.

## Required content

Each proposal should consider:

- credential source and trust model;
- precise statement or predicate;
- public and private inputs;
- nullifier and domain-separation semantics;
- freshness and revocation;
- verification logic and interface;
- conformance requirements;
- pinned reference implementation and deployments, when available;
- test vectors;
- security considerations and known limitations;
- security-review status, attribution, and license.

Sections may be concise or marked not applicable, but unresolved points must not be hidden.

## Numbering and submission

1. Open an issue describing the credential source, desired predicate, trust assumptions, and privacy goals.
2. Discuss scope and overlap with existing proposals.
3. A maintainer reserves or assigns a CIP number after initial review.
4. Copy [`cip-template.md`](../cip-template.md) to `CIPS/cip-<number>.md` and submit a pull request.
5. Address technical review and keep implementation, deployment, and security-review metadata current.

Numbers are sequential identifiers, not indicators of maturity or endorsement.

## Conformance

Conformance is defined by each CIP's statement and public/private input semantics. A CIP-compatible proof flow MUST NOT require the ZKProofport mobile application, SDK, relay, hosted infrastructure, or any other commercial service unless the proposal explicitly defines such a dependency as part of the credential trust source.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
