---
cip: 5
title: Korean Mobile ID Ownership, Age and Region Proofs
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Identity
created: 2026-08-07
updated: 2026-12-11
profile-version: 1
circuit-ids:
  - mdl_kr_ownership
  - mdl_kr_age
  - mdl_kr_region
credential-source: Issuer-signed Korean Mobile ID credential entries and KProof credential-status statements
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Reference
security-review: None
reference-implementation:
  repository: https://github.com/masselabs/kproof
  path: circuits/mdl
  revision: 2d70dfc57f85876b97aba8042c9efcbcfb7acbe5
requires: []
---

# CIP-5: Korean Mobile ID Ownership, Age and Region Proofs

## Abstract

CIP-5 lets a Korean Mobile ID holder prove possession of an authenticated credential, satisfy birth-date conditions, or show that their address falls within an allowed area. Issuer signatures authenticate the source values; KProof status signatures authenticate credential usability on a chosen date. Name, birth date, holder DID and full address remain private.

Profile 1 covers three implemented circuits: ownership v5, age v8 and region v7. Those implementation versions are independent of this CIP's profile version.

## Credential authentication

Each claim comes from its own issuer-signed credential entry. The reference credential adapter reconstructs the signed UTF-8 JSON through the issuer library's credential model: model fields only, proof removed, null fields omitted, object keys recursively sorted in UTF-16 order, compact separators and HTML escaping disabled. Gson-style string escaping includes U+2028 and U+2029; arrays retain order. Its credentialSubject contains a holder id and a privacy array with one type/value entry. The [credential adapter](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/app/src/domain/issuerSignature.ts) and [signature vectors](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/scripts/signed-entries.mjs) describe the reconstruction. The circuit authenticates the supplied signed bytes directly.

The circuit verifies ECDSA P-256 over SHA-256 of the actual signed text, reads the expected claim from that text, and checks the issuer key against public `issuer_root`. The issuer tree has depth eight (256 leaves). Let H be the noir-lang/poseidon v0.4.0 Poseidon2 sponge and split each P-256 coordinate into high/low 128-bit big-endian halves:

    issuer_leaf = H([0, x_hi, x_lo, y_hi, y_lo], 5)
    parent      = H([1, left, right], 3)
    empty_leaf  = 0
    status_key  = H([2, x_hi, x_lo, y_hi, y_lo], 5)

Name and birth entries MUST share both holder DID and VC ID. Region additionally authenticates an address entry with the same holder DID; its VC ID may differ to support address-update credentials. Every entry's expiration date MUST be on or after public `valid_on`, encoded as YYYYMMDD.

Signed entry buffers are 1,088 bytes each for name and birth, and 1,280 for address. Authenticated value bounds are name 64 bytes, birth eight ASCII digits, address 256 bytes, holder DID 96 bytes and VC ID 64 bytes. The parser checks locations against the signed length and accepts claim values without quotes, backslashes or control bytes.

## Credential status

The KProof status service signs a 56-byte message with its P-256 key, using low-s ECDSA over SHA-256:

    ASCII("kproof-status-v1")[16]
    || SHA256(VC_ID_exact_UTF8_bytes)[32]
    || not_before_u32_be[4] || not_after_u32_be[4]

The circuit requires `not_before <= valid_on <= not_after` and checks that the signing key hashes to public `status_key`. The consumer pins this key hash for its environment. The statement represents the service's credential-status check for that date window.

Ownership and age need the status of the VC shared by name and birth. Region checks both that VC and the address VC; the same statement can serve both when their IDs match. This design supports address updates without separating the address from its authenticated holder.

## Predicates

### Ownership

The ownership predicate proves possession of signed name/birth entries and a matching valid status statement. This profile uses anonymous ownership: consumers MUST require `disclose_flags = 0` and an all-zero `owner_commit`.

The underlying circuit also accepts disclosure flags. Name and birth in that circuit are issuer-authenticated; its optional sex and telephone witnesses are unbound to signed entries. Those additional modes are outside profile 1's anonymous ownership interface.

### Birth-date conditions

The age circuit evaluates conditions over the eight signed birth digits YYYYMMDD. A request contains up to 16 slots, each 12 bytes:

| Byte | Encoding |
|---|---|
| 0 | Kind: 0 unused, 1 inclusive range, 2 digit set |
| 1 | Bit i selects birth-digit position i, from 0 through 7 |
| 2 | Group, 0–15 |
| 3 | Reserved, zero |
| 4–7 | from, u32 big-endian |
| 8–11 | to, u32 big-endian |

Selected digits, in their original order, form a number. A range with from <= to accepts that inclusive interval; a wrapping range accepts values >= from or <= to. A digit set selects one digit and uses from as a nonzero 10-bit allowed-digit bitmap, with to = 0.

All used conditions in one group are ANDed; nonempty groups are ORed. Used slots precede all-zero unused slots. `condition_set` is Keccak-256 of the full 192-byte slot sequence, preserving request order.

For an age requirement, the service converts age and its chosen reference date into birth-date conditions. The circuit evaluates those conditions without reading a clock. Consumers recompute the commitment from their intended policy. The reference [SDK age helpers](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/sdk/src/conditions.ts) subtract the requested years from the Korea calendar date, clamping its day to the target month's last day. For example, ageAtLeast(1) on 2025-02-28 produces a latest birth date of 20240228; a 20240229 birth meets that condition from March 1.

### Region

The region predicate authenticates the signed address and proves membership in a set of up to 16 requested areas. Each area combines:

