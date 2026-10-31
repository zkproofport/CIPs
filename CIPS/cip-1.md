---
cip: 1
title: Coinbase KYC Attestation
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Identity
created: 2026-02-13
updated: 2026-11-01
profile-version: 2
circuit-id: coinbase_attestation
credential-source: Coinbase signed EIP-1559 attestation transaction and signed status observation
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: Internal
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: coinbase-attestation-v2
  revision: b20a037fa01ca6dd30103f9fba5ce53d9150a47d
requires: []
---

# CIP-1: Coinbase KYC Attestation

## Abstract

CIP-1 profile 2 proves control of a wallet named by an authorized Coinbase attestation transaction, and that an accepted statement signer reported that wallet's Coinbase KYC attestation unrevoked at public `attested_at`. It binds the wallet's signature to a challenge or EIP-712 action. The wallet, transaction, signatures and attestation UID are private witness data; the request hashes, issuer root, scope, nullifier and observation time are public.

## Motivation and Scope

Applications need evidence of a KYC-backed wallet without receiving the source transaction. Profile 2 adds a signed status observation, optional typed action authorization and a nullifier that is stable per wallet, circuit and scope.

## Credential Source

The transaction targets Coinbase's attester `0x357458739F90461b99789350868CD7CF330Dd7EE` and calls `attestAccount(address)`, selector `0x56feed5e`. The status statement names the Coinbase Verified Account schema `0xf8b05c79f090979bf4a80270aba232dff11a10d9ca55c4f88de95317970f0de9` on Base.

## Trust Model

The verifier accepts an authorized Coinbase transaction-signer Merkle root, Coinbase's issuance semantics, and the configured status-statement signer profile. The root's leaves are `keccak256(signer_address[20])`; parents are `keccak256(left[32] || right[32])` with path direction selected by leaf-index bits, at most eight processed levels.

