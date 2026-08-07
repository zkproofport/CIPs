---
cip: 4
title: GIWA Dojang Verified Address Proof
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Identity
created: 2026-08-07

credential-source: GIWA Sepolia test MockGiwaAttester / EAS
circuit-language: Noir
proof-system: UltraHonk

implementation-status: PoC
security-review: None

reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: giwa-attestation
  revision: 28bbc303e04b732eb612d419b44dfd39d8a38a9a
requires: []
---

# CIP-4: GIWA Dojang Verified Address Proof

## Abstract

CIP-4 is a Draft profile for proving control of an address named by a GIWA/Dojang-style Verified Address attestation without revealing the credential-linked address or raw attestation transaction. The current reference is a GIWA Sepolia PoC that uses a test `MockGiwaAttester`; it is not an official production Dojang integration.

## Motivation

GIWA applications may need to check verified-address status while avoiding direct collection of the address to which the source credential was issued. This proposal records the current proof semantics and the upstream production parameters that must be stabilized before a production profile can be defined.

## Scope

The current testnet profile defines:

- control of the privately attested address;
- validation of a signed EIP-1559 transaction from an authorized test attester;
- a fixed GIWA Sepolia mock attester target and `attestAccount(address)` selector;
- public challenge, signer root, scope, and nullifier semantics; and
- verification by an UltraHonk EVM verifier on GIWA Sepolia.

## Non-goals

This Draft does not claim:

- official GIWA mainnet support;
- official production Dojang issuer or schema integration;
- stable mainnet EAS or issuance parameters;
- proof of EAS record inclusion, freshness, or revocation; or
- endorsement by GIWA, Dojang, Upbit, or Dunamu.

## Credential Source

### Current testnet reference

The PoC uses `MockGiwaAttester` at `0x6646d970499BBeD728636823A5A7e551E811b414` on GIWA Sepolia (chain ID `91342`). The mock contract exposes `attestAccount(address)` with selector `0x56feed5e` and writes a boolean attestation through the GIWA EAS predeploy at `0x4200000000000000000000000000000000000021`.

The circuit proves properties of the signed transaction sent to the mock contract. It does not inspect the resulting EAS attestation UID or registry state.

### Future production profile

A future profile is expected to bind the predicate to official Dojang production parameters. Those parameters are not normative in this Draft.

## Trust Model

The current verifier trusts:

1. the application-supplied signer Merkle root as the authorized test-attester set;
2. the fixed mock attester contract and function semantics;
3. the GIWA Sepolia test environment;
4. secp256k1 ECDSA, Keccak-256, and UltraHonk soundness; and
5. application policy for chain inclusion, freshness, and duplicate detection.

The current circuit does not establish that a signer root, schema, or attestation was issued under official Dojang production policy.

## Statement / Predicate

A valid proof under the current testnet profile establishes that:

1. the prover controls the private `user_address` by deriving it from a public key and verifying a signature over `signal_hash`;
2. a private EIP-1559 transaction has a valid signature under a key included in `signer_list_merkle_root`;
3. the transaction targets the fixed GIWA Sepolia `MockGiwaAttester`;
4. the transaction invokes `attestAccount(address)` for `user_address`; and
5. the public nullifier is correctly derived from `user_address`, `signal_hash`, and `scope`.

## Public Inputs

| Field | Type | Semantics |
|---|---|---|
| `signal_hash` | `[u8; 32]` | Application challenge signed by the prover |
| `signer_list_merkle_root` | `[u8; 32]` | Root of authorized test attester signers |
| `scope` | `[u8; 32]` | Application-defined domain |
| `nullifier` | `[u8; 32]` | Scoped pseudonymous value |

## Private Inputs

