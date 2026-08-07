---
cip: 2
title: Coinbase Country Predicate
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Identity
created: 2026-02-13

credential-source: Coinbase Verified Country / signed EIP-1559 attestation transaction
circuit-language: Noir
proof-system: UltraHonk

implementation-status: Reference
security-review: Internal

reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: coinbase-country-attestation
  revision: 28bbc303e04b732eb612d419b44dfd39d8a38a9a
requires:
  - 1
---

# CIP-2: Coinbase Country Predicate

## Abstract

CIP-2 specifies a proof that a private Coinbase-attested country code is included in or excluded from a public policy list. The credential-linked address, actual country, transaction, user key, and attester signature remain private. The country policy, predicate mode, signer root, challenge, scope, nullifier, and proof validity are public.

## Motivation

Applications sometimes apply geographic eligibility rules but do not need the user's exact country. This CIP defines an inclusion or exclusion predicate over a Coinbase country attestation without requiring a specific SDK or application.

## Scope

This CIP reuses the ownership, signed-transaction, signer-authorization, and nullifier model of [CIP-1](cip-1.md), and adds:

- extraction of a two-byte country code from `attestCountry(uint256)` calldata;
- a public list of up to ten ISO 3166-1 alpha-2 codes; and
- public inclusion or exclusion semantics.

## Non-goals

This CIP does not prove transaction inclusion, current Coinbase account state, revocation, legal compliance, or suitability of a country policy. It does not reveal or certify the user's exact country to the verifier.

## Credential Source

The reference profile uses a Coinbase Verified Country attestation encoded as an EIP-1559 transaction sent to `0x357458739F90461b99789350868CD7CF330Dd7EE`. The calldata selector is `0x0a225248` for `attestCountry(uint256)`. The reference encoding places the two country bytes at calldata offsets 14 and 15 and the subject address at offsets 16 through 35.

## Trust Model

The trust model is CIP-1's, with two additions:

1. Coinbase's attested country value is assumed to represent the issuer's verified country claim; and
2. the verifier application is responsible for constructing the public ISO 3166-1 policy list and choosing inclusion or exclusion mode correctly.

The public signer root remains an application-selected trust anchor.

## Statement / Predicate

A valid proof establishes all CIP-1 ownership and signed-transaction conditions, except that the transaction invokes `attestCountry(uint256)`. It additionally establishes that:

1. the private two-byte country code is extracted from the attestation calldata;
2. the calldata subject equals the privately owned user address;
3. `country_list_length` is between 1 and 10; and
4. the country is in the active public list when `is_included` is `true`, or absent from it when `is_included` is `false`.

The proof does not disclose which country matched an inclusion list or which non-listed country satisfied an exclusion predicate.

## Public Inputs

| Field | Type | Semantics |
|---|---|---|
| `signal_hash` | `[u8; 32]` | Application challenge signed by the prover |
| `signer_list_merkle_root` | `[u8; 32]` | Root of the verifier-approved signer set |
| `country_list` | `[[u8; 2]; 10]` | Public ISO 3166-1 alpha-2 policy entries, zero-padded |
| `country_list_length` | `u32` | Active entry count, from 1 through 10 |
| `is_included` | `bool` | `true` for inclusion, `false` for exclusion |
| `scope` | `[u8; 32]` | Application-defined domain |
| `nullifier` | `[u8; 32]` | Scoped pseudonymous value |

## Private Inputs

Private inputs are the CIP-1 ownership, transaction, signer-key, and Merkle-path values. `raw_transaction` contains the Coinbase country attestation and therefore contains the private country code and credential-linked address.

## Nullifier and Domain Separation

CIP-2 uses the CIP-1 formula:

```text
user_secret = keccak256(user_address || signal_hash)
nullifier   = keccak256(user_secret || scope)
```

The country value and policy list do not enter the nullifier. Duplicate-detection behavior therefore depends on stable `signal_hash` and `scope`, not on which country predicate is requested. Nullifier storage is application-specific and no registry contract is normative.

## Freshness and Revocation

The circuit does not prove transaction inclusion, canonical chain state, attestation revocation, or whether the country claim remains current. Applications MUST define any required chain-state and policy-refresh checks separately.

## Verification Logic

1. Verify user ownership and the EIP-191 challenge signature.
2. Verify the EIP-1559 transaction signature and signer Merkle path.
3. Check the configured attester address and `attestCountry(uint256)` selector.
4. Extract the private country and subject address.
5. Evaluate the public inclusion or exclusion list.
6. Recompute and compare the nullifier.

## Conformance

A conforming implementation MUST preserve the private country semantics, public policy-list and mode semantics, and CIP-1 ownership and nullifier rules. It MUST NOT reveal the actual country as a public input. The linked Noir circuit is informative and non-normative.

## Reference Implementation

- **Repository:** [`zkproofport/circuits`](https://github.com/zkproofport/circuits)
- **Path:** [`coinbase-country-attestation`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/coinbase-country-attestation)
- **Revision:** [`28bbc303e04b732eb612d419b44dfd39d8a38a9a`](https://github.com/zkproofport/circuits/commit/28bbc303e04b732eb612d419b44dfd39d8a38a9a)

## Verifier Interface

The generated EVM verifier exposes `verify(bytes proof, bytes32[] publicInputs) returns (bool)`. For the pinned Noir ABI, fields are flattened in declaration order: `signal_hash`, `signer_list_merkle_root`, `country_list`, `country_list_length`, `is_included`, `scope`, and `nullifier`.

## Reference Deployments

| Network | Chain ID | Verifier | Source |
|---|---:|---|---|
| Ethereum Sepolia | 11155111 | `0x6646d970499bbed728636823a5a7e551e811b414` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployCoinbaseCountryAttestation.s.sol/11155111/run-latest.json) |
| Base Sepolia | 84532 | `0xdee363585926c3c28327efd1edd01cf4559738cf` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployCoinbaseCountryAttestation.s.sol/84532/run-latest.json) |
| Base Mainnet | 8453 | `0xf3d5a09d2c85b28c52ef2905c1be3a852b609d0c` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployCoinbaseCountryAttestation.s.sol/8453/run-latest.json) |

Reference deployments are provided for reproducibility and interoperability. Deployment does not imply an external security audit.

## Test Vectors

No standalone conformance vector is currently published.

## Security Considerations

- The public policy list reveals the countries against which the private value is tested.
- Broad inclusion or exclusion lists can leak more information through repeated queries or adaptive policies.
- The verifier must reject malformed list lengths and use the public mode consistently with its stated policy.
- CIP-1 signer-root, transaction-state, replay, and nullifier considerations also apply.

## Known Limitations

- The reference circuit supports at most ten public country codes.
- It assumes the current Coinbase calldata layout and two-byte country encoding.
- It does not enforce transaction inclusion, finality, freshness, or revocation.
- A successful predicate is not by itself a legal or regulatory compliance determination.

## Security Review

`Internal`. No external audit or formal verification is documented.

## Attribution

The specification was introduced by `hsy822` and builds on CIP-1. The reference circuit is maintained in `zkproofport/circuits`.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
