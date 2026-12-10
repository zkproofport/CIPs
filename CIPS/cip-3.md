---
cip: 3
title: OIDC Domain Attestation
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Qualification
created: 2026-02-13
updated: 2026-12-11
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
  revision: f863434173489e402de18c70dedc6cef651b2dea
requires: []
---

# CIP-3: OIDC Domain Attestation


## Abstract

CIP-3 proves that a Google or Microsoft ID token contains a verified email belonging to a requested domain, without revealing the address or token. It authenticates the token's signature, issuer, audience and validity, supports request nonce binding, and publishes a scoped email pseudonym.

## Credential authentication

The profile supports RSA-2048 OIDC ID tokens from:

| Provider | Public value | Issuer and verified-email claim |
|---|---:|---|
| Google | 0 | accounts.google.com or https://accounts.google.com; email_verified is true |
| Microsoft | 1 | https://login.microsoftonline.com/&lt;lowercase tenant GUID&gt;/v2.0; xms_edov is true |

The RSA signature authenticates the JWT signing input. The partial-SHA implementation retains the complete payload and binds its separator to the hashed header prefix. The nonempty string audience hashes to `aud_hash`; the signed times satisfy `iat <= now < exp`. The email ends exactly in `@` followed by the public domain. Domain membership is the credential predicate; an application supplies its tenant or organizational policy when needed.

An accepted [statement signer](../docs/verification-profiles.md#statement-signer-variants) authenticates a 313-byte provider-key observation:

    "ZKProofport/PK/1"[16] || circuit_tag[32] || provider[1]
    || now_u64_be[8] || RSA_modulus_big_endian[256]

The tag is Keccak-256 of the canonical circuit ID. This binds the provider and public modulus to the key observed at the proof's time. The consumer selects the provider and allowed OAuth audiences, applies its clock policy and accepts the observation signer paths specified by its deployment. The reference SDK also compares the modulus with the provider's live JWKS.

## Request binding

In `nonce_mode = 1`, the signed JWT nonce MUST be exactly the 64 lowercase hexadecimal characters encoding public `nonce_binding`. Mode 0 requires an all-zero binding. A consumer requesting a nonce MUST require mode 1 and its expected binding.

The reference request convention is:

    nonce_binding = keccak256(
      UTF8("zkproofport-oidc-v1") || keccak256(UTF8(scopeName))
      || UTF8(canonical_lowercase_UUID))

The consuming application controls request lifetime and replay handling.

## Public inputs

<!-- abi: oidc_domain_attestation -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `pubkey_modulus_limbs` | `[u128; 18]` | 18 |
| 18 | `domain` | `{storage: [u8; 64], len: u32}` | 65 |
| 83 | `scope` | `[u8; 32]` | 32 |
| 115 | `nullifier` | `[u8; 32]` | 32 |
| 147 | `provider` | `u8` | 1 |
| 148 | `aud_hash` | `[u8; 32]` | 32 |
| 180 | `nonce_mode` | `u8` | 1 |
| 181 | `nonce_binding` | `[u8; 32]` | 32 |
| 213 | `now` | `u64` | 1 |
<!-- /abi -->

Total: **214 public fields**. Arrays and scalars follow the [shared ABI encoding](../docs/verification-profiles.md#proof-interface).

The modulus uses 18 little-endian limbs of 120 bits; the top limb's unused bits are zero. Domain storage occupies offsets 18–81 and its length is at 82. Scope and nullifier use the [OIDC email construction](../docs/nullifiers.md#oidc-email). Provider, audience hash, nonce mode/binding and time are values the consumer compares.

## Private inputs and claim parsing

Witnesses include the signed JWT data, partial SHA state and lengths, RSA signature and reduction witnesses, email and claim locations, and provider-key statement/signature witnesses. The retained signing-input buffer is at most 2048 bytes; email, audience and issuer are bounded at 128 bytes each, and the domain at 64.

The reference claim parser handles unescaped strings, a string-valued audience, boolean verification claims and the required signed claim boundaries. Providers supply the expected JSON claim form; duplicate-key uniqueness is not enforced by this parser.

## Verification and privacy

A conforming consumer verifies the selected profile/variant, checks provider, domain, audience, scope and requested nonce, accepts the provider modulus through its key policy, and checks `now` against its clock. It applies its duplicate policy to the email nullifier.

The token and email remain private in the proof. Exact email bytes determine the pseudonym without provider separation or case normalization; parties knowing candidate addresses can test matches as described in the shared nullifier specification.

## Compatibility and references

The statement remains **profile 2**. This revision updates the reference to Noir 1.0.0 / Barretenberg 6.0.0 and their rebuilt VKs. Logical profile compatibility does not make proofs compatible with older compiled verifiers. [The preceding profile-2 snapshot](https://github.com/zkproofport/CIPs/blob/423b5c63114c6afc1440e17ce1893796650b3bb9/CIPS/cip-3.md) records the earlier artifacts.

- [Circuit and tests](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/oidc-domain-attestation).
- [Standard, Android RKP and factory artifacts](../docs/reference-deployments.md#cip-3).
- JWT/RSA work derives from Saleel's StealthNote / noir-jwt, under MIT; retain the implementation's attribution and license notices.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
