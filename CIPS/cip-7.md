---
cip: 7
title: TLSNotary JSON Claims and Secret Headers
authors:
  - ZKProofport (@zkproofport)
maintainer: ZKProofport (@zkproofport)
status: Draft
category: Qualification
created: 2026-12-11
updated: 2026-12-11
profile-version: 1
circuit-ids:
  - zktls_notary_1k
  - zktls_notary_2k
  - zktls_notary_4k
  - zktls_secret_header_512
  - zktls_secret_header_2k
credential-source: Authenticated TLS session commitments to response bodies and request header values
circuit-language: Noir
proof-system: UltraHonk
implementation-status: Experimental
security-review: None
reference-implementation:
  repository: https://github.com/zkproofport/circuits
  path: zktls-notary-libs
  revision: f863434173489e402de18c70dedc6cef651b2dea
requires: []
---

# CIP-7: TLSNotary JSON Claims and Secret Headers

## Abstract

CIP-7 proves application-selected conditions over a private JSON API response committed by an authenticated TLS session. Examples include account attributes, domain suffixes, dates and numeric thresholds. Companion circuits open commitments to private HTTP header values, allowing session verification to retain hidden authorization data.

The profile composes two verifications: the TLS transport authenticates the server, request and transcript commitments; the Noir proof opens the relevant commitment and evaluates the requested predicate.

## Session and commitment binding

A conforming integration MUST verify its TLSNotary/session evidence under its accepted notary or transport configuration. It authenticates server identity, HTTP method and target, response status, and the transcript ranges corresponding to the proof commitments. It then compares the public commitment with that authenticated session evidence.

For a JSON body and tier N in {1024, 2048, 4096}:

    P = min(body_length, N)
    commitment = SHA256(body[0:P] || blinder[16])

The range starts at the first body byte after the headers. `whole` identifies whether the committed prefix covers the entire body; the session verifier confirms this against the response length. A partial prefix occupies exactly N bytes. The Noir circuit checks this opening and the selected JSON paths. Server authentication comes from the verified session evidence.

A deployment specifies its accepted notary/session format and trust configuration. This CIP pins the predicate circuits and their commitment interface; session deployment parameters are supplied by the integrating application.

## JSON predicates

Each body circuit supports one to three ANDed assertions. Each path has up to eight segments: an exact object key (up to 32 bytes), or an array wildcard selecting some direct element. Wildcard selection is existential for each assertion; separate assertions may select different elements.

The circuit binds each path to JSON container structure and each selected value to its closing delimiter inside the committed prefix. It supports object/array roots and JSON whitespace. A key's colon and surrounding separator whitespace fit within eight bytes. Selected values are 1–32 bytes: strings without escapes, or bare literals. The source API supplies JSON in this supported form; the circuit performs the structural and selected-value checks needed for the claim.

| Code | Operator | Meaning |
|---:|---|---|
| 0 | EQ | Exact byte equality |
| 1 | NEQ | Byte inequality |
| 2 | GT | Integer greater than |
| 3 | LT | Integer less than |
| 4 | GTE | Integer greater than or equal |
| 5 | LTE | Integer less than or equal |
| 6 | AGE_GTE | Age threshold from YYYY-MM-DD, or year difference for YYYY, using the public proof date |
| 7 | RANGE_MIN_GTE | Lower bound of an age range such as 30~39 meets threshold |
| 8 | ENDS_WITH | Byte suffix |
| 9 | DATE_BEFORE | Date before an operand date, reading YYYY-MM-DD or the date prefix of YYYY-MM-DDT... |
| 10 | CONTAINS | Byte substring |
| 11 | IN | Exact membership in a comma-separated operand list |

Numeric comparisons use 1–18 decimal digits, with no sign or fractional part. RANGE_MIN_GTE reads a 1–3 digit lower bound followed by one tilde and optional upper-bound digits. Date comparisons use positive years, months 1–12 and days 1–31; the API supplies calendar-valid source dates. ENDS_WITH, CONTAINS and IN require nonempty operands; IN compares complete comma-delimited items without trimming. Operands are at most 32 bytes. String comparisons use exact bytes. The [operator implementation](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-libs/src/lib.nr) includes the corresponding test vectors.

