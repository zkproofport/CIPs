---
cip: 4
title: GIWA Dojang Verified Address Proof
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Identity
created: 2026-08-07
updated: 2026-11-01
profile-version: 2
circuit-id: giwa_attestation
credential-source: GIWA Sepolia test MockGiwaAttester signed transaction
circuit-language: Noir
proof-system: UltraHonk
implementation-status: PoC
security-review: None
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: giwa-attestation
  revision: b20a037fa01ca6dd30103f9fba5ce53d9150a47d
requires: []
---

# CIP-4: GIWA Dojang Verified Address Proof

## Abstract

CIP-4 profile 2 is a testnet PoC proving control of a wallet named by an authorized transaction to GIWA Sepolia's `MockGiwaAttester`. It supports a challenge or EIP-712 action and a wallet/circuit/scope nullifier. Production Dojang issuer and credential-state semantics remain outside this Draft.

## Motivation and Scope

The profile records the current testnet proof semantics for applications that want a verified-address predicate without receiving the credential-linked wallet or raw transaction. Its scope is the GIWA Sepolia mock-attester integration.

## Credential Source

The target is `MockGiwaAttester` at `0x6646d970499BBeD728636823A5A7e551E811b414` on GIWA Sepolia, chain ID 91342. Its `attestAccount(address)` selector is `0x56feed5e`; the mock writes through EAS at `0x4200000000000000000000000000000000000021`.

The proof validates the signed transaction's target and calldata. Credential-state policy is handled by the consuming application.

## Trust Model

The verifier trusts its approved test-attester signer root, the mock contract's issuance semantics, secp256k1, Keccak-256 and UltraHonk. Issuer leaves are `keccak256(address[20])`; binary parents are `keccak256(left || right)` with up to eight processed membership levels. Root governance and all required chain-state checks are external policies.

## Statement / Predicate

1. Derive the private wallet from its public key and verify its request signature under the [exclusive EIP-191/EIP-712 modes](../docs/verification-profiles.md#wallet-request-signatures).
2. Verify the private EIP-1559 transaction signature and signer membership under the public root.
3. Require the transaction to target the mock attester, call `attestAccount(address)` and name the same wallet.
4. Recompute the wallet/circuit/scope nullifier.

## Public Inputs

Reference ABI: **192 field elements**, in this order.

| Offset | Field | Type | Meaning |
|---:|---|---|---|
| 0 | `signal_hash` | `[u8; 32]` | EIP-191 challenge, or zero in action mode |
| 32 | `domain_separator` | `[u8; 32]` | EIP-712 domain, or zero |
| 64 | `action_hash` | `[u8; 32]` | EIP-712 hashStruct, or zero |
| 96 | `signer_list_merkle_root` | `[u8; 32]` | Approved test-attester root |
| 128 | `scope` | `[u8; 32]` | Application context |
| 160 | `nullifier` | `[u8; 32]` | Wallet/circuit/scope pseudonym |

## Private Inputs

`user_address` is `[u8; 20]`; `user_signature` is `[u8; 64]`; wallet and attester public-key coordinates are `[u8; 32]` each. `raw_transaction` is `[u8; 300]`, with `tx_length: u32`. The membership witness is `coinbase_signer_merkle_proof: [[u8; 32]; 8]`, `coinbase_signer_leaf_index: u32`, and `merkle_proof_depth: u32`.

The ABI retains `coinbase_attester_pubkey_x/y` and Coinbase-prefixed Merkle names as implementation identifiers, not descriptions of the GIWA issuer.

## Nullifier and Domain Separation

```text
circuit_tag = keccak256(utf8("giwa_attestation"))
nullifier   = keccak256(keccak256(user_address[20] || circuit_tag[32]) || scope[32])
```

The signal and action do not affect the nullifier. Duplicate tracking is application-specific. The identifier represents a wallet within a circuit and scope; shared [privacy and linkability semantics](../docs/verification-profiles.md#privacy-and-linkability) apply.

## Freshness and Revocation

This profile verifies a signed transaction. Transaction inclusion, finality and current EAS status are application-level checks; consumers apply the state and freshness policy required by their use case. Action replay protection belongs in the consumer's signed action schema and verification policy.

## Verification Logic and Conformance

A prover MUST satisfy the predicate and exact public-input/nullifier semantics. A consumer MUST select the approved testnet profile and verifier, compare the root, scope and signed request with its own policy, verify the proof and enforce action nonce/expiry rules where applicable. The [shared consumer requirements](../docs/verification-profiles.md#consumer-verification) apply. The resulting credential claim is scoped to the mock-attester testnet profile.

## Compatibility

The [historical profile-1 text](https://github.com/zkproofport/CIPs/blob/446ecec86fd06928aa4f38490218d935fbcdead3/CIPS/cip-4.md) had 128 public inputs and a signal-dependent nullifier. Profile 2 has 192 inputs, a different nullifier rule and different verifier artifacts. Existing proof and nullifier records require explicit version handling.

## Profile Scope

The reference profile specifies GIWA Sepolia's mock issuer and transaction semantics. A production profile would identify its issuer, attester, schema, EAS registry and credential-state policies separately. Request authorization and privacy semantics are described in the [shared profile](../docs/verification-profiles.md).

## Reference Implementation

- Revision: [b20a037fa01ca6dd30103f9fba5ce53d9150a47d](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d).
- Circuit: [giwa-attestation/src/main.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/giwa-attestation/src/main.nr).
- Packages, VK SHA-256 hashes and recorded deployments: [reference deployments](../docs/reference-deployments.md#cip-4).
- Proof encoding and build versions: [verification profiles](../docs/verification-profiles.md#proof-encoding-and-artifact-identity).

## Test Vectors

The pinned [reference directory](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/giwa-attestation) includes input-generation and verification scripts. Shared signature-mode tests are in [coinbase-libs/src/signed_message.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/coinbase-libs/src/signed_message.nr).

The linked sources provide reproducible fixtures and verification cases. Synthetic test anchors are scoped to those fixtures; deployments use the approved anchors for their profile.

## Security Review

`None`. Review status follows the definitions in [CIP-0](cip-0.md#independent-metadata).

## Attribution

The reference implementation is maintained by ZKProofport.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
