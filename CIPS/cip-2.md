---
cip: 2
title: Coinbase Country Predicate
authors:
  - hsy822 (@hsy822)
maintainer: ZKProofport (@zkproofport)
status: Review
category: Identity
created: 2026-02-13
updated: 2026-11-01
profile-version: 2
circuit-id: coinbase_country_attestation
credential-source: Coinbase signed country transaction and signed status observation
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: Internal
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: coinbase-country-attestation-v2
  revision: b20a037fa01ca6dd30103f9fba5ce53d9150a47d
requires: [1]
---

# CIP-2: Coinbase Country Predicate

## Abstract

CIP-2 profile 2 proves that the country in a wallet's authorized Coinbase transaction satisfies a public inclusion/exclusion list, and that an accepted signer observed an unrevoked Coinbase country attestation for that wallet and that same country at `attested_at`. The actual country, wallet, transaction and statement remain private witnesses.

## Motivation and Scope

This profile applies [CIP-1 profile 2](cip-1.md)'s wallet ownership, request-signature modes, status-statement signers and verifier responsibilities to a country predicate. Its country-specific transaction, statement, public layout and nullifier tag are specified below.

## Credential Source and Trust Model

The transaction targets `0x357458739F90461b99789350868CD7CF330Dd7EE` and calls `attestCountry(uint256)`, selector `0x0a225248`. Calldata is `[selector(4)][padding(10)][country(2)][wallet(20)]`; country occupies offsets 14–15 and wallet 16–35.

The status statement names Coinbase Verified Country schema `0x1801901fabd0e6189356b4fb52bb0ab855276d84f7ec140839fbd1f6801ca065`. CIP-1's issuer-root and statement-observer trust assumptions apply. Country meaning comes from Coinbase's issuance policy; the circuit compares bytes and does not consult an ISO registry.

## Statement / Predicate

1. Prove CIP-1's wallet ownership, exclusive request-signature modes and authorized transaction signature, using the country selector and calldata above.
2. Extract the private two-byte country and require the calldata wallet to equal the owned wallet.
3. Require `1 <= country_list_length <= 10`. Match against the active entries: inclusion requires a match; exclusion requires none.
4. Verify the [227-byte status statement](../docs/verification-profiles.md#coinbase-status-statements), with this circuit's tag and country schema. Its wallet, time, attester, `revoked = 0`, request digest and scope must match; its final two bytes MUST equal the transaction's country.
5. Recompute the nullifier below.

Binding the country prevents combining an old country's transaction with an observation for a different, newly issued country. The statement signer associates the UID with the observed credential.

## Public Inputs

Reference ABI: **215 field elements**, in this order.

| Offset | Field | Type | Meaning |
|---:|---|---|---|
| 0 | `signal_hash` | `[u8; 32]` | EIP-191 challenge, or zero in action mode |
| 32 | `domain_separator` | `[u8; 32]` | EIP-712 domain, or zero |
| 64 | `action_hash` | `[u8; 32]` | EIP-712 hashStruct, or zero |
| 96 | `signer_list_merkle_root` | `[u8; 32]` | Approved Coinbase transaction signers |
| 128 | `country_list` | `[[u8; 2]; 10]` | Public country policy |
| 148 | `country_list_length` | `u32` | Active entries, 1–10 |
| 149 | `is_included` | `bool` | Inclusion if true; exclusion if false |
| 150 | `scope` | `[u8; 32]` | Application context |
| 182 | `nullifier` | `[u8; 32]` | Wallet/circuit/scope pseudonym |
| 214 | `attested_at` | `u64` | Status observation time |

The circuit ignores entries beyond the active length. The reference SDK's country-condition reader additionally requires uppercase ASCII pairs and zero padding; it compares requested and proven lists as sets. These encoding checks belong to the consumer layer; applications select the ISO country codes used in their policy.

## Private Inputs

The wallet, transaction, signer key and Merkle-path inputs have the types specified in CIP-1. `raw_transaction` contains the country calldata; `client_data` is `[u8; 227]`. The country is derived from the transaction, not a separately trusted input. Statement signer witnesses vary by `standard`, `android`, or `android_factory`, as in the [shared profile](../docs/verification-profiles.md#statement-signer-variants).

## Nullifier and Domain Separation

```text
circuit_tag = keccak256(utf8("coinbase_country_attestation"))
nullifier   = keccak256(keccak256(user_address[20] || circuit_tag[32]) || scope[32])
```

Country, policy list, inclusion flag, request and time do not affect the nullifier. CIP-1 and CIP-2 use different tags. Storage is application-specific; [privacy and linkability](../docs/verification-profiles.md#privacy-and-linkability) describes identifier matching.

## Freshness and Revocation

As in CIP-1, credential status is established by an accepted signer's observation at `attested_at`. The verifier MUST enforce freshness; the reference policy is at most 900 seconds old and 300 seconds ahead.

## Verification Logic and Conformance

The prover MUST satisfy the predicate above. The consumer MUST apply CIP-1's profile, trust-root, scope, request and freshness checks, and compare the proven active country set and inclusion/exclusion flag with its own requested policy. Acceptance requires the proven country policy to match the requested policy. This comparison binds the public list and direction to the application request. The reference SDK performs the comparison when the caller supplies `countryCondition`.

## Compatibility

The [historical profile-1 text](https://github.com/zkproofport/CIPs/blob/446ecec86fd06928aa4f38490218d935fbcdead3/CIPS/cip-2.md) described 150 public inputs and a signal-dependent nullifier. Profile 2 uses 215 inputs and a new nullifier, VK and verifier. The canonical ID remains `coinbase_country_attestation`; its standard package is now `coinbase-country-attestation-v2`. Consumers distinguish v1 from this profile and apply an explicit migration policy to existing nullifier records.

## Profile Scope

The profile supports up to ten two-byte country entries and establishes credential status through a signed observation. The public list discloses the tested policy; the specificity and repetition of queries determine how much can be inferred about the country. CIP-1's wallet identity, observer trust and [privacy semantics](../docs/verification-profiles.md#privacy-and-linkability) also apply.

## Reference Implementation

- Revision: [b20a037fa01ca6dd30103f9fba5ce53d9150a47d](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d).
- Circuit: [coinbase-country-attestation-v2/src/main.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/coinbase-country-attestation-v2/src/main.nr).
- Packages, VK SHA-256 hashes and recorded deployments: [reference deployments](../docs/reference-deployments.md#cip-2).
- Proof encoding and build versions: [verification profiles](../docs/verification-profiles.md#proof-encoding-and-artifact-identity).

## Test Vectors

Country fixtures: [scripts/coinbase-country-attestation-v2/make-fixtures.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/coinbase-country-attestation-v2/make-fixtures.sh); mutation checks: [scripts/coinbase-country-attestation-v2/mutation-check.sh](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/scripts/coinbase-country-attestation-v2/mutation-check.sh). These include a statement naming a different country.

The linked sources provide reproducible fixtures and verification cases. Synthetic test anchors are scoped to those fixtures; deployments use the approved anchors for their profile.

## Security Review

`Internal`. Review status follows the definitions in [CIP-0](cip-0.md#independent-metadata).

## Attribution

CIP-2 was introduced by hsy822 and builds on CIP-1. The reference implementation is maintained by ZKProofport.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
