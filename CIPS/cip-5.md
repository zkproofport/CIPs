---
cip: 5
title: Korean Mobile ID Selective Disclosure Profile
authors:
  - hyuki0130 (@hyuki0130)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Identity
created: 2026-08-07

credential-source: Korean Mobile ID-derived claims / experimental OmniOne CX profile
circuit-language: Noir
proof-system: UltraHonk

implementation-status: Experimental
security-review: None

reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: mdl
  revision: 28bbc303e04b732eb612d419b44dfd39d8a38a9a
requires: []
---

# CIP-5: Korean Mobile ID Selective Disclosure Profile

## Abstract

CIP-5 is a Draft profile for selective-disclosure predicates over Korean Mobile ID-derived claims. The current experimental reference includes three circuits: credential-field commitment/ownership, age threshold, and region predicate. They share a CI-derived scope-bound nullifier.

The current circuits evaluate predicates over private claims but do not yet cryptographically authenticate those claims against a canonical Mobile ID issuer trust anchor. This unresolved boundary is central to the Draft status.

## Motivation

Mobile credentials can support proofs such as age eligibility or regional membership without disclosing full identity documents. This profile records the implemented predicate semantics while making the unresolved credential-authenticity model explicit.

## Scope

The profile defines three experimental predicates:

1. `mdl/kr-ownership`: a public commitment to a selected subset of private name, birth date, sex, and telephone fields;
2. `mdl/kr-age`: a public age-threshold predicate using a private birth year; and
3. `mdl/kr-region`: a public hash of the first region token extracted from a private address.

All three use `keccak256(keccak256(ci) || scope)` as the public nullifier.

## Non-goals

This Draft does not specify or claim:

- full validation of the Korean Mobile ID protocol;
- canonical issuer-signature or HS256 validation;
- government or credential-provider approval;
- credential freshness or revocation handling;
- exact age from month and day; or
- production readiness.

## Credential Source

The reference inputs are derived from an OmniOne CX response associated with Korean Mobile ID. Fields used by the experimental circuits include Connecting Information (`ci`), name, birth date, sex, telephone number, and address.

The reference source contains disabled placeholders for HS256 session anchoring. Those values are not currently verified by the active circuits.

## Trust Model

The predicate calculations rely on:

1. the private input claims and CI corresponding to a genuine credential response;
2. CI being a stable pseudonymous identifier under the credential provider's semantics;
3. application-selected scope, threshold, year, region hash, and disclosure commitment values;
4. Keccak-256 and UltraHonk soundness; and
5. a future credential-authenticity mechanism that is not present in the current reference circuits.

Until the trust anchor is resolved, a valid proof establishes consistency of private inputs with the predicate, not authenticity of the underlying Mobile ID credential.

## Statement / Predicate

### Ownership / selective field commitment

The proof recomputes:

```text
owner_commit = keccak256(
  disclose_flags || masked(name) || masked(telno) || masked(birth) || masked(sex)
)
```

Fields whose bits are not set in `disclose_flags` are replaced with zero bytes. When `disclose_flags` is zero, `owner_commit` must also be zero. The predicate establishes equality with private field values; it does not authenticate those values as issued claims.

### Age threshold

The proof parses the first four ASCII bytes of the private `birth_date` as `birth_year` and establishes:

```text
current_year >= birth_year
current_year - birth_year >= age_threshold
```

`current_year` and `age_threshold` are public. The predicate is year-based and does not evaluate month or day.

### Region

The proof extracts the first non-empty whitespace-delimited token from the private zero-padded address, zero-pads or truncates it to 64 bytes, computes Keccak-256, and compares it with public `region_code`.

## Public Inputs

### Shared

| Field | Type | Semantics |
|---|---|---|
| `scope` | `[u8; 32]` | Application-defined domain separator |
| `nullifier_value` | `[u8; 32]` | CI-derived scoped pseudonym |

### Predicate-specific

| Circuit | Field | Type | Semantics |
|---|---|---|---|
| Ownership | `disclose_flags` | `u8` | Bit mask for name, birth, sex, and telephone fields |
| Ownership | `owner_commit` | `[u8; 32]` | Commitment to the selected private values |
| Age | `age_threshold` | `u32` | Minimum year difference |
| Age | `current_year` | `u32` | Application-selected comparison year |
| Region | `region_code` | `[u8; 32]` | Hash of the expected 64-byte region token |

## Private Inputs

| Circuit | Field | Type | Semantics |
|---|---|---|---|
| All | `ci` | `[u8; 88]` | Connecting Information used for nullifier derivation |
| Ownership | `name` | `[u8; 64]` | Zero-padded private name bytes |
| Ownership | `birth_date` | `[u8; 8]` | Private `YYYYMMDD`-style bytes |
| Ownership | `telno` | `[u8; 16]` | Zero-padded private telephone bytes |
| Ownership | `sex` | `u8` | Private sex value |
| Age | `birth_date` | `[u8; 8]` | Private birth-date bytes; only the year is evaluated |
| Region | `address` | `[u8; 256]` | Zero-padded private address bytes |

