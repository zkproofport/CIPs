---
cip: 0
title: CIP Process
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Final
category: Meta
created: 2026-02-13
updated: 2026-12-11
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
- security considerations and profile boundaries;
- security-review status, attribution, and license.

Lead with the supported capability. Combine related requirements into credential authentication and verification sections; incorporate shared rules by link rather than repeating them. Record the current scope and any parameters still being defined.

## Profile versions and signer variants

A CIP with an implemented profile records `profile-version` and its canonical `circuit-id`, or `circuit-ids` for a family of related predicates or tiers. Use one of these ID fields, not both. A family defines the shared credential model and each member's predicate, ABI and artifact. The profile version is separate from the CIP number, lifecycle status, SDK package version and circuit release tag. Increase it when the statement, trust model, public-input semantics or nullifier rules change incompatibly. A Draft may defer these fields until a concrete profile is specified.

Preserve the previous profile through an immutable link or archived text and explain proof/verifier compatibility and nullifier migration. A canonical ID may remain unchanged across versions. Compatibility is determined by the profile version, signer variant and verification artifact. Existing CIPs being revised remain subject to their lifecycle's review requirements.

A profile can have multiple signer variants. Document each variant's trust anchors, accepted signer paths, private witness shape and verification artifacts. Shared public inputs do not imply interchangeable VKs. If signer selection is private within a circuit, disclose that consumers accept every permitted signer path without distinguishing them.

## Circuit constraints and consumer policy

Separate the circuit's predicate from the consumer's acceptance requirements. State which root, audience, domain, request binding, time window, threshold and replay checks occur outside the circuit. A generated verifier accepting a proof does not establish that those values match the consumer's request.

Publish reference deployment policies separately from universal requirements. Exact OAuth client IDs or SDK clock windows need not constrain independent deployments, but every deployment must identify the policy it uses. Explain candidate enumeration and observer/prover visibility rather than equating private witness inputs with anonymity.

## Reference artifacts and conformance evidence

For each reference package/variant, pin source revision, compiled ABI, verification key digest, proof-system/toolchain profile and available deployment records. Record the chain and verifier separately from the credential's source chain. List the available network/variant combinations explicitly.

Link reproducible fixtures, their trust-anchor assumptions and relevant rejection cases. Distinguish synthetic anchors from production anchors, recorded test results from checks newly performed, and recorded deployments from live code verification. Reference artifact tables provide reproducibility snapshots; security reviews are recorded separately.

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