The [shared signer profiles](../docs/verification-profiles.md#statement-signer-variants) are normative for the reference profile. `standard` accepts either the pinned Apple App Attest chain or the pinned server P-256 key, with the choice private. `android` and `android_factory` use separate circuits and verifiers. Accepted observers perform the credential lookup; the circuit authenticates their signed observation. Soundness also relies on secp256k1, the selected signer's cryptography, Keccak-256, SHA-256 and UltraHonk.

## Statement / Predicate

A valid proof establishes that:

1. The private wallet address is derived from the supplied secp256k1 public key, which signed the request using the [exclusive EIP-191/EIP-712 modes](../docs/verification-profiles.md#wallet-request-signatures).
2. A private EIP-1559 transaction has a valid signature under a key whose address belongs to the public issuer root.
3. The transaction targets the Coinbase attester, invokes `attestAccount(address)`, and names that wallet.
4. An accepted signer signed the [225-byte status statement](../docs/verification-profiles.md#coinbase-status-statements), with this circuit's tag, wallet, public time, KYC schema, attester, `revoked = 0`, wallet-signed request digest and scope.
5. The public nullifier equals the derivation below.

The statement signature covers the attestation UID. Associating that UID with the observed credential is the statement signer's responsibility.

## Public Inputs

The following order is the reference ABI: **193 field elements**, one per byte except the scalar time.

| Offset | Field | Type | Meaning |
|---:|---|---|---|
| 0 | `signal_hash` | `[u8; 32]` | EIP-191 challenge; zero in action mode |
| 32 | `domain_separator` | `[u8; 32]` | EIP-712 domain; zero in challenge mode |
| 64 | `action_hash` | `[u8; 32]` | EIP-712 hashStruct; zero in challenge mode |
| 96 | `signer_list_merkle_root` | `[u8; 32]` | Authorized Coinbase transaction signers |
| 128 | `scope` | `[u8; 32]` | Application context |
| 160 | `nullifier` | `[u8; 32]` | Wallet/circuit/scope pseudonym |
| 192 | `attested_at` | `u64` | Status observation time, Unix seconds |

## Private Inputs

| Field | Type / role |
|---|---|
| `user_address` | `[u8; 20]` |
| `user_signature` | `[u8; 64]`, secp256k1 `r || s` |
| `user_pubkey_x`, `user_pubkey_y` | `[u8; 32]` each |
| `raw_transaction`, `tx_length` | `[u8; 300]` and `u32`; padded transaction and actual length |
| `coinbase_attester_pubkey_x`, `coinbase_attester_pubkey_y` | `[u8; 32]` each; transaction signer key |
| `coinbase_signer_merkle_proof` | `[[u8; 32]; 8]` |
| `coinbase_signer_leaf_index`, `merkle_proof_depth` | `u32` each; membership witness |
| `client_data` | `[u8; 225]`, signed status statement |
| Statement signer witness | Signature and certificate/verdict inputs for the selected [variant](../docs/verification-profiles.md#statement-signer-variants) |

Exact variant-specific witness names, sizes and order are defined by each pinned package ABI linked in the deployment snapshot.

## Nullifier and Domain Separation

```text
circuit_tag = keccak256(utf8("coinbase_attestation"))
nullifier   = keccak256(keccak256(user_address[20] || circuit_tag[32]) || scope[32])
```

The tag is compiled in. Signal, action, observation time and signer variant do not change the nullifier. This establishes one value per wallet/circuit/scope. Applications manage nullifier storage and duplicate detection. [Privacy and linkability](../docs/verification-profiles.md#privacy-and-linkability) describes the identifier semantics.

## Freshness and Revocation

The circuit authenticates `revoked = 0` at the signed observation time. The verifier MUST apply its clock and freshness policy when accepting that observation; later state changes are handled through a new observation. The reference SDK allows times no more than 900 seconds old or 300 seconds ahead; these are deployment policy values, not circuit constraints.

## Verification Logic and Conformance

A conforming prover MUST establish the predicate and preserve the public/private input and nullifier semantics. A conforming consumer MUST select an approved profile/variant and VK or verifier, check the issuer root, expected scope and request digest, enforce freshness and application replay policy, and verify the proof. The verifier or VK MUST come from the consumer's approved configuration. See [consumer requirements](../docs/verification-profiles.md#consumer-verification).

## Compatibility

This profile supersedes the [historical profile-1 text](https://github.com/zkproofport/CIPs/blob/446ecec86fd06928aa4f38490218d935fbcdead3/CIPS/cip-1.md). The old `coinbase-attestation` package remains historical source: its 128-input proof has no signed status observation. The canonical integration ID remains `coinbase_attestation`, while the current standard package is `coinbase-attestation-v2`.

Public-input layout, witness, VK, verifier and nullifier derivation change. Consumers identify v1 and v2 separately. Existing identity/nullifier records are migrated using an explicit association policy because the derivations differ.

## Profile Scope

The credential-state evidence is a signed observation. Transaction inclusion, finality and EAS storage proofs are outside this profile. EIP-712 action contents, nonce and expiry are defined and checked by the consumer. The nullifier identifies a wallet within a circuit and scope; shared [privacy and linkability semantics](../docs/verification-profiles.md#privacy-and-linkability) cover candidate matching and data visible to provers and observers.

## Reference Implementation

- Revision: [b20a037fa01ca6dd30103f9fba5ce53d9150a47d](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d).
- Circuit: [coinbase-attestation-v2/src/main.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/coinbase-attestation-v2/src/main.nr).
- Packages, VK SHA-256 hashes and recorded deployments: [reference deployments](../docs/reference-deployments.md#cip-1).
- Proof encoding and build versions: [verification profiles](../docs/verification-profiles.md#proof-encoding-and-artifact-identity).

## Test Vectors

Fixture generation: [scripts/coinbase-attestation-v2/make-fixtures.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/coinbase-attestation-v2/make-fixtures.sh); real-anchor checks: [scripts/coinbase-attestation-v2/real-anchors-check.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/coinbase-attestation-v2/real-anchors-check.sh); mutation checks: [scripts/coinbase-attestation-v2/mutation-check.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/coinbase-attestation-v2/mutation-check.sh). Variant signer tests are linked in the shared profile.

The linked sources provide reproducible fixtures and verification cases. Synthetic test anchors are scoped to those fixtures; deployments use the approved anchors for their profile.

## Security Review

`Internal`. Review status follows the definitions in [CIP-0](cip-0.md#independent-metadata).

## Attribution

CIP-1 was introduced by hsy822. The reference implementation is maintained by ZKProofport.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