- the first 1–4 address words, with spaces/tabs collapsed to single spaces;
- optionally, legal dong from the first item in the trailing parenthesized reference;
- optionally, apartment complex from the last reference item with spaces/tabs removed; and
- optionally, building from the first word of the detail address, such as 101동.

A dong or complex requires at least a two-word administrative prefix. A complex without a dong requires an eup/myeon prefix. Building selection requires the complex. Unit numbers are not compared. All requested areas use the same level and selected parts.

    entry = keccak256(prefix[64] || dong[64] || complex[64] || building[32])
    region_set = keccak256(entry_1 || ... || entry_16)

Parts are zero-padded, with unselected parts entirely zero. The SDK sorts the active entry hashes and appends zero entries to 16 slots. It normalizes request text to NFC before constructing the byte encodings; the circuit parses the authenticated address bytes. The consumer recomputes the region commitment from its requested areas. The app selects its newest address entry; the circuit authenticates the supplied entry and its validity/status.

## Public inputs

Fields use the [shared ABI encoding](../docs/verification-profiles.md#proof-interface). Scope is 32 bytes, both nullifiers are 32 bytes, issuer_root and status_key are field elements, and valid_on is an integer date.

### Ownership ABI

<!-- abi: mdl_kr_ownership -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `scope` | `[u8; 32]` | 32 |
| 32 | `nullifier_name_birth` | `[u8; 32]` | 32 |
| 64 | `disclose_flags` | `u8` | 1 |
| 65 | `owner_commit` | `[u8; 32]` | 32 |
| 97 | `nullifier_holder` | `[u8; 32]` | 32 |
| 129 | `issuer_root` | `Field` | 1 |
| 130 | `valid_on` | `u32` | 1 |
| 131 | `status_key` | `Field` | 1 |
<!-- /abi -->

Total: **132 public fields**.

### Age ABI

<!-- abi: mdl_kr_age -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `scope` | `[u8; 32]` | 32 |
| 32 | `nullifier_name_birth` | `[u8; 32]` | 32 |
| 64 | `condition_set` | `[u8; 32]` | 32 |
| 96 | `nullifier_holder` | `[u8; 32]` | 32 |
| 128 | `issuer_root` | `Field` | 1 |
| 129 | `valid_on` | `u32` | 1 |
| 130 | `status_key` | `Field` | 1 |
<!-- /abi -->

Total: **131 public fields**.

### Region ABI

<!-- abi: mdl_kr_region -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `scope` | `[u8; 32]` | 32 |
| 32 | `nullifier_name_birth` | `[u8; 32]` | 32 |
| 64 | `region_set` | `[u8; 32]` | 32 |
| 96 | `nullifier_holder` | `[u8; 32]` | 32 |
| 128 | `issuer_root` | `Field` | 1 |
| 129 | `valid_on` | `u32` | 1 |
| 130 | `status_key` | `Field` | 1 |
<!-- /abi -->

Total: **131 public fields**.

The condition and region commitments bind the requested lists without publishing their contents or which condition/area matched. The relying party knows the policy it requested.

## Private inputs and nullifiers

Private witnesses include signed entries and their lengths/claim locations, issuer signatures and Merkle paths, status key/signatures/date windows, and predicate data. The ownership circuit also carries its optional disclosure witnesses; anonymous ownership fixes its public disclosure fields to zero.

The [KProof nullifier construction](../docs/nullifiers.md#kproof-signed-identity) is normative. It derives `nullifier_name_birth` and `nullifier_holder` from authenticated values and the full 32-byte scope. It uses no wallet OPRF. Equal scope intentionally links ownership, age and region proofs; applications use both pseudonyms with the documented name/birth collision and DID-reissuance behavior.

## Verification

A conforming consumer MUST:

1. Verify the selected circuit's proof using its pinned artifact.
2. Compare issuer_root and status_key with the environment's accepted values, and scope with the request.
3. Check valid_on against its date policy. The reference SDK uses the current Korea date (UTC+9), allowing one day either side.
4. Require anonymous ownership fields, or compare condition_set/region_set with its own encoded request, as appropriate.
5. Apply request lifetime and duplicate rules using the two nullifiers.

The issuer authenticates credential values, and the status service authenticates usability for its signed window. Credential processing services see the values they handle; the verifier receives the public fields above.

## Compatibility and references

This is CIP-5's first implemented profile, replacing the [integration-preparation draft](https://github.com/zkproofport/CIPs/blob/423b5c63114c6afc1440e17ce1893796650b3bb9/CIPS/cip-5.md). Earlier KProof circuits with free CI witnesses, older issuer/status rules or different layouts are separate artifacts. Current proofs use the keys for ownership v5, age v8 and region v7.

- [Ownership](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-ownership/src/main.nr), [age](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-age/src/main.nr), [region](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-region/src/main.nr).
- [Issuer authentication and vectors](https://github.com/masselabs/kproof/tree/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-issuer-sig).
- [Shared predicate encodings](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/kr-common/src/lib.nr).
- [Acceptance and fixture scripts](https://github.com/masselabs/kproof/tree/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/circuits/mdl/scripts), [SDK configuration](https://github.com/masselabs/kproof/blob/2d70dfc57f85876b97aba8042c9efcbcfb7acbe5/sdk/src/circuits.ts).
- [Compiled ABIs, VKs and GIWA Sepolia deployments](../docs/reference-deployments.md#cip-5).

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
