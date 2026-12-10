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
profile-version: <positive integer; omit until a profile is defined>
circuit-id: <canonical integration ID; use circuit-ids for a family>
credential-source: <credential or trust source>
circuit-language: <Noir | Circom | other | N/A>
proof-system: <proof system or N/A>
implementation-status: <None | Prototype | Experimental | PoC | Reference>
security-review: <None | Internal | External>
reference-implementation:
  repository: <repository URL>
  path: <path>
  revision: <commit SHA or immutable release>
requires: []
---

# CIP-N: Title

## Abstract

Start with what a holder can prove and why an application would use it. Identify the authenticated credential and the information kept private.

## Credential and predicate

Specify the credential encoding, issuer or other trust anchor, authenticated values, and exact predicate. Explain external observations or session verification at the point where they supply authenticity. Incorporate applicable shared specifications by link.

For a circuit family, use circuit-ids in the metadata and describe each predicate or tier under this common credential model. For signer variants, explain their accepted paths and which choices are visible to a verifier.

## Public inputs

| Offset | Field | Type | Fields | Meaning |
|---:|---|---|---:|---|
| 0 | example | Field | 1 | Replace with the actual input |

Give the total flattened count and encoding. Publish a separate table for each distinct ABI. Explain policy commitments and how the consumer reproduces them.

## Private inputs and nullifiers

Identify the private credential, signatures, witnesses and bounds. Specify the nullifier derivation, context, duplicate semantics and relevant service visibility, or incorporate the shared nullifier specification.

## Verification

State the proof checks and consumer comparisons needed to accept the requested predicate: trust anchors, policy values, request binding, time/date and duplicate policy. Put each condition here once, in actionable terms.

## Compatibility and references

Identify the profile version, canonical IDs and verification artifacts. Link the preceding profile immutably and describe proof or nullifier migration where needed. Distinguish CIP profile versions from implementation release numbers and artifact rebuilds.

Pin implementation sources and link fixtures, relevant acceptance/rejection tests, compiled ABI, VK and recorded deployments. Put environment-specific service settings and addresses in the reference appendix.

A conforming implementation preserves the predicate, input semantics and consumer requirements above. Reference source organization and transport may differ unless explicitly specified.

## Attribution

Credit source implementations and preserve their license notices where applicable.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