| Field | Type | Semantics |
|---|---|---|
| `user_address` | `[u8; 20]` | Address named by the test attestation transaction |
| `user_signature` | `[u8; 64]` | User signature over the EIP-191 hash of `signal_hash` |
| `user_pubkey_x`, `user_pubkey_y` | `[u8; 32]` each | User secp256k1 public key coordinates |
| `raw_transaction` | `[u8; 300]` | Zero-padded EIP-1559 transaction to the mock attester |
| `tx_length` | `u32` | Actual encoded transaction length |
| `coinbase_attester_pubkey_x`, `coinbase_attester_pubkey_y` | `[u8; 32]` each | Test attester signer key coordinates; names are retained by the current PoC ABI |
| `coinbase_signer_merkle_proof` | `[[u8; 32]; 8]` | Test attester signer-membership path |
| `coinbase_signer_leaf_index` | `u32` | Signer leaf index |
| `merkle_proof_depth` | `u32` | Active Merkle proof depth |

The Coinbase-prefixed field names are implementation artifacts and are not normative terminology for a future Dojang profile.

## Nullifier and Domain Separation

```text
user_secret = keccak256(user_address || signal_hash)
nullifier   = keccak256(user_secret || scope)
```

Stable duplicate detection requires the relevant signal and scope to remain stable. The consuming application chooses how to store or reject nullifiers; no registry contract is required by this CIP.

## Freshness and Revocation

The current proof validates a signed transaction but not its inclusion, finality, EAS UID, expiration, or revocation state. A production profile must define how official Dojang freshness and revocation semantics are bound to proof verification.

## Verification Logic

1. Verify private address ownership and the public challenge signature.
2. Parse and verify the EIP-1559 attestation transaction.
3. Verify test-attester signer membership against the public root.
4. Check the fixed mock contract, selector, and subject address.
5. Recompute and compare the nullifier.

## Conformance

A conforming implementation of the current testnet profile MUST prove the statement above and preserve its public/private input semantics. It MUST identify itself as a PoC or testnet profile and MUST NOT claim official production Dojang compatibility. The linked circuit is informative and non-normative.

## Reference Implementation

- **Repository:** [`zkproofport/circuits`](https://github.com/zkproofport/circuits)
- **Path:** [`giwa-attestation`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/giwa-attestation)
- **Revision:** [`28bbc303e04b732eb612d419b44dfd39d8a38a9a`](https://github.com/zkproofport/circuits/commit/28bbc303e04b732eb612d419b44dfd39d8a38a9a)

## Verifier Interface

The generated EVM verifier exposes `verify(bytes proof, bytes32[] publicInputs) returns (bool)`. The current ABI flattens `signal_hash`, `signer_list_merkle_root`, `scope`, and `nullifier` in declaration order.

## Reference Deployments

| Network | Chain ID | Verifier | Source |
|---|---:|---|---|
| GIWA Sepolia | 91342 | `0xeb9eb5452790cfe549ff83ceb3dbe1c432231492` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployGiwaAttestation.s.sol/91342/run-latest.json) |

This is a PoC reference deployment. It does not imply production Dojang integration or an external security audit.

## Open Production Dependencies

Stabilizing a production profile depends on official values and semantics for:

- the production EAS contract or registry;
- issuer and attester addresses or authorization mechanism;
- schema identifiers and field encoding;
- production issuance semantics;
- expiration, revocation, and freshness policy; and
- any chain or wallet integration requirements that affect the statement.

These are explicit upstream dependencies of the Draft specification rather than claims about the current PoC.

## Test Vectors

The reference repository contains GIWA PoC input-generation and on-chain verification scripts. No standalone CIP conformance vector is currently published.

## Security Considerations

- The test signer root and mock attester are application-controlled trust anchors.
- A valid PoC proof does not demonstrate official Dojang issuance.
- Signed-transaction validation does not establish chain inclusion or current EAS state.
- Reusing a signal and scope creates a linkable nullifier within that context.

## Known Limitations

- Testnet-only mock attester and schema profile.
- Coinbase-derived ABI names and transaction shape remain in the reference circuit.
- No circuit-enforced EAS record, expiration, or revocation check.
- Production issuer and schema parameters remain unresolved.

## Security Review

`None`. No external audit or formal verification is documented.

## Attribution

The specification is maintained by ZKProofport. The GIWA Sepolia PoC reference circuit is maintained in `zkproofport/circuits`.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
