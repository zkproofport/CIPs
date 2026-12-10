---
cip: 1
title: Coinbase KYC Attestation
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Identity
created: 2026-02-13
updated: 2026-12-11
profile-version: 3
circuit-id: coinbase_attestation
credential-source: Coinbase signed EIP-1559 attestation transaction and signed status observation
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: Internal
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: coinbase-attestation-v2
  revision: f863434173489e402de18c70dedc6cef651b2dea
requires: []
---

# CIP-1: Coinbase KYC Attestation


## Abstract

CIP-1 profile 3 lets a wallet prove its Coinbase KYC attestation and authorize an application request while keeping the wallet address private. It combines an authorized Coinbase transaction, a signed observation of an unrevoked attestation, and a wallet OPRF nullifier for scoped duplicate detection.

## Credential and predicate

The signed EIP-1559 transaction targets Coinbase's attester `0x357458739F90461b99789350868CD7CF330Dd7EE` on Base and calls `attestAccount(address)`, selector `0x56feed5e`. The verified-account schema is `0xf8b05c79f090979bf4a80270aba232dff11a10d9ca55c4f88de95317970f0de9`.

The circuit verifies the transaction signature and the recovered issuer's membership under public `signer_list_merkle_root`. Leaves are `keccak256(issuer_address[20])`; internal nodes hash the ordered 64-byte concatenation of their children, with a path of at most eight levels. The transaction's recipient wallet also signs the requested challenge or EIP-712 action.

A 225-byte status statement binds that wallet, schema, attester, UID, request digest and scope to public `attested_at`, with the revoked flag zero. The statement signer authenticates the credential's state at observation time. The [wallet request](../docs/verification-profiles.md#wallet-request-binding), [status observation](../docs/verification-profiles.md#wallet-status-observations) and [statement signer](../docs/verification-profiles.md#statement-signer-variants) sections are incorporated into this profile.

## Public inputs

<!-- abi: coinbase_attestation_v2 -->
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

The three request hashes identify the selected request mode. The Merkle root selects authorized transaction issuers. The four OPRF fields identify the evaluator key and context and publish the derived pseudonym. `attested_at` is the observation's Unix time in seconds.

## Private inputs

The witness contains the wallet address and secp256k1 key/signature, raw transaction and length, issuer Merkle path, 225-byte status statement and its signer witnesses, and the seven OPRF response/blinding fields. The transaction buffer holds up to 300 bytes. Signer variants use their corresponding certificate and assertion witnesses.

## Nullifier and acceptance

The [wallet OPRF construction](../docs/nullifiers.md#wallet-oprf) is normative. A consumer MUST verify the selected artifact, pin the issuer root and OPRF key, compare domain/scope and request hashes, and apply an observation-age policy. Nullifier reuse is handled by the application's duplicate store.

The wallet and UID stay private in the proof. The observer sees the credential it authenticates; evaluator and verifier visibility follow the shared privacy and OPRF rules.

## Compatibility

Profile 3 replaces profile 2's direct wallet hash with the OPRF construction and introduces its key/domain/scope fields. It requires new verification artifacts and a new nullifier namespace. The canonical ID remains `coinbase_attestation`. [Profile 2](https://github.com/zkproofport/CIPs/blob/423b5c63114c6afc1440e17ce1893796650b3bb9/CIPS/cip-1.md) remains the specification for earlier proofs.

## Reference implementation

- [Standard circuit](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/coinbase-attestation-v2/src/main.nr), with Android RKP and Android factory variants.
- [Shared Coinbase implementation](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/coinbase-v2-libs) and its tests cover transaction, status-binding and request checks.
- [Pinned ABIs, VKs and deployment records](../docs/reference-deployments.md#cip-1).

A conforming implementation preserves the predicate and consumer comparisons above; source organization and prover transport may differ.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
