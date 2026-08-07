---
cip: 1
title: Coinbase KYC Attestation
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Identity
created: 2026-02-13

credential-source: Coinbase Verified Account / signed EIP-1559 attestation transaction
circuit-language: Noir
proof-system: UltraHonk

implementation-status: Reference
security-review: Internal

reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: coinbase-attestation
  revision: 28bbc303e04b732eb612d419b44dfd39d8a38a9a
requires: []
---

# CIP-1: Coinbase KYC Attestation

## Abstract

CIP-1 specifies a proof that the prover controls an Ethereum address named by a Coinbase Verified Account attestation transaction, while keeping that address, transaction, user public key, and attester signature private. The verifier learns the application challenge, authorized-signer root, scope, nullifier, and whether the proof is valid.

The current construction validates a signed EIP-1559 transaction and its calldata. It does not independently prove that the transaction was included on-chain or that the underlying attestation remains unrevoked.

## Motivation

Applications may need to condition access or participation on a Coinbase KYC-backed account without receiving the credential-linked address or raw attestation transaction. This specification defines that predicate independently of any app, SDK, prover, or nullifier registry.

## Scope

This CIP defines:

- ownership of the attested Ethereum address;
- validation of the attestation transaction signature and authorized signer;
- validation of the target contract, function selector, and subject address;
- public challenge, signer-root, scope, and nullifier semantics; and
- a common EVM verifier interface.

## Non-goals

This CIP does not:

- define Coinbase's issuance policy;
- prove transaction inclusion, finality, attestation freshness, or revocation state;
- prescribe application-level nullifier storage;
- establish one-natural-person uniqueness; or
- require ZKProofport software.

## Credential Source

The reference profile uses a Coinbase Verified Account attestation encoded as an EIP-1559 transaction sent to the Coinbase attester contract at `0x357458739F90461b99789350868CD7CF330Dd7EE`. The calldata selector is `0x56feed5e` for `attestAccount(address)`.

## Trust Model

A verifier trusts:

1. the application-supplied Merkle root as the authorized Coinbase signer set;
2. the configured attester contract address and calldata semantics;
3. Coinbase's issuance policy for transactions signed by an authorized signer;
4. secp256k1 ECDSA, Keccak-256, and UltraHonk soundness; and
5. the application to apply any required chain-inclusion, freshness, or revocation policy outside the current circuit.

The circuit verifies signer membership against the public root but does not establish who constructed or updated that root.

## Statement / Predicate

A valid proof establishes that:

1. `user_pubkey_x` and `user_pubkey_y` derive `user_address`;
2. the user signed the public `signal_hash` using the corresponding key;
3. the private EIP-1559 transaction has a valid signature under a signer whose address is included in `signer_list_merkle_root`;
4. the transaction targets the configured Coinbase attester contract;
5. its calldata invokes `attestAccount(address)` and names `user_address`; and
6. the public nullifier is derived from `user_address`, `signal_hash`, and `scope` as specified below.

## Public Inputs

| Field | Type | Semantics |
|---|---|---|
| `signal_hash` | `[u8; 32]` | Application challenge signed by the prover |
| `signer_list_merkle_root` | `[u8; 32]` | Root of the verifier-approved signer set |
| `scope` | `[u8; 32]` | Application-defined domain, conventionally `keccak256(scope_string)` |
| `nullifier` | `[u8; 32]` | Scoped pseudonymous value defined below |

## Private Inputs

| Field | Type | Semantics |
|---|---|---|
| `user_address` | `[u8; 20]` | Credential-linked Ethereum address |
| `user_signature` | `[u8; 64]` | User signature over the EIP-191 hash of `signal_hash` |
| `user_pubkey_x`, `user_pubkey_y` | `[u8; 32]` each | User secp256k1 public key coordinates |
| `raw_transaction` | `[u8; 300]` | Zero-padded EIP-1559 attestation transaction |
| `tx_length` | `u32` | Actual encoded transaction length |
| `coinbase_attester_pubkey_x`, `coinbase_attester_pubkey_y` | `[u8; 32]` each | Recovered transaction-signer public key coordinates |
| `coinbase_signer_merkle_proof` | `[[u8; 32]; 8]` | Signer-membership path |
| `coinbase_signer_leaf_index` | `u32` | Signer leaf index |
| `merkle_proof_depth` | `u32` | Active Merkle proof depth, at most 8 |

