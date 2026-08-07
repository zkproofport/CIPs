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

CIPs are project-level RFCs for privacy-preserving credential circuits.

## Goals

The process is intended to:

1. make credential sources, trust assumptions, predicates, and privacy boundaries explicit;
2. support independent implementations and interoperable verifiers;
3. preserve reproducibility through pinned reference code and deployment records;
4. disclose unresolved security, freshness, revocation, and authenticity questions; and
5. provide a stable review path for reusable specifications.

## Proposal categories

| Category | Scope |
|---|---|
| **Identity** | Identity, jurisdiction, age, or account-status predicates |
| **Qualification** | Membership, affiliation, achievement, or access predicates |
| **Financial** | Asset, balance, or financial-qualification predicates |
| **Social** | Reputation or relationship predicates |
| **Agent** | Credentials or delegated capabilities used by software agents |
| **Meta** | Changes to the CIP process or shared conventions |

Categories organize proposals by scope.

## Lifecycle

```text
Draft → Review → Final → Deprecated
```

### Draft

Use `Draft` when the specification is actively changing, important trust-model questions remain, or a reference implementation is incomplete or experimental. A reference implementation is optional.

### Review

Use `Review` when the specification is sufficiently complete for public review and a reproducible reference implementation or test vector exists. Normative semantics may still change.

### Final

Use `Final` when normative semantics are stable, independent implementers can reasonably depend on them, and no major backwards-incompatible changes are expected.

### Deprecated

Use `Deprecated` when a CIP is superseded or no longer recommended for new implementations. The proposal should identify its replacement when one exists.

## Independent metadata

Every CIP records these independently:

- `status`: specification lifecycle state;
- `implementation-status`: `None`, `Prototype`, `Experimental`, `PoC`, or `Reference`; and
- `security-review`: `None`, `Internal`, or `External`.

`Internal` means reviewed by project contributors but not by an independent external auditor. `External` requires evidence and a link to the review. Deployment information belongs in a dedicated section and does not change specification status.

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

Numbers are sequential identifiers, not indicators of maturity.

## Conformance

Conformance is defined by the statement, public/private input semantics, and verification requirements of each CIP rather than by a particular reference implementation.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
