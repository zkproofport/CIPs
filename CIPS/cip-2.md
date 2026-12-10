---
cip: 2
title: Coinbase Country Predicate
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Identity
created: 2026-02-13
updated: 2026-12-11
profile-version: 3
circuit-id: coinbase_country_attestation
credential-source: Coinbase signed country transaction and signed status observation
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: Internal
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: coinbase-country-attestation-v2
  revision: f863434173489e402de18c70dedc6cef651b2dea
requires: [1]
---

# CIP-2: Coinbase Country Predicate


## Abstract

CIP-2 profile 3 proves that a Coinbase-attested country satisfies an application's inclusion or exclusion list. The country and credential-linked wallet remain private. A signed status observation authenticates the country attestation, and a wallet OPRF nullifier supports scoped duplicate detection.

## Credential and predicate

This profile incorporates [CIP-1 profile 3](cip-1.md)'s issuer membership, wallet request signature, statement signers and OPRF rules, with the following country-specific statement.

The Coinbase attester is `0x357458739F90461b99789350868CD7CF330Dd7EE`. The signed transaction calls `attestCountry(uint256)`, selector `0x0a225248`, with calldata:

    selector[4] || padding[10] || country[2] || wallet[20]

The schema is `0x1801901fabd0e6189356b4fb52bb0ab855276d84f7ec140839fbd1f6801ca065`. The 227-byte status statement appends the same two country bytes to the [225-byte wallet observation](../docs/verification-profiles.md#wallet-status-observations). It binds the transaction and observed attestation to the same country and wallet.

The active public list has 1–10 two-byte entries. With `is_included = true`, the authenticated country MUST equal an active entry; with false it MUST equal none. The circuit compares bytes. The reference SDK uses uppercase two-letter country codes, zero-pads unused entries and compares the requested active country set and mode.

## Public inputs

<!-- abi: coinbase_country_attestation_v2 -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `signal_hash` | `[u8; 32]` | 32 |
| 32 | `domain_separator` | `[u8; 32]` | 32 |
| 64 | `action_hash` | `[u8; 32]` | 32 |
| 96 | `signer_list_merkle_root` | `[u8; 32]` | 32 |
| 128 | `country_list` | `[[u8; 2]; 10]` | 20 |
| 148 | `country_list_length` | `u32` | 1 |
| 149 | `is_included` | `bool` | 1 |
| 150 | `oprf_key_hash` | `Field` | 1 |
| 151 | `domain` | `Field` | 1 |
| 152 | `scope` | `Field` | 1 |
| 153 | `nullifier` | `Field` | 1 |
| 154 | `attested_at` | `u64` | 1 |
<!-- /abi -->

Total: **155 public fields**. Arrays and scalars follow the [shared ABI encoding](../docs/verification-profiles.md#proof-interface).

`country_list_length` identifies the active entries; the entire padded list is public. Request hashes, issuer root, OPRF fields and observation time have the semantics in CIP-1.

## Private inputs

The wallet, transaction, country, issuer membership path, 227-byte status statement, statement-signer witnesses and OPRF answer are private. The country is extracted from the authenticated transaction and matched with the status statement.

## Verification and privacy

Consumers MUST check the proof against the selected profile/variant, pin the issuer root and OPRF key, compare the requested country set and inclusion mode, compare domain/scope and request hashes, and enforce observation freshness. The [wallet OPRF specification](../docs/nullifiers.md#wallet-oprf) governs linkability and duplicate detection.

The proof reveals the policy and that it passed. A narrow public list may imply the country even though its bytes are private witnesses; applications choose the policy granularity they need.

## Compatibility and references

Profile 3 uses OPRF fields and a new nullifier namespace. It requires the current artifacts; the canonical ID remains `coinbase_country_attestation`. [Profile 2](https://github.com/zkproofport/CIPs/blob/423b5c63114c6afc1440e17ce1893796650b3bb9/CIPS/cip-2.md) describes older proofs.

- [Standard circuit and tests](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-attestation-v2).
- [Shared country implementation](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/coinbase-country-v2-libs).
- [Standard, Android RKP and factory artifacts](../docs/reference-deployments.md#cip-2).

Conformance requires the country predicate, authenticated bindings and consumer comparisons specified above.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
