---
cip: 3
title: OIDC Domain Attestation
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Qualification
created: 2026-02-13

credential-source: Google Workspace or Microsoft 365 OIDC ID token
circuit-language: Noir
proof-system: UltraHonk

implementation-status: Reference
security-review: Internal

reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: oidc-domain-attestation
  revision: 28bbc303e04b732eb612d419b44dfd39d8a38a9a
requires: []
original-work: StealthNote by Saleel, MIT License
---

# CIP-3: OIDC Domain Attestation

## Abstract

CIP-3 specifies a proof that a Google Workspace or Microsoft 365 OIDC ID token contains a verified email whose private address ends in a public organization domain. The proof validates the JWT's RSA-2048 signature against a public modulus, keeps the email and JWT private, and exposes the domain, provider identifier, scope, and nullifier.

## Motivation

An application may need organization-membership evidence without collecting a person's email address or full OIDC token. This CIP defines the proof semantics independently of sign-in UI, transport, SDK, and application-specific access policy.

## Scope

The current profile covers:

- Google Workspace (`provider = 0`) using `email_verified: true`;
- Microsoft 365 (`provider = 1`) using `xms_edov: true`;
- RSA-2048 JWT signature verification using partial SHA-256;
- exact email-domain matching; and
- an email-derived scope-bound nullifier.

## Non-goals

This CIP does not define OIDC login, OAuth client configuration, provider key discovery, organization authorization policy, or employee lifecycle management. The current circuit does not validate all standard JWT claims and does not bind a fresh application challenge.

## Credential Source

The credential is an OIDC `id_token` JWT signed by a Google or Microsoft RSA key. The private token contains an email claim and provider-specific email-verification claim. The public provider value selects which verification claim the circuit requires.

## Trust Model

A verifier trusts:

1. Google or Microsoft to issue accurate email and verification claims;
2. the application to authorize the public RSA modulus as a current signing key for the selected provider;
3. the application's interpretation of the public organization domain;
4. RSA-2048, SHA-256, Keccak-256, and UltraHonk soundness; and
5. any freshness, audience, issuer, nonce, and key-rotation policy applied outside the current circuit.

The circuit verifies a signature under the supplied modulus. It does not itself prove that the modulus belongs to the selected provider.

## Statement / Predicate

A valid proof establishes that:

1. the private JWT signature verifies under `pubkey_modulus_limbs`;
2. `provider` is Google (`0`) or Microsoft (`1`);
3. the token contains `email_verified: true` for Google or `xms_edov: true` for Microsoft;
4. the private `email` claim ends exactly in `@` followed by the public `domain`; and
5. `nullifier = keccak256(keccak256(email) || scope)`.

## Public Inputs

| Field | Type | Semantics |
|---|---|---|
| `pubkey_modulus_limbs` | `[u128; 18]` | RSA-2048 modulus in the reference limb encoding |
| `domain` | `BoundedVec<u8, 64>` | Organization domain proven by exact suffix matching |
| `scope` | `[u8; 32]` | Application-defined domain separator |
| `nullifier` | `[u8; 32]` | Email-derived scoped pseudonym |
| `provider` | `u8` | `0` for Google, `1` for Microsoft |

## Private Inputs

| Field | Type | Semantics |
|---|---|---|
| `partial_data` | `BoundedVec<u8, 768>` | JWT `header.payload` suffix used by partial SHA verification |
| `partial_hash` | `[u32; 8]` | SHA-256 state for the preceding JWT bytes |
| `full_data_length` | `u32` | Full signed-data length |
| `base64_decode_offset` | `u32` | Alignment offset for payload decoding |
| `redc_params_limbs` | `[u128; 18]` | RSA reduction parameters |
| `signature_limbs` | `[u128; 18]` | JWT RSA signature limbs |

The email and provider verification claim are parsed from private JWT data rather than supplied as separate public fields.

## Nullifier and Domain Separation

```text
email_hash = keccak256(email)
nullifier  = keccak256(email_hash || scope)
```

For a stable email and scope, the nullifier is stable. Different scopes produce different nullifiers, reducing direct cross-application linkability. The public domain and provider can still identify a cohort, and applications can create linkability through their own metadata.