## Claim and request encoding

`claim_hash` is SHA-256 of the following **994-byte version-4 encoding**:

    version[1] || tier_u16_be[2] || n_asserts[1]
    || 3 * (
      n_segs[1]
      || 8 * (seg_kind[1] || seg_len[1] || seg_key[32])
      || value_kind[1] || op[1] || operand_len[1] || operand[32]
    )
    || nf_key_len[1] || nf_key[32] || nf_kind[1] || scope[32]

Version is 4. Segment kinds are 0 unused, 1 object key and 2 array wildcard. Value kinds are 0 string and 1 literal. Nullifier kind additionally permits 2 (NF_NONE). Unused assertions/segments and unused portions of byte buffers are zero. The consumer recomputes claim_hash from its requested tier, predicates, account selection and scope.

`request_hash` is carried as a public input and compared with the consumer's expected request hash. The consumer defines its request encoding and lifetime. The public proof year/month/day supplies age predicates' reference date and is checked against the application's date policy; it does not itself establish when the session occurred.

## Public inputs

### Response body ABI

The 1K, 2K and 4K packages share this layout:

<!-- abi: zktls_notary_1k -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `commitment` | `[u8; 32]` | 32 |
| 32 | `whole` | `bool` | 1 |
| 33 | `claim_hash` | `[u8; 32]` | 32 |
| 65 | `request_hash` | `[u8; 32]` | 32 |
| 97 | `proof_year` | `u32` | 1 |
| 98 | `proof_month` | `u32` | 1 |
| 99 | `proof_day` | `u32` | 1 |
| 100 | `nullifier` | `[u8; 32]` | 32 |
<!-- /abi -->

Total: **132 public fields**.

### Secret header ABI

The 512-byte and 2K header packages share this layout:

<!-- abi: zktls_secret_header_512 -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | `commitment` | `[u8; 32]` | 32 |
<!-- /abi -->

Total: **32 public fields**.

All arrays use [one public field per byte](../docs/verification-profiles.md#proof-interface).

## Secret header companion

The private witness contains a header value, its length and a 16-byte blinder:

    commitment = SHA256(header_value[0:length] || blinder[16])

Length is 1–512 or 1–2048, according to package. Each byte is HTAB (0x09) or 0x20–0xff excluding DEL (0x7f), excluding CR, LF and NUL. The proof opens that exact value commitment and establishes the accepted header-byte format.

The session verifier binds this commitment to the exact hidden request-header range and the authenticated transcript's commitment list. Header name and request association come from that session verification. Header opening and body claims are separate proofs that the application combines for the same session.

## Private inputs and nullifier

Body witnesses include the committed prefix and length, blinder, assertion paths/operands, path-location hints, nullifier member selection and scope. The public claim hash commits the policy; the proof reveals neither the selected values nor the full response.

The [TLS claim account nullifier](../docs/nullifiers.md#tls-claim-account) reads a selected top-level account member. NF_NONE creates a scope-only value and is suitable when the application does not need account deduplication. Consumers namespace account records by authenticated service and policy.

## Verification

A conforming consumer:

1. Authenticates the session, server, request/response and committed ranges under its transport policy.
2. Verifies the selected tier's proof and compares commitment and whole with that session.
3. Recomputes claim_hash and compares request_hash and the proof date with its request.
4. Verifies and associates any secret-header companion proofs with the same session.
5. Applies session freshness, request replay and account-nullifier rules.

These steps preserve the connection between the API response and the application predicate.

## Compatibility and references

This is the first CIP-7 profile. Its body policy encoding is version 4, independent of the CIP profile number. Switching tier changes the claim hash and VK. Header tiers also have distinct artifacts.

The repository's earlier `zktls` AES/TEE design and `_archived-poc` experiments use different authentication/commitment models and are outside this TLSNotary profile.

- [Predicate library, vectors and tests](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-libs).
- [1K](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-1k/src/main.nr), [2K](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-2k/src/main.nr) and [4K](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/zktls-notary-4k/src/main.nr) body circuits.
- [Secret-header library and tests](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/zktls-secret-header-libs).
- [Compiled artifacts and VKs](../docs/reference-deployments.md#cip-7).

## License

Copyright and related rights are waived via [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
