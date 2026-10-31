# Shared Verification Profiles

The requirements below are normative where a CIP explicitly incorporates them. Reference deployment choices, including client IDs and clock windows, are identified separately from circuit constraints. `MUST` and `MUST NOT` describe conformance requirements; a deployed circuit can enforce only the constraints described as in-circuit.

## Profile identity and compatibility

A canonical circuit ID names an integration statement; the profile and verification artifact identify a compatible proof. Consumers MUST identify the CIP profile version, signer variant, public-input layout and approved verification artifact. An unchanged ID or public-input count does not establish compatibility: OIDC's provider-key statement was added without changing its 214 public inputs.

Current reference source is [circuits b20a037](https://github.com/zkproofport/circuits/tree/b20a037fa01ca6dd30103f9fba5ce53d9150a47d); integration policy is [SDK/core 9646243](https://github.com/zkproofport/proofport-app-sdk/tree/9646243b5b8c87e170f74468f115fe7cd13a5976). The [artifact and deployment snapshot](reference-deployments.md) names each approved reference package, VK hash and recorded verifier. These are reproducible reference profiles, not a requirement that every independent deployment use ZKProofport's keys or application identifiers. A deployment using different trust anchors MUST identify that distinction and its own artifacts.

## Proof encoding and artifact identity

The reference artifacts use Noir `1.0.0-beta.19`, Barretenberg `4.2.0-aztecnr-rc.2`, UltraHonk with the EVM/Keccak transcript and zero knowledge enabled (`bb prove -t evm`). Proof and public inputs are passed separately:

```solidity
function verify(bytes calldata proof, bytes32[] calldata publicInputs)
    external view returns (bool);
```

Flatten public inputs in the CIP's declaration order. Each array element is one field; `[u8; 32]` is 32 fields, not one packed word. Nested arrays flatten in order. A `BoundedVec<u8, 64>` has 64 storage fields followed by one length field. Scalars occupy one field. Each field is encoded as one 32-byte big-endian value for the EVM call; booleans are 0 or 1. Byte, scalar and length bounds MUST be respected. The count excludes proof-internal fields.

Exact reference witness types and serialization are in the pinned compiled ABI for each package. Implementations targeting that package MUST match that ABI. An implementation using other tooling may use a different private representation while preserving the specified statement and public interface. A different proving system needs its own explicit verification profile.

Consumers MUST select verifier addresses and VKs from their trusted artifact configuration. A sender's claimed variant may select only among already approved variants and artifacts. Android and factory proofs have the same size; proof length cannot distinguish them. Validate variant selection by proof verification against the selected artifact.

## Wallet request signatures

CIP-1, CIP-2, CIP-4 and CIP-6 use the following exclusive modes, as implemented in [signed_message.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/coinbase-libs/src/signed_message.nr):

| Mode | Public input requirements | Digest signed by wallet |
|---|---|---|
| Challenge | Nonzero `signal_hash`; zero `domain_separator` and `action_hash` | EIP-191 personal-sign digest of the 32 signal bytes |
| Action | Zero `signal_hash`; nonzero domain and action hashes | `keccak256(0x19 || 0x01 || domain_separator || action_hash)` |

The EIP-191 prefix is `"\x19Ethereum Signed Message:\n32"`. A partial action, an empty request, or simultaneous action and challenge is refused. The wallet address MUST derive from the same secp256k1 key whose signature is verified.

An action hash is opaque to the circuit. The consumer MUST recompute the intended EIP-712 domain and structure hash and compare both. Nonces, expiry, recipient and any other authorization conditions belong to the consumer's action schema and policy; a valid signature alone does not enforce them. The credential's own chain/domain is distinct from the user-action domain and the proof-verification chain.

## Statement signer variants

CIP-1, CIP-2 and CIP-3 each have three packages with identical public input layouts and nullifiers, but different private witnesses, VKs and verifiers. The pinned [statement-signer library](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/statement-signer/src/lib.nr) supplies these trust profiles:

| Variant | In-circuit verification and trust anchors |
|---|---|
| `standard`, private kind 1 | Apple App Attestation CA 1 intermediate key; credential certificate and App Attest assertion for App ID `R4G32CVY29.com.masselabs.zkproofport`, production App Attest environment |
| `standard`, private kind 2 | Pinned server P-256 key verifying a signature over `SHA256(statement)` |
| `android` | Google Key Attestation CA1 RKP chain; hardware-generated P-256 key; accepted app/package/signing certificate; TEE or StrongBox; locked device and verified boot; RKP intermediate/attestation-key validity at the statement's time; signature over `SHA256(statement)` |
| `android_factory` | Factory chain under the pinned Google RSA root; hardware/app checks; statement signature; signed Play Integrity verdict bound to that statement signature |

Only kinds 1 and 2 are accepted in `standard`. The kind is private, so a consumer accepting that VK accepts both trust paths and cannot infer that a particular proof used an iPhone. Android variants are separate packages, not a third private kind in the standard package. CIP-4 and CIP-6 have no such statement signer dependency.

For App Attest, the credential and authenticator-data checks establish the approved App ID and production environment under the pinned intermediate. The assertion digest is `SHA256(SHA256(authenticatorData || SHA256(statement)))`. Stateful replay policy belongs to the consumer. The circuit authenticates the observation signature, while application behavior and the lookup source supply the observed credential state.

Android uses package `com.masselabs.zkproofport` and the pinned Play app-signing certificate digest. The key-attestation challenge is not read; the key's signature binds the statement. Factory certificate validity dates are not read, and no online Google revocation list is checked by these circuits. The factory profile instead also verifies a Play Integrity verdict: expected package, `PLAY_RECOGNIZED`, `MEETS_DEVICE_INTEGRITY` or `MEETS_STRONG_INTEGRITY`, and nonce equal to base64url of `SHA256(SHA256(statement) || r || s)` for the low-s statement signature. This profile does not assert a separate verdict timestamp freshness bound; the statement's public time is subject to consumer policy.

Statement signatures are P-256 `r || s` with low s. Exact anchors are pinned in [apple_ca.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/statement-signer/src/apple_ca.nr), [server_key.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/statement-signer/src/server_key.nr), [android_root.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/statement-signer/src/android_root.nr) and [play_key.nr](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/statement-signer/src/play_key.nr). These anchors are build-time constants. Anchor updates are distributed through rebuilt packages and corresponding VK/verifier configurations.

Standard witnesses carry `signer_kind`, `statement_sig`, credential TBS bytes/length and signature, attestation authenticator data/length, attestation client-data hash, and assertion authenticator data/length. Server witnesses use zero-filled unused App Attest inputs. Android witnesses carry the applicable certificate chain and signature; the factory variant also carries its integrity token and hash-pinned root/key inputs. Exact types and sizes are in each package's pinned ABI.

Signer test sources: [statement-signer](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/statement-signer/src/tests.nr), [App Attest](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/app-attest-libs/src/tests.nr), [Android key attestation](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/android-key-attestation/src/tests.nr), [Play Integrity](https://github.com/zkproofport/circuits/blob/b20a037fa01ca6dd30103f9fba5ce53d9150a47d/play-integrity/src/tests.nr).

## Coinbase status statements

All signer variants sign the same fixed binary layout for a given CIP. The circuit checks the indicated bindings; these are not JSON fields.

| Offset | Bytes | Field and check |
|---:|---:|---|
| 0 | 16 | UTF-8 `ZKProofport/AA/1` |
| 16 | 32 | Keccak-256 of the canonical circuit ID |
| 48 | 20 | Wallet, equal to the privately proven wallet |
| 68 | 8 | Unix time, big-endian, equal to public `attested_at` |
| 76 | 32 | CIP-specific Coinbase EAS schema UID |
| 108 | 20 | Coinbase attester contract |
| 128 | 32 | Attestation UID; signed, but not derived from the transaction in-circuit |
| 160 | 1 | Revocation flag, required to be zero |
| 161 | 32 | Digest signed by the wallet for this request |
| 193 | 32 | Public scope |
| 225 | 2 | CIP-2 only: country, equal to the transaction's country |

CIP-1 has exactly 225 bytes; CIP-2 has exactly 227. Their tags and schemas differ. The signer is trusted to bind the observed record to the wallet, schema, attester and status, and for CIP-2 to the same country. The circuit authenticates that report and checks its fields; it does not directly authenticate the network response or EAS storage.

## Consumer verification

Consumers MUST distinguish a valid proof of a statement from acceptance of an application's request:

1. Select an approved CIP profile, signer variant and trusted VK/verifier; validate encoding and exact public-input count.
2. Compare issuer roots and provider/audience values with the consumer's trusted configuration.
3. Compare scope, request/action hashes and requested predicate parameters. For CIP-2 this includes country set and inclusion direction; for CIP-3 provider, domain and any required nonce; for CIP-6 threshold and scorer.
4. Apply the consumer's clock window to public `now` or `attested_at`, where present.
5. Verify the cryptographic proof and enforce application replay/duplicate policy before accepting the action or credential result.

The order may be optimized while preserving these checks. A generated Solidity verifier handles cryptographic proof verification. The consuming contract or an explicitly authorized policy layer handles root, audience, clock, action and replay policy. Off-chain integrations use the corresponding SDK or application checks.

The reference SDK permits `clock - 900 <= public_time <= clock + 300` for Coinbase, OIDC and Human Passport. This deployment policy defines the accepted age of an observation. It performs requested-condition comparisons when the corresponding context is supplied; callers MUST supply that context or make equivalent comparisons. Mode-0 OIDC does not acquire nonce binding from supplying request context. Historical proof re-verification checks mathematical validity; acceptance of a new request additionally applies the current time window.

## Privacy and linkability

Private witnesses are omitted from the proof's public inputs. Data available to credential issuers, observation services and external provers depends on the surrounding integration.

Nullifiers provide deterministic identifiers within a scope. Wallet nullifiers use the wallet, public circuit tag and scope; OIDC nullifiers use the email and scope. A party holding candidate addresses or emails can recompute these values to find a match, including across scopes. Circuit tags and scopes separate the derived values, while the identifier's granularity remains a wallet or email.

Country lists and score thresholds are public policy inputs. Their specificity and use across repeated queries determine how much can be inferred about the underlying credential.

## References and security-review status

Reference implementations, SDK support, deployments and security reviews are tracked separately under CIP-0. Historical profiles retain their own artifact and nullifier definitions. Linked fixture generators and test sources provide reproducible review evidence.
