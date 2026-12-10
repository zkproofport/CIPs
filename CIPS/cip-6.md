---
cip: 6
title: Human Passport Score Predicate
authors:
  - ZKProofport (@zkproofport)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Qualification
created: 2026-11-01
updated: 2026-12-11
profile-version: 2
circuit-id: human_passport_score
credential-source: Human Passport signed EIP-712 scoreV2 attestation request
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: None
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: human-passport-score
  revision: f863434173489e402de18c70dedc6cef651b2dea
requires: []
---

# CIP-6: Human Passport Score Predicate


## Abstract

CIP-6 profile 2 proves that a privately controlled wallet has a Human Passport score meeting an application's threshold. It authenticates the issuer-signed score request and its expiration, binds a wallet challenge or typed action, and publishes an OPRF nullifier. The exact score, stamps and wallet remain private.

## Credential and predicate

The credential is a signed EIP-712 request for `GitcoinVerifier.verifyAndAttest()`. Its domain is `GitcoinVerifier`, version `1`, with chain ID and verifier contract. The PassportAttestationRequest contains exactly one MultiAttestationRequest with exactly one AttestationRequestData, plus request nonce and fee. Its signature binds schema, recipient, expiration, revocable flag, refUID, full data hash and value.

Issuer authorization uses leaves:

    keccak256(issuer_address[20] || passport_domain_separator[32] || schema[32])

Ordered Keccak-256 parent hashes produce public `signer_list_merkle_root`. The recovered signer must belong to that tree. Binding the domain and schema in the leaf selects the accepted issuer configuration.

The scoreV2 data has a 192-byte ABI head and a total bound of 10,240 bytes. The circuit checks static-field padding, decimals = 4 and stamps offset = 0xc0. It requires:

- the request recipient equals the wallet signing the application request;
- decoded score is at least `min_score`;
- decoded scorer equals public `scorer_id`; and
- `now < expirationTime`.

Thresholds use four decimal places: a score of 20 corresponds to `min_score = 200000`. Signed passing-score and issuer-threshold fields are decoded; the predicate uses the consumer's public threshold. Zero expiration does not satisfy the time comparison.

## Public inputs

<!-- abi: human_passport_score -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `signal_hash` | `[u8; 32]` | 32 |
| 32 | `domain_separator` | `[u8; 32]` | 32 |
| 64 | `action_hash` | `[u8; 32]` | 32 |
| 96 | `signer_list_merkle_root` | `[u8; 32]` | 32 |
| 128 | `oprf_key_hash` | `Field` | 1 |
| 129 | `domain` | `Field` | 1 |
| 130 | `scope` | `Field` | 1 |
| 131 | `nullifier` | `Field` | 1 |
| 132 | `min_score` | `u32` | 1 |
| 133 | `scorer_id` | `Field` | 1 |
| 134 | `now` | `u64` | 1 |
<!-- /abi -->

Total: **135 public fields**. Arrays and scalars follow the [shared ABI encoding](../docs/verification-profiles.md#proof-interface).

Request hashes follow [wallet request binding](../docs/verification-profiles.md#wallet-request-binding). The four OPRF fields follow the [wallet OPRF specification](../docs/nullifiers.md#wallet-oprf). `now` is Unix seconds and the consumer checks it against its clock.

## Private inputs

The witness contains the wallet key/signature, issuer key/signature and membership path, EIP-712 request fields and score data, and OPRF response/blinding fields. Stamps remain part of the authenticated data without being disclosed.

## Verification

Consumers MUST verify the selected artifact; compare issuer root, OPRF key, domain/scope and request hashes; require the requested minimum score and scorer; and enforce a clock policy for `now`. The proof authenticates the issuer-signed request through its own expiration. A newer score or on-chain submission is not required by this predicate.

The pinned SDK reference root is `0xebafaf92d62644b16a0d4cdffb25c0fa8b911d760fc4efb5ae3965487b0072f5`, with six configurations: Base (8453), OP Mainnet (10), Arbitrum (42161), Linea (59144), Scroll (534352) and zkSync Era (324). The current supported scorer is **335**. These are reference deployment choices; an independent deployment publishes its accepted root and scorer policy.

## Compatibility and references

Profile 2 replaces the earlier direct wallet nullifier with OPRF fields and requires new proof artifacts and duplicate namespaces. The canonical ID remains `human_passport_score`. [Profile 1](https://github.com/zkproofport/CIPs/blob/423b5c63114c6afc1440e17ce1893796650b3bb9/CIPS/cip-6.md) retains the prior statement and reference configuration.

- [Circuit](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/human-passport-score/src/main.nr).
- [Issuer, score decoder and tests](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/human-passport-libs).
- [Reference artifacts](../docs/reference-deployments.md#cip-6).

Conforming implementations preserve the signed-request predicate and consumer comparisons above.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
