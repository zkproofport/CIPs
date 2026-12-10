# Shared Verification Profiles

CIPs describe the credential a proof authenticates, the condition it evaluates, and the values a consumer checks when accepting it. Sections incorporated by a CIP are normative for that profile. Deployment addresses, service settings and artifact hashes are recorded in the [reference snapshot](reference-deployments.md).

## Proof interface

The reference implementations use Noir 1.0.0 and Barretenberg 6.0.0, with zero-knowledge UltraHonk and the EVM/Keccak transcript. Solidity verification takes a proof and an ordered `bytes32[]` of public field elements. Each element is encoded as a 32-byte big-endian field value. Arrays flatten in declaration order; a public `[u8; 32]` occupies **32 fields**, not one. A `BoundedVec` flattens its entire storage followed by its length. Booleans are 0 or 1, and integer/byte bounds are circuit constraints.

ABI counts exclude proof-internal fields. The [inventory](reference-artifacts.json) records exact field names, types and offsets. Consumers select the CIP profile, package variant and verification key together. A matching circuit ID or input count alone does not identify a compatible verifier.

## Wallet request binding

CIP-1, CIP-2, CIP-4 and CIP-6 authenticate a secp256k1 request signature from the credential-linked wallet in one of two modes:

| Mode | Public fields | Signed digest |
|---|---|---|
| Challenge | Nonzero signal_hash; zero domain_separator and action_hash | keccak256("\x19Ethereum Signed Message:\n32" ∥ signal_hash) |
| EIP-712 action | Zero signal_hash; nonzero domain_separator and action_hash | keccak256(0x1901 ∥ domain_separator ∥ action_hash) |

The request signature and credential resolve to the same private wallet address. The consumer MUST compare these public fields with its requested challenge or typed action. It defines the action's nonce, deadline and replay policy. The OPRF domain is separate from the EIP-712 domain_separator.

## Statement signer variants

CIP-1, CIP-2, CIP-3 and CIP-4 authenticate an observation using these packages:

| Variant | Authenticated path |
|---|---|
| standard | Either Apple App Attest, rooted in the pinned Apple App Attestation CA 1, or the pinned server P-256 key signing SHA256(statement) |
| android | Google RKP CA 1 certificate chain to an Android TEE/StrongBox P-256 key, approved application identity and locked verified boot |
| android_factory | Google factory RSA root chain to the Android key, plus a signed Play Integrity verdict bound to the statement signature |

The standard package's signer kind is private: accepting that VK accepts both Apple and server paths. Its Apple path authenticates the app `R4G32CVY29.com.masselabs.zkproofport`, production AAGUID, relying-party hash and a positive assertion counter. Android paths authenticate `com.masselabs.zkproofport` and the pinned Play signing certificate digest. The RKP path checks certificate validity against the statement time. The factory path requires PLAY_RECOGNIZED and device or strong integrity; its nonce binds SHA256(statement) and the low-s P-256 signature. Factory certificate time and Google revocation-list checks are service responsibilities.

Statement P-256 signatures use low-s form. Root certificates, application identities and the server key are compiled constants; changing them changes the circuit artifacts. Exact anchors and checks are in the pinned [statement-signer library](https://github.com/zkproofport/circuits/blob/f863434173489e402de18c70dedc6cef651b2dea/statement-signer/src/lib.nr). Consumers select the variants their observation policy accepts.

## Wallet status observations

CIP-1, CIP-2 and CIP-4 combine a signed transaction with an authenticated status observation. The observation signer associates the credential UID with the wallet and reports its state at attested_at. The circuit authenticates that report and its bindings; the report supplies credential-state authenticity.

| Byte offset | Bytes | Value |
|---:|---:|---|
| 0 | 16 | ASCII ZKProofport/AA/1 |
| 16 | 32 | keccak256(UTF8(canonical circuit ID)) |
| 48 | 20 | Credential-linked wallet |
| 68 | 8 | attested_at, big-endian Unix seconds |
| 76 | 32 | Credential schema |
| 108 | 20 | Attester address |
| 128 | 32 | Attestation UID |
| 160 | 1 | Revoked flag, required to be zero |
| 161 | 32 | Wallet request digest |
| 193 | 32 | OPRF scope as a big-endian field encoding |

CIP-1 uses these 225 bytes. CIP-2 appends the same two-byte country authenticated in its transaction (227 bytes). CIP-4 appends an eight-byte big-endian expirationTime (233 bytes), requiring zero or a value strictly greater than attested_at.

The consumer MUST enforce an observation-age policy against its own clock. The reference SDK accepts up to 900 seconds in the past and 300 seconds in the future. Applications needing another state check obtain a new observation.

## Acceptance

An application accepts a proof by:

1. Selecting the expected CIP profile and variant and verifying against its pinned VK or compatible deployed verifier.
2. Comparing public trust anchors and policy values with its configuration: issuer root, OPRF/status key, audience, domain, threshold or committed condition set as applicable.
3. Comparing request bindings and applying its clock policy to the public time or date.
4. Applying the [nullifier scheme](nullifiers.md) for that profile and recording accepted requests/nullifiers when duplicate prevention is required.

These comparisons are part of conformance even when the low-level proof verifier is called directly. The ZKProofport SDK's checkProofIssuer provides root/key and observation-time checks; request comparison depends on supplied request context. Applications supply their action policy and duplicate store.

## Privacy and service visibility

Public policy values and pseudonyms are visible to the verifier. Private witnesses stay out of the proof, while software collecting credentials or preparing witnesses may see them. Observation services see the credential information they authenticate. KProof's service processes signed Mobile ID entries and credential-status requests. TLS session participants have the visibility provided by their transport protocol.

Linkability follows the selected nullifier construction. Wallet OPRF evaluation adds a secret-key service and authenticated requests; email, Mobile ID and TLS claim nullifiers hash credential values directly. The [nullifier specification](nullifiers.md) states candidate-matching and rotation behavior for each family.

## Versioning and migration

A CIP profile version tracks changes to the statement, trust anchors or input/nullifier semantics. A circuit's release version and compiled VK have their own identities. Toolchain rebuilds can require new VKs without changing a CIP's logical profile.

Consumers retain the old profile and VK while accepting old proofs, and select new artifacts explicitly for new proofs. Wallet OPRF profiles create a new nullifier namespace relative to earlier address-hash profiles. Preserve old duplicate records under their original namespace; carrying eligibility across versions requires an application-defined migration. KProof's shared nullifiers and TLS claim commitments have their own rules in their CIPs.
