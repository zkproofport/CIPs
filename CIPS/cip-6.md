---
cip: 6
title: Human Passport Score Predicate
authors:
  - ZKProofport (@zkproofport)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Qualification
created: 2026-11-01
updated: 2026-11-01
profile-version: 1
circuit-id: human_passport_score
credential-source: Human Passport signed EIP-712 scoreV2 attestation request
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: None
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: human-passport-score
  revision: b20a037fa01ca6dd30103f9fba5ce53d9150a47d
requires: []
---

# CIP-6: Human Passport Score Predicate

## Abstract

CIP-6 proves that a privately owned wallet is the recipient of a Human Passport scoreV2 request signed by an accepted issuer, with score at least a public threshold for a public scorer and expiration after public `now`. The wallet signs a challenge or optional EIP-712 action. The wallet, exact score, stamps and issuer request remain private witnesses.

## Motivation and Scope

Applications can require a score threshold without receiving the exact score, stamps or wallet. The cryptographic credential is the issuer-signed request used by `GitcoinVerifier.verifyAndAttest()`. This Draft specifies the implemented score predicate.

## Credential Source

The EIP-712 issuer domain is `GitcoinVerifier`, version `1`, with its chain ID and verifier contract. The signed object is a `PassportAttestationRequest` containing exactly one `MultiAttestationRequest` with exactly one `AttestationRequestData`, plus request nonce and fee. It binds schema, recipient, expiration, revocable flag, refUID, the full data hash and value.

The scoreV2 data layout is `bool passing_score, uint8 score_decimals, uint128 scorer_id, uint32 score, uint32 threshold, tuple(string provider, uint256 score)[] stamps`. The circuit requires four decimals and the stamps offset `0xc0`. It hashes the whole data blob, but does not interpret individual stamps.

## Trust Model

The consumer approves a Merkle root whose leaves bind all three of:

```text
leaf = keccak256(issuer_address[20] || passport_domain_separator[32] || schema_uid[32])
```

The verifier domain is the issuer's domain, separate from the optional user-action domain. Leaves are ordered and padded with zero hashes to a power of two; parents are `keccak256(left || right)`. Membership processes up to eight levels. The approved root determines which issuers, source deployments and schema encodings are trusted. Cryptographic assumptions are secp256k1, Keccak-256 and UltraHonk; no device/server statement signer is used.

The reference SDK pins root `0xea6d30773f6870aae6384b8aa91f9eb665c40719e13d98acd9afcbe3d79188c8` over eight production deployment leaves spanning Base, OP Mainnet, Arbitrum One, Linea, Scroll, Shape and zkSync Era. Its allowed scorers are 335 and Shape's 7922. These are reference deployment choices, not circuit constants. The complete leaf/domain/schema mapping is pinned in [core/circuits.ts](https://github.com/zkproofport/proofport-app-sdk/blob/9646243b5b8c87e170f74468f115fe7cd13a5976/packages/core/src/circuits.ts). Source credential chains and proof-verification chains are distinct.

## Statement / Predicate

