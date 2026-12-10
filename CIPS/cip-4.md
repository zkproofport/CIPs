---
cip: 4
title: GIWA Dojang Verified Address Proof
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Identity
created: 2026-08-07
updated: 2026-12-11
profile-version: 3
circuit-id: giwa_attestation
credential-source: GIWA Sepolia MockGiwaAttester transaction and signed status observation
circuit-language: Noir
proof-system: UltraHonk
implementation-status: PoC
security-review: None
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: giwa-attestation-v2
  revision: f863434173489e402de18c70dedc6cef651b2dea
requires: []
---

# CIP-4: GIWA Dojang Verified Address Proof


## Abstract

CIP-4 profile 3 proves a GIWA verified-address attestation for a private wallet and binds it to an application request. The current source is the GIWA Sepolia MockGiwaAttester. A signed status observation checks revocation and expiration at a public time, and an OPRF nullifier provides scoped duplicate detection.

## Credential and predicate

The source chain is GIWA Sepolia, chain ID **91342**. The attester is `0x6646d970499BBeD728636823A5A7e551E811b414`, using EAS at `0x4200000000000000000000000000000000000021`. Its verified-address schema is `0xbda8dd64efa4c537514cfe4c96ab5d5f14a8ec0c9105b799b47a010e89c0c72d`.

The signed issuing transaction calls `attestAccount(address)` (`0x56feed5e`) and identifies the same wallet that signs the requested challenge or typed action. The transaction issuer belongs to the public Merkle root: leaf Keccak-256 of its 20-byte address, ordered Keccak-256 parent hashes, maximum depth eight.

A 233-byte status observation binds wallet, schema, attester, UID, observation time, request digest and scope. It requires an unrevoked record and expiration zero or later than `attested_at`. The [wallet request](../docs/verification-profiles.md#wallet-request-binding), [status statement](../docs/verification-profiles.md#wallet-status-observations), [signer variants](../docs/verification-profiles.md#statement-signer-variants) and [wallet OPRF](../docs/nullifiers.md#wallet-oprf) rules are normative.

## Public inputs

<!-- abi: giwa_attestation_v2 -->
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
| 132 | `attested_at` | `u64` | 1 |
<!-- /abi -->

Total: **133 public fields**. Arrays and scalars follow the [shared ABI encoding](../docs/verification-profiles.md#proof-interface).

The root selects authorized mock-attester transaction issuers. Request hashes bind wallet authorization; the OPRF fields bind the evaluator and context. `attested_at` is the signed observation time in Unix seconds.

## Private inputs

The wallet, request signature, signed transaction, issuer membership proof, status statement and signature/certificate witnesses, and OPRF answer remain private. The status signer authenticates the external EAS state and its association with the wallet.

## Verification

A conforming consumer verifies the selected artifact, pins the expected issuer root and OPRF key, compares domain/scope and request hashes, and checks observation age against its clock. It records nullifiers when duplicate prevention is required.

This profile identifies the testnet mock credential precisely. A production issuer with different source parameters is a separate profile change, with its own artifacts and trust configuration.

## Compatibility and references

Profile 3 adds authenticated status and expiration handling to the earlier GIWA profile, adopts OPRF nullifiers and provides three statement-signer variants. The canonical ID remains `giwa_attestation`; the package family is now `giwa-attestation-v2`. New artifacts and a new nullifier namespace are required. [Profile 2](https://github.com/zkproofport/CIPs/blob/423b5c63114c6afc1440e17ce1893796650b3bb9/CIPS/cip-4.md) describes the earlier transaction-only profile.

- [Standard circuit](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/giwa-attestation-v2/src/main.nr).
- [GIWA transaction and status library](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/giwa-v2-libs).
- [Acceptance, fixture and mutation scripts](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/scripts/giwa-v2).
- [Variant artifacts and deployment records](../docs/reference-deployments.md#cip-4).

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
