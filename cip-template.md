---
cip: <CIP number>
title: <CIP title>
authors:
  - <name or handle>
maintainer: <optional maintainer>
status: Draft
category: <Identity | Qualification | Financial | Social | Agent | Meta>
created: <YYYY-MM-DD>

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

Explain why the predicate is useful without depending on a particular product integration.

## Scope

Define what this proposal specifies.

## Non-goals

List closely related properties that the proposal does not prove or standardize.

## Credential Source

Identify the credential format, issuer or provider, and relevant protocol or contract.

## Trust Model

State every external entity, key, root, contract parameter, and cryptographic assumption the verifier must trust.

## Statement / Predicate

Define the exact statement a valid proof establishes.

## Public Inputs

| Field | Type | Semantics |
|---|---|---|
| `example` | `Field` | Replace with the actual public input. |

## Private Inputs

| Field | Type | Semantics |
|---|---|---|
| `example` | `Field` | Replace with the actual private input. |

## Nullifier and Domain Separation

Specify the exact derivation, the role of scope or context, linkability across scopes, and any conditions required for duplicate detection. The consuming application decides how previously seen nullifiers are tracked or rejected unless storage is cryptographically required by the proposal.

## Freshness and Revocation

Describe what the circuit enforces and what remains an application or credential-source responsibility.

## Verification Logic

Summarize the normative verification steps. Do not copy executable circuit source into this repository.

## Conformance

A conforming implementation MUST prove the statement and preserve the public/private input semantics defined by this CIP. A linked reference circuit is informative and is not normative unless explicitly stated otherwise.

## Reference Implementation

- **Repository:** <pinned repository URL>
- **Path:** <circuit path>
- **Revision:** <commit SHA or release tag>

## Verifier Interface

Describe proof encoding, public-input ordering, and the verifier call independently of a particular SDK.

## Reference Deployments

| Network | Chain ID | Verifier | Source |
|---|---:|---|---|
| <network> | <chain ID> | `<address>` | <deployment record> |

Reference deployments are provided for reproducibility and interoperability. Deployment does not imply an external security audit.

## Test Vectors

Link reproducible vectors or state that none are published.

## Security Considerations

Describe cryptographic, issuer, verifier-policy, replay, linkability, and input-validation risks.

## Known Limitations

List unsupported formats, unresolved trust anchors, missing freshness or revocation checks, and other boundaries.

## Security Review

State `None`, `Internal`, or `External`. Link evidence for an external review.

## Attribution

Credit prior work and implementation contributors where supported by repository history.

## Non-normative Integrations

Optional. A product or SDK may be listed as one consumer, but it MUST NOT define CIP compatibility.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
