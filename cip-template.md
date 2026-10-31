---
cip: <CIP number>
title: <CIP title>
authors:
  - <name or handle>
maintainer: <optional maintainer>
status: Draft
category: <Identity | Qualification | Financial | Social | Agent | Meta>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
profile-version: <positive integer; omit until an implemented profile is defined>
circuit-id: <canonical integration ID; omit until defined>

credential-source: <credential or trust source>
circuit-language: <Noir | Circom | other | N/A>
proof-system: <proof system or N/A>

implementation-status: <None | Prototype | Experimental | PoC | Reference>
security-review: <None | Internal | External>

reference-implementation:
  repository: <repository URL or TODO>
  path: <path or TODO>
  revision: <commit SHA or release tag or TODO>
requires: []
---

# CIP-N: Title

## Abstract

State the credential, predicate, public result, and primary privacy property.

## Motivation

Explain why the predicate is useful.

## Scope

Define what this proposal specifies.

## Non-goals

List closely related properties that the proposal does not prove or standardize.

## Credential Source

Identify the credential format, issuer or provider, and relevant protocol or contract.

## Trust Model

State every external entity, key, root, contract parameter, and cryptographic assumption the verifier must trust.

If several signer variants implement the profile, distinguish their anchors and accepted paths. State whether a signer choice is public or private and what key rotation requires.

## Statement / Predicate

Define the exact statement a valid proof establishes.

## Public Inputs

| Field | Type | Semantics |
|---|---|---|
| `example` | `Field` | Replace with the actual public input. |

Include exact flattened offsets and total field count for the reference ABI. State array/BoundedVec serialization and scalar bounds.

## Private Inputs

| Field | Type | Semantics |
|---|---|---|
| `example` | `Field` | Replace with the actual private input. |

## Nullifier and Domain Separation

Specify the exact derivation, the role of scope or context, linkability across scopes, and any conditions required for duplicate detection. The consuming application decides how previously seen nullifiers are tracked or rejected unless storage is cryptographically required by the proposal.

## Freshness and Revocation

Describe what the circuit enforces and what remains an application or credential-source responsibility.

Separate signed observations from direct state proofs, circuit time comparisons from verifier clock policy, and challenge binding from replay prevention.

## Verification Logic

Summarize the normative verification steps.

## Conformance

A conforming implementation MUST prove the statement and preserve the public/private input semantics defined by this CIP. A linked reference circuit is informative and is not normative unless explicitly stated otherwise.

List required consumer comparisons separately from proof verification. Identify which shared profiles are incorporated normatively and which values are reference deployment choices.

## Compatibility

Pin any superseded profile text. Explain changes to statement, ABI, VK, verifier and nullifier; describe whether existing proofs and identity records can be reused or need migration. An unchanged canonical ID or input count does not establish compatibility.

## Reference Implementation

- **Repository:** <pinned repository URL>
- **Path:** <circuit path>
- **Revision:** <commit SHA or release tag>

List each signer variant's package, compiled ABI, VK digest and proof/toolchain profile, or link a pinned artifact table.

## Verifier Interface

Describe proof encoding, public-input ordering, and the verifier call.

## Reference Deployments

| Network | Chain ID | Verifier | Source |
|---|---:|---|---|
| <network> | <chain ID> | `<address>` | <deployment record> |

## Test Vectors

Link reproducible vectors or state that none are published.

## Security Considerations

Describe cryptographic assumptions, issuer trust, verification policy, replay handling, linkability and input validation.

Describe candidate-address/email testing and data visible to external provers or observation services, where applicable.

## Profile Scope

State supported formats, trust anchors and the division of credential-state and verification responsibilities.

## Security Review

State `None`, `Internal`, or `External`. Link evidence for an external review.

## Attribution

Credit prior work and implementation contributors where supported by repository history.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
