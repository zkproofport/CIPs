# Nullifiers and Context

A nullifier is a public pseudonym for a credential subject in a chosen context. Consumers compare the context with their request and decide how to store or reject repeated values. Each CIP incorporates its relevant construction below.

| Family | CIPs | Context | Result |
|---|---|---|---|
| Wallet OPRF | 1, 2, 4, 6 | OPRF key, domain, scope | One BN254 field |
| OIDC email | 3 | Scope | 32 bytes |
| KProof signed identity | 5 | Scope | Two 32-byte values |
| TLS claim account | 7 | Scope, selected account member | 32 bytes |

Keccak-256 and SHA-256 are distinct hash functions. ∥ denotes concatenation. Padded byte buffers are padded on the right with zeros. UTF-8 has no implicit normalization unless a profile specifies one.

## Wallet OPRF

Wallet profiles use the TACEO BabyJubJub OPRF construction. An authenticated evaluator computes on a blinded query; the circuit verifies its response and derives the public nullifier for the same wallet authenticated by the credential and request signature.

The BN254 scalar field modulus and string encodings are:

    p = 21888242871839275222246405745257275088548364400416034343698204186575808495617
    address = big_endian(wallet_address[20])
    domain = big_endian(keccak256(UTF8(domainName))) mod p
    scope  = big_endian(keccak256(UTF8(scopeName))) mod p

Here P2_tN is the BN254 Poseidon2 **permutation**, width N, using output state element 1. Domain-separation constants are their ASCII bytes read as big-endian field values:

    DS_QUERY = "TACEO_OPRF_zkProofport_query"
    DS_OUT   = "TACEO_OPRF_zkProofport_out"
    DS_KEY   = "TACEO_OPRF_bjj_key"
    DS_DLOG  = "DLOG Equality Proof"

    query     = P2_t4([DS_QUERY, address, domain, scope])[1]
    A         = beta * encode_to_curve(query)
    D         = k * G
    B         = k * A
    P         = B / beta
    nullifier = P2_t4([DS_OUT, query, P.x, P.y])[1]
    key_hash  = P2_t3([DS_KEY, D.x, D.y])[1]

The curve mapping, subgroup/scalar encodings and Chaum–Pedersen equality-of-discrete-log proof use the pinned [oprf-nr dependency](https://github.com/zkproofport/circuits/tree/f863434173489e402de18c70dedc6cef651b2dea/deps/oprf-nr). Private witnesses are D.x, D.y, beta, proof scalars e and s, and unblinded response P.x and P.y. The circuit checks curve/subgroup conditions, the nonzero canonical blinding scalar, response proof and published key hash/nullifier. See the [library and vectors](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/oprf-nullifier-libs/src/lib.nr).

Consumers MUST pin oprf_key_hash for the accepted proof type and compare domain and scope with the requested strings' reductions. Use separate OPRF keys per proof type when cross-type separation is desired: the query contains no circuit ID. With the same key, wallet, domain and scope, different wallet CIPs produce the same nullifier. Key rotation creates a new namespace.

### Authenticated evaluation

The evaluator authenticates wallet control before answering. The auxiliary oprf_request_auth circuit verifies a secp256k1 signature and binds the blinded point to that signer's wallet, public domain and scope. Its public ABI has 36 fields:

<!-- abi: oprf_request_auth -->
| Offset | Field | Type | Fields |
|---:|---|---|---:|
| 0 | digest | [u8; 32] | 32 |
| 32 | domain | Field | 1 |
| 33 | scope | Field | 1 |
| 34 | return | {point: {x: Field, y: Field}} | 2 |
<!-- /abi -->

The service recomputes the EIP-712 digest using domain type EIP712Domain(string name,string version), name TACEO:OPRF, version 1, and message type OprfRequest(string statement,string domainName,string scopeName,uint256 deadline), with statement TACEO:OPRF Request. It checks the string reductions and deadline before evaluation. The authentication circuit proves the digest signature and blinded query; the service enforces the deadline.

Authentication prevents arbitrary evaluation for candidate wallets. Privacy also depends on the OPRF key holders and evaluation policy: a key holder can compute candidate nullifiers. The reference test network's shared key and basic unauthenticated endpoint are described in [service configuration](reference-deployments.md#reference-service-configuration).

## OIDC email

CIP-3 derives:

    scope = keccak256(UTF8(scopeName))
    nullifier = keccak256(keccak256(email_exact_bytes) ∥ scope)

The signed email is used without case normalization. Provider and circuit ID are absent from the derivation. Equal email bytes and scope produce the same pseudonym across providers. A party knowing candidate emails can compute matches; scope changes separate contexts, not candidate knowledge.

## KProof signed identity

CIP-5 uses issuer-signed name, birth date and holder DID. Both nullifiers are shared by its ownership, age and region circuits:

    scope = keccak256(UTF8(scopeName))
    name_birth = keccak256(
      keccak256(ASCII("kproof/nullifier/name-birth/v1") ∥ name[64] ∥ birth[8])
      ∥ scope)
    holder = keccak256(
      keccak256(ASCII("kproof/nullifier/holder-did/v1") ∥ holder_did[96])
      ∥ scope)

Each label is 30 bytes. Name and holder DID are authenticated UTF-8 values, zero-padded to their indicated lengths; birth is eight ASCII digits YYYYMMDD. Scope is the full 32-byte Keccak result, without field reduction or OPRF evaluation.

The name/birth pseudonym persists when those values remain the same after reissuance; people sharing a name and birth date share that value. The holder pseudonym distinguishes signed holder DIDs and changes when the DID changes. Applications can use both according to their duplicate policy. Neither is a universal unique-person identifier. Known candidate values can be hashed to find matches. Equal scope intentionally links proofs across the three CIP-5 circuits.

KProof uses a **Poseidon2 sponge**, Poseidon2::hash(inputs, N) from noir-lang/poseidon v0.4.0, for issuer trees and status-key hashes. It is distinct from the wallet OPRF permutation. Exact encodings appear in [CIP-5](../CIPS/cip-5.md#credential-authentication).

## TLS claim account

CIP-7 derives:

    nullifier = keccak256(value_length_u8 ∥ value_zero_padded[32] ∥ scope[32])

The selected top-level account value is read from the committed response. Its member name, kind and scope are included in claim_hash. With NF_NONE = 2, length and value are zero: all proofs using that scope have the same result, so that mode supplies no account deduplication.

The derivation includes neither server origin nor member name. A consumer namespaces its records by authenticated service and claim policy, and chooses a stable account field for duplicate checks. Direct hashing permits matching known candidate account values. See [CIP-7](../CIPS/cip-7.md) for commitment and transport binding.