The application decides how duplicate nullifiers are tracked or rejected. No storage contract is normative.

## Freshness and Revocation

The current circuit does not validate `iss`, `aud`, `exp`, `iat`, `nonce`, or a fresh application challenge. It also does not verify that the public RSA modulus remains in the provider's active key set. A conforming deployment profile MUST define how acceptable provider keys and token freshness are established; those policy mechanisms are outside the current reference circuit.

## Verification Logic

1. Continue SHA-256 from the private partial state and verify the RSA signature.
2. Select and require the provider-specific email verification claim.
3. Extract the private email and locate its final domain delimiter.
4. require the email to end exactly with the public domain.
5. recompute and compare the scoped nullifier.

## Conformance

A conforming implementation MUST preserve the private email and token semantics, exact public-domain predicate, provider-specific verification claim, and nullifier derivation. A deployment MUST separately define trusted provider keys. The linked Noir circuit is informative and non-normative.

## Reference Implementation

- **Repository:** [`zkproofport/circuits`](https://github.com/zkproofport/circuits)
- **Path:** [`oidc-domain-attestation`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/oidc-domain-attestation)
- **Revision:** [`28bbc303e04b732eb612d419b44dfd39d8a38a9a`](https://github.com/zkproofport/circuits/commit/28bbc303e04b732eb612d419b44dfd39d8a38a9a)

The reference implementation adapts the partial-SHA JWT verification approach from [StealthNote](https://github.com/saleel/stealthnote) and the [`noir-jwt`](https://github.com/saleel/noir-jwt) library.

## Verifier Interface

The generated EVM verifier exposes `verify(bytes proof, bytes32[] publicInputs) returns (bool)`. For the pinned Noir ABI, fields are flattened in declaration order: `pubkey_modulus_limbs`, `domain`, `scope`, `nullifier`, and `provider`.

## Reference Deployments

| Network | Chain ID | Verifier | Source |
|---|---:|---|---|
| Ethereum Sepolia | 11155111 | `0x07121eb50b2ebe1675e7cb96c84b580a3ff6589e` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployOidcDomainAttestation.s.sol/11155111/run-latest.json) |
| Base Sepolia | 84532 | `0x27afdea349f247cf698f97fdfab59e1bf8bd0550` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployOidcDomainAttestation.s.sol/84532/run-latest.json) |
| Base Mainnet | 8453 | `0x9677ba46ad226ce8b3c4517d9c0143e4d458beae` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployOidcDomainAttestation.s.sol/8453/run-latest.json) |

Reference deployments are provided for reproducibility and interoperability. Deployment does not imply an external security audit.

## Test Vectors

The reference directory includes input-generation and provider test scripts. No standalone CIP conformance vector is currently published.

## Security Considerations

- The verifier must bind each accepted RSA modulus to the selected provider and update that policy during key rotation.
- Without circuit-enforced time and audience claims, a valid proof may derive from a token that an application would otherwise consider stale or intended for another client.
- Partial SHA preprocessing must be implemented exactly; inconsistent offsets or lengths can invalidate the intended parsing assumptions.
- A stable nullifier is linkable within a scope.
- The public domain and provider reveal organization-level information even though the email remains private.

## Known Limitations

- Only Google Workspace and Microsoft 365 claim profiles are implemented.
- The circuit has no application challenge and does not enforce standard JWT freshness, issuer, audience, or nonce claims.
- Provider-key authorization and revocation are external policy requirements.
- Email changes produce a different nullifier and may not reflect organization departure immediately.

## Security Review

`Internal`. No external audit or formal verification is documented for the ZKProofport adaptation. Attribution to prior work does not imply that this circuit was externally audited.

## Attribution

The core JWT RSA verification, partial-SHA approach, and email-domain construction build on [StealthNote](https://github.com/saleel/stealthnote) by [Saleel](https://github.com/saleel), released under the MIT License. The reference implementation adds Microsoft 365 claim handling and an email-derived scope-bound nullifier. The CIP was introduced by `hsy822`.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