1. The private wallet derives from the supplied public key and signed the challenge or EIP-712 action under the [shared exclusive modes](../docs/verification-profiles.md#wallet-request-signatures).
2. The score data has length 192–10,240 bytes, canonical padding for its static head, four decimals and stamps offset `0xc0`.
3. A valid issuer signature covers the one-entry request whose recipient is that same wallet and whose data hash covers the full score data.
4. The issuer, issuer domain and schema belong to the approved public root.
5. The data's scorer equals public `scorer_id`, its score is at least `min_score`, and `now < expiration_time`.
6. The public nullifier is derived from wallet, circuit tag and scope.

The issuer's `passing_score` and `threshold` are decoded but not used as the public threshold predicate. A zero `expiration_time` is refused by the comparison, rather than treated as never expiring.

## Public Inputs

Reference ABI: **195 field elements**, in this order.

| Offset | Field | Type | Meaning |
|---:|---|---|---|
| 0 | `signal_hash` | `[u8; 32]` | Challenge, or zero in action mode |
| 32 | `domain_separator` | `[u8; 32]` | User-action EIP-712 domain, or zero |
| 64 | `action_hash` | `[u8; 32]` | User-action hashStruct, or zero |
| 96 | `signer_list_merkle_root` | `[u8; 32]` | Issuer/domain/schema root |
| 128 | `scope` | `[u8; 32]` | Application context |
| 160 | `nullifier` | `[u8; 32]` | Wallet/circuit/scope pseudonym |
| 192 | `min_score` | `u32` | Score units of `10^-4`; 20 points = 200000 |
| 193 | `scorer_id` | `Field` | Matches the private data's uint128 scorer |
| 194 | `now` | `u64` | Reference time, Unix seconds |

## Private Inputs

| Field | Type / role |
|---|---|
| `user_address`, `user_signature` | `[u8; 20]`, `[u8; 64]` |
| `user_pubkey_x`, `user_pubkey_y` | `[u8; 32]` each |
| `passport_domain_separator`, `schema_uid` | `[u8; 32]` each |
| `expiration_time`, `revocable` | `u64`, `bool` |
| `ref_uid`, `attestation_value`, `request_nonce`, `request_fee` | `[u8; 32]` each |
| `score_data`, `score_data_len` | `[u8; 10240]`, `u32` |
| `issuer_signature`, `issuer_pubkey_x`, `issuer_pubkey_y` | `[u8; 64]`, `[u8; 32]`, `[u8; 32]` |
| `issuer_merkle_proof` | `[[u8; 32]; 8]` |
| `issuer_leaf_index`, `issuer_merkle_depth` | `u32` each |

## Nullifier and Domain Separation

```text
circuit_tag = keccak256(utf8("human_passport_score"))
nullifier   = keccak256(keccak256(user_address[20] || circuit_tag[32]) || scope[32])
```

Score, scorer, issuer deployment, request, time and threshold do not alter the nullifier for a fixed wallet and scope. The identifier represents a wallet within the circuit and scope; shared [privacy and linkability semantics](../docs/verification-profiles.md#privacy-and-linkability) apply.

## Freshness and Revocation

The circuit proves validity at the supplied `now`. The verifier MUST bound this against its own clock. The reference SDK permits at most 900 seconds of age and 300 seconds of future skew.

The credential is evaluated as a signed request with its own expiration. Current revocation status, selection of the latest score and on-chain submission are outside this predicate. Each signed request remains independently provable through its validity window.

## Verification Logic and Conformance

The prover MUST establish the predicate and preserve the ABI and nullifier. A consumer MUST approve the issuer root and scorer, compare `min_score` with its requested threshold, check scope and the signed request, enforce its time and replay policy, and verify against its approved VK/verifier. The circuit permits a zero threshold; the reference SDK refuses zero and accepts positive thresholds with at most four decimals that fit a u32. Acceptance for a specific request includes the requested-threshold comparison.

The reference SDK checks its scorer allowlist and compares the threshold when `minScore` is supplied. An application requiring one particular scorer MUST compare that value itself. See [humanPassportPolicy.ts](https://github.com/zkproofport/proofport-app-sdk/blob/9646243b5b8c87e170f74468f115fe7cd13a5976/packages/core/src/humanPassportPolicy.ts) and [shared consumer requirements](../docs/verification-profiles.md#consumer-verification).

## Supported Formats and Profile Scope

The reference supports one request containing one entry, four score decimals and up to 10,240 bytes of score data. The approved root selects the issuer, source deployment and schema; the issuer's scoring policy supplies the credential's meaning. The freshness section defines which credential state is evaluated. Repeated threshold queries can narrow the inferred score; wallet matching and external-prover visibility follow the shared [privacy semantics](../docs/verification-profiles.md#privacy-and-linkability).

## Reference Implementation

- Revision: [b20a037fa01ca6dd30103f9fba5ce53d9150a47d](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d).
- Circuit: [human-passport-score/src/main.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/human-passport-score/src/main.nr).
- Packages, VK SHA-256 hashes and recorded deployments: [reference deployments](../docs/reference-deployments.md#cip-6).
- Proof encoding and build versions: [verification profiles](../docs/verification-profiles.md#proof-encoding-and-artifact-identity).

## Test Vectors

Acceptance and real-issuer checks: [scripts/human-passport/acceptance.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/human-passport/acceptance.sh); fixture generation: [scripts/human-passport/generate-fixtures.js](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/human-passport/generate-fixtures.js); mutation checks: [scripts/human-passport/mutation-check.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/human-passport/mutation-check.sh). Core predicate code is in [human-passport-libs/src/issuer.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/human-passport-libs/src/issuer.nr) and [human-passport-libs/src/request.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/human-passport-libs/src/request.nr).

The linked sources provide reproducible fixtures and verification cases. Synthetic test anchors are scoped to those fixtures; deployments use the approved anchors for their profile.

## Security Review

`None`. Review status follows the definitions in [CIP-0](cip-0.md#independent-metadata).

## Attribution

Human Passport supplies the issuer request format and score credential. The ZKProofport circuit and this proposal adapt that credential into a private threshold proof.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