## Nullifier and Domain Separation

The reference formula is:

```text
user_secret = keccak256(user_address || signal_hash)
nullifier   = keccak256(user_secret || scope)
```

Because `signal_hash` is part of the derivation, the same address and scope can produce different nullifiers when the signal changes. An application that expects stable duplicate detection for an event MUST keep the relevant signal and scope stable or define an additional policy outside this CIP.

The consuming application decides how previously seen nullifiers are tracked or rejected. Possible implementations include an on-chain mapping, off-chain database, accumulator, or another application-specific registry. `ZKProofportNullifierRegistry` is not normative.

## Freshness and Revocation

The user signature binds the proof to `signal_hash`, but the circuit does not prove that the attestation transaction was mined, remains canonical, or has not been revoked. Applications requiring those properties MUST establish them separately and define acceptable challenge age, chain state, and signer-root update rules.

## Verification Logic

1. Derive the user address and verify the EIP-191 user signature.
2. Parse the EIP-1559 transaction and reconstruct its unsigned hash.
3. Verify its secp256k1 signature with the supplied signer public key.
4. Derive the signer address and verify its Merkle path against the public root.
5. Check the transaction target, selector, and attested address.
6. Recompute and compare the nullifier.

## Conformance

A conforming implementation MUST prove the statement above and preserve the public/private input and nullifier semantics defined by this CIP. The linked Noir circuit is a reference implementation and is not normative. Conformance does not require the ZKProofport app, SDK, relay, or hosted infrastructure.

## Reference Implementation

- **Repository:** [`zkproofport/circuits`](https://github.com/zkproofport/circuits)
- **Path:** [`coinbase-attestation`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/coinbase-attestation)
- **Revision:** [`28bbc303e04b732eb612d419b44dfd39d8a38a9a`](https://github.com/zkproofport/circuits/commit/28bbc303e04b732eb612d419b44dfd39d8a38a9a)

## Verifier Interface

The generated EVM reference verifier exposes:

```solidity
function verify(bytes calldata proof, bytes32[] calldata publicInputs)
    external
    view
    returns (bool);
```

For the pinned Noir ABI, semantic public inputs are flattened in declaration order: `signal_hash`, `signer_list_merkle_root`, `scope`, then `nullifier`.

## Reference Deployments

| Network | Chain ID | Verifier | Source |
|---|---:|---|---|
| Ethereum Sepolia | 11155111 | `0xcbc8e63ff92659e8b44cff117d33005bb669a018` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployCoinbaseAttestation.s.sol/11155111/run-latest.json) |
| Base Sepolia | 84532 | `0x0036b61dbfab8f3cfeef77dd5d45f7efbfe2035c` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployCoinbaseAttestation.s.sol/84532/run-latest.json) |
| Base Mainnet | 8453 | `0xf7ded73e7a7fc8fb030c35c5a88d40abe6865382` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployCoinbaseAttestation.s.sol/8453/run-latest.json) |

Reference deployments are provided for reproducibility and interoperability. Deployment does not imply an external security audit.

## Test Vectors

No standalone conformance vector is currently published. The pinned circuit and generated verifier are the current reproducible reference artifacts.

## Security Considerations

- A malicious or stale signer root changes which transaction signers are accepted.
- The hybrid model requires the supplied signer public key to satisfy both the transaction signature and Merkle membership checks.
- Reusing public scope and signal values creates a linkable nullifier within that context.
- Applications must validate proof encoding and public-input ordering exactly.
- A valid proof is not evidence of current attestation state unless chain inclusion and revocation are checked separately.

## Known Limitations

- Only the configured EIP-1559 transaction and `attestAccount(address)` format are supported.
- Transaction inclusion, finality, expiration, and revocation are not circuit-enforced.
- Authorized-signer root governance is outside the specification.
- The construction proves control of an attested address, not one-natural-person uniqueness.

## Security Review

`Internal`. No external audit or formal verification is documented for this specification or reference circuit.

## Attribution

The specification was introduced by `hsy822`. The reference circuit is maintained in `zkproofport/circuits`.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