## Nullifier and Domain Separation

```text
ci_hash   = keccak256(ci)
nullifier = keccak256(ci_hash || scope)
```

If CI is authentic and stable, the same CI and scope produce the same nullifier while different scopes produce different nullifiers. The current circuits do not authenticate CI, so this conditional property MUST NOT be described as guaranteed one-person uniqueness.

The application decides how nullifiers are stored or rejected. No registry contract is normative.

## Freshness and Revocation

The current reference circuits do not validate an issuer signature, session integrity, credential expiration, revocation, or freshness. Applications cannot treat a proof as a current authentic Mobile ID credential until a profile binds the private claims to an accepted issuer trust anchor and freshness policy.

## Verification Logic

1. Recompute the shared CI-derived nullifier.
2. Evaluate exactly one predicate profile: ownership commitment, age threshold, or region hash.
3. Bind the result to the profile's declared public inputs.

## Conformance

A conforming implementation MUST identify the predicate profile it implements and preserve that profile's public/private input and nullifier semantics. Until credential authenticity is standardized, implementations MUST describe themselves as experimental and MUST NOT claim full Korean Mobile ID validation.

The linked Noir circuits are informative and non-normative.

## Reference Implementation

- **Repository:** [`zkproofport/circuits`](https://github.com/zkproofport/circuits)
- **Ownership path:** [`mdl/kr-ownership`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/mdl/kr-ownership)
- **Age path:** [`mdl/kr-age`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/mdl/kr-age)
- **Region path:** [`mdl/kr-region`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/mdl/kr-region)
- **Shared path:** [`mdl/kr-common`](https://github.com/zkproofport/circuits/tree/28bbc303e04b732eb612d419b44dfd39d8a38a9a/mdl/kr-common)
- **Revision:** [`28bbc303e04b732eb612d419b44dfd39d8a38a9a`](https://github.com/zkproofport/circuits/commit/28bbc303e04b732eb612d419b44dfd39d8a38a9a)

## Verifier Interface

Each generated EVM verifier exposes `verify(bytes proof, bytes32[] publicInputs) returns (bool)`. Public inputs are flattened in the declaration order of the selected circuit. Verifiers and proofs are profile-specific and are not interchangeable across the three predicates.

## Reference Deployments

| Predicate | Network | Chain ID | Verifier | Source |
|---|---|---:|---|---|
| Ownership | Base Sepolia | 84532 | `0x7602d09d24e6e16eff5ab981646872886376763e` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployMdlKrOwnership.s.sol/84532/run-latest.json) |
| Age | Base Sepolia | 84532 | `0xcff90ff8ceadc98f625300dc976ed85a3aa943ba` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployMdlKrAge.s.sol/84532/run-latest.json) |
| Region | Base Sepolia | 84532 | `0x435f0448f02f5df9659d460181116bcaf37e518e` | [broadcast record](https://github.com/zkproofport/circuits/blob/28bbc303e04b732eb612d419b44dfd39d8a38a9a/broadcast/DeployMdlKrRegion.s.sol/84532/run-latest.json) |

These are experimental reference deployments. They demonstrate proof verification only and do not resolve credential authenticity or imply an external security audit.

## Test Vectors

No standalone CIP conformance vectors are currently published.

## Open Question: Credential Authenticity

Current reference circuits implement selective-disclosure predicates over Mobile ID-derived claims. The canonical method for validating issuer authenticity and binding those claims to the underlying Mobile ID credential is still under discussion with the credential provider. This CIP remains Draft until the trust anchor is resolved.

A verifier deployment demonstrates proof verification only; it does not authenticate the source claims or validate the complete Mobile ID protocol.

## Security Considerations

- Without issuer authentication, a prover can satisfy a predicate using internally consistent but unauthenticated inputs.
- CI is highly sensitive. Although it remains private, weak surrounding systems or witness handling can compromise it.
- A stable nullifier is linkable within a scope.
- `owner_commit` can be vulnerable to dictionary attacks when committed fields have low entropy or expected values are guessable.
- `current_year` and `age_threshold` are application-controlled public policy inputs.
- Region-token parsing and UTF-8 normalization must match the reference encoding exactly.

## Known Limitations

- Canonical issuer and credential authenticity are unresolved.
- HS256 session anchoring is disabled in the active reference circuits.
- Freshness, expiration, and revocation are not enforced.
- The age predicate uses year difference only.
- Region extraction uses only the first address token and truncates at 64 bytes.
- The ownership commitment is not itself proof of credential issuance.

## Security Review

`None`. No external audit or formal verification is documented.

## Attribution

The specification is maintained by ZKProofport. The experimental reference circuits are maintained in `zkproofport/circuits`.

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
