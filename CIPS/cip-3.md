---
cip: 3
title: OIDC Domain Attestation
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Qualification
created: 2026-02-13
updated: 2026-11-01
profile-version: 2
circuit-id: oidc_domain_attestation
credential-source: Google Workspace or Microsoft 365 OIDC ID token and signed provider-key observation
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: Internal
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: oidc-domain-attestation
  revision: b20a037fa01ca6dd30103f9fba5ce53d9150a47d
requires: []
---

# CIP-3: OIDC Domain Attestation

## Abstract

CIP-3 profile 2 proves that a private Google or Microsoft ID token has a verified email ending exactly in the public domain. It verifies the RSA signature, issuer, audience hash, validity window and optional request nonce, together with an accepted signer's observation that the RSA modulus was a published provider key at `now`. The email and token remain private witnesses; domain, provider, modulus, audience hash, nonce mode/binding, time, scope and nullifier are public.

## Motivation and Scope

Applications can check an organization email domain without receiving the address or token. The reference profile supports Google (`provider = 0`, `email_verified: true`) and Microsoft (`provider = 1`, `xms_edov: true`) using RSA-2048 with partial SHA-256. The predicate establishes email-domain membership; employment and tenant authorization are application policies.

## Credential Source and Trust Model

The credential is a provider-signed OIDC ID token. The verifier trusts the issuer's email claims, the accepted [statement signer variants](../docs/verification-profiles.md#statement-signer-variants) to check the provider's published key list, and its own audience, freshness and request policies. Cryptographic assumptions include RSA-2048, SHA-256, Keccak-256, the selected statement signer's cryptography and UltraHonk.

The circuit authenticates a signed provider-key observation, with JWKS retrieval performed by the observer. The reference SDK additionally compares the modulus with live provider JWKS. Application or server provers may see the private token even though the proof does not disclose it.

## Statement / Predicate

1. The private JWT RSA signature verifies under `pubkey_modulus_limbs`.
2. `provider` is 0 or 1 and `nonce_mode` is 0 or 1.
3. An accepted signer signed the provider-key statement below for the public provider, modulus and `now`.
4. `iss` is `https://accounts.google.com` or `accounts.google.com` for Google; for Microsoft it has the exact form `https://login.microsoftonline.com/{lowercase tenant GUID}/v2.0`.
5. The nonempty string `aud` hashes to `aud_hash`, and `iat <= now < exp`.
6. In mode 1, the token's nonce is the 64-character lowercase hex encoding of `nonce_binding`. In mode 0, `nonce_binding` is zero and no nonce claim is bound.
7. The provider-specific verification claim is JSON boolean `true`, and the email ends exactly in `@` followed by `domain`.
8. The nullifier has the derivation below.

## Public Inputs

Reference ABI: **214 field elements**, in this order. The first 148 positions retain v1's layout.

| Offset | Field | Type | Meaning |
|---:|---|---|---|
| 0 | `pubkey_modulus_limbs` | `[u128; 18]` | RSA modulus, little-endian 120-bit limbs |
| 18 | `domain` | `BoundedVec<u8, 64>` | 64 storage fields, then length at 82 |
| 83 | `scope` | `[u8; 32]` | Application context |
| 115 | `nullifier` | `[u8; 32]` | Email/scope pseudonym |
| 147 | `provider` | `u8` | 0 Google; 1 Microsoft |
| 148 | `aud_hash` | `[u8; 32]` | Keccak-256 of the audience string |
| 180 | `nonce_mode` | `u8` | 0 unbound; 1 nonce-bound |
| 181 | `nonce_binding` | `[u8; 32]` | Token nonce bytes, or zero |
| 213 | `now` | `u64` | Claimed reference time, Unix seconds |

## Private Inputs

| Field | Type / role |
|---|---|
| `partial_data` | `BoundedVec<u8, 2048>`; header tail and entire base64url payload |
| `partial_hash` | `[u32; 8]`; SHA-256 state for preceding full blocks |
| `full_data_length` | `u32` |
| `base64_decode_offset` | `u32`; position after the header/payload dot, 1–64 |
| `redc_params_limbs`, `signature_limbs` | `[u128; 18]` each |
| Statement signer witness | Signature plus certificate/verdict inputs for the selected variant |

The partial-SHA prefix MUST stop at the block containing the header/payload delimiter, leaving the entire payload available for claim checks. Email, audience and issuer strings are bounded at 128 bytes in this reference profile. Exact variant witness serialization is specified by the pinned package ABI.

## Provider-key Statement

The circuit constructs these **313 bytes** directly from public inputs; the signer signs the same bytes.

| Offset | Bytes | Value |
|---:|---:|---|
| 0 | 16 | UTF-8 `ZKProofport/PK/1` |
| 16 | 32 | `keccak256(utf8("oidc_domain_attestation"))` |
| 48 | 1 | `provider` |
| 49 | 8 | `now`, big-endian |
| 57 | 256 | RSA modulus, big-endian |

The 18 limbs are range-checked to 120 bits, and the 14 bytes above the 2048-bit modulus must be zero. The signed modulus is therefore the modulus used in JWT verification. This statement describes a provider key at a time. The token nonce supplies request binding when that mode is selected. The magic, tag and length separate it from Coinbase status statements. See [oidc-libs/src/provider_key.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/oidc-libs/src/provider_key.nr).

## Nullifier and Domain Separation

```text
nullifier = keccak256(keccak256(email_bytes) || scope[32])
```

This is unchanged from v1. The exact email bytes are used, with no case normalization. Provider, audience, time and nonce are not part of the nullifier. The same email bytes and scope therefore link even across providers; email changes change the identifier. See [privacy and linkability](../docs/verification-profiles.md#privacy-and-linkability) for candidate-email matching semantics.

## Freshness and Request Binding

The circuit checks token validity at the public `now`; the consumer supplies the clock policy. A consumer MUST approve the provider/domain/audience, bound `now` against its clock, and decide whether unbound mode 0 is acceptable. A consumer requiring a request-bound proof MUST require mode 1 and compare the binding to its own request. The Microsoft issuer check validates tenant-issuer syntax; a specific tenant authorization policy is outside this domain predicate.

The reference SDK profile uses at most 900 seconds of age and 300 seconds of future skew. Its request nonce is:

```text
scope_hash    = keccak256(utf8(scope_string))
nonce_binding = keccak256(utf8("zkproofport-oidc-v1") || scope_hash || utf8(requestId))
```

`requestId` is a canonical lowercase UUID. Google web-client tokens use mode 1, Google device-client tokens mode 0, and the configured Microsoft client permits either. Exact reference client IDs and checks are pinned in [SDK oidcPolicy.ts](https://github.com/zkproofport/proofport-app-sdk/blob/9646243b5b8c87e170f74468f115fe7cd13a5976/packages/core/src/oidcPolicy.ts). These are deployment policies; an independent deployment MUST publish its own allowed clients and modes. The SDK compares a request binding only when request context is supplied; mode 0 remains unbound even when that context is supplied.

## Verification Logic and Conformance

A prover MUST establish the predicate and preserve the declared ABI and nullifier. A consumer MUST apply the [shared consumer requirements](../docs/verification-profiles.md#consumer-verification), including accepted signer variant, provider/domain/audience, clock, expected scope and any required nonce binding, before treating a proof as an answer to its request. The reference SDK also requires a successful live-JWKS key check as part of acceptance.

## Compatibility

The [historical profile-1 text](https://github.com/zkproofport/CIPs/blob/446ecec86fd06928aa4f38490218d935fbcdead3/CIPS/cip-3.md) described 148 inputs without these claim and key-observation checks. v1 proofs use their historical verification profile. Earlier 214-input builds also lacked the provider-key statement: input count alone does not identify the construction. Consumers MUST pin the approved VK or deployed verifier as well as the layout. The current canonical ID and standard package name remain unchanged.

## Supported Formats and Profile Scope

- Mode 1 binds the token to a request nonce. Mode 0 supports device-flow tokens, with acceptance governed by audience and time policy.
- The credential describes the token's claims during its validity window. Continuing employment and post-issuance account/token status are outside the predicate.
- Claim lookup uses prover-supplied positions in a provider-signed payload. With duplicate claim keys, a matching occurrence can be selected; uniqueness of keys is outside the parser's checks.
- The reference accepts unescaped string values, a string audience and JSON boolean verification claims, within the stated size bounds. Partial-SHA offsets and claim boundaries follow the pinned implementation.
- Domain, provider and audience hash are public. Shared [privacy and linkability semantics](../docs/verification-profiles.md#privacy-and-linkability) describe email-identifier matching.

## Reference Implementation

- Revision: [b20a037fa01ca6dd30103f9fba5ce53d9150a47d](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d).
- Circuit: [oidc-domain-attestation/src/main.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/oidc-domain-attestation/src/main.nr).
- Packages, VK SHA-256 hashes and recorded deployments: [reference deployments](../docs/reference-deployments.md#cip-3).
- Proof encoding and build versions: [verification profiles](../docs/verification-profiles.md#proof-encoding-and-artifact-identity).

## Test Vectors

Reference input builder: [oidc-domain-attestation/scripts/oidc-inputs.ts](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/oidc-domain-attestation/scripts/oidc-inputs.ts); generated cases and proof checks: [oidc-domain-attestation/scripts/post-build.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/oidc-domain-attestation/scripts/post-build.sh); mutation checks: [oidc-domain-attestation/scripts/mutation-check.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/oidc-domain-attestation/scripts/mutation-check.sh).

The linked sources provide reproducible fixtures and verification cases. Synthetic test anchors are scoped to those fixtures; deployments use the approved anchors for their profile.

## Security Review

`Internal`. Review status follows the definitions in [CIP-0](cip-0.md#independent-metadata).

## Attribution

The RSA JWT verification and partial-SHA approach build on StealthNote and noir-jwt by Saleel, under the MIT License. CIP-3 lists hyuki0130 as author; the ZKProofport implementation adds provider handling, scoped nullifiers, claim checks and signed provider-key observations.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
