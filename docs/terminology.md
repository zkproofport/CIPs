# Terminology

## Credential

Data issued or asserted by an external source about a subject. A credential's meaning depends on its issuer, format, and validation rules.

## Attestation

A signed or registered assertion. An attestation may be represented by a transaction, registry entry, EAS record, JWT, or another credential format.

## Predicate

The boolean or committed statement evaluated over credential data, such as membership in a country list or meeting an age threshold.

## Circuit

A constraint system that proves a predicate over public and private inputs.

## Proof

A cryptographic object showing that a circuit's constraints were satisfied for some private witness and the supplied public inputs.

## Prover

Software or a party that constructs a proof from public inputs and a private witness.

## Verifier

Software or a smart contract that checks a proof against public inputs and a verification key.

## Public input

An input disclosed to the verifier and cryptographically bound to the proof.

## Private input

Witness data used by the prover that is not directly disclosed by the proof.

## Trust anchor

An external root of meaning or authenticity, such as an issuer key, authorized-signer root, contract address, schema identifier, registry, or provider policy.

## Scope

Application or action context used to separate nullifiers or other domain-specific values.

## Nullifier

A public pseudonymous value derived inside the circuit to support duplicate detection or controlled linkability without revealing the underlying identifier.

## Domain separation

The use of explicit context so hashes or nullifiers created for one application, action, or protocol are not unintentionally reused in another.

## Reference implementation

A linked implementation demonstrating the specification. It is informative rather than normative unless a CIP explicitly states otherwise.

## Reference deployment

A deployed verifier recorded for reproducibility and interoperability. A reference deployment is not a security audit and does not by itself establish production readiness.

## Conforming implementation

An independent implementation that proves the statement and preserves the public/private input semantics required by a CIP.

## Security review

A separately recorded assessment state: `None`, `Internal`, or `External`. `External` requires evidence. Specification lifecycle status does not imply a particular review state.

## Draft circuit and production integration

A Draft or experimental circuit may demonstrate a predicate without resolving a production credential's issuer, schema, authenticity, freshness, or revocation model. A verifier deployment demonstrates proof verification only; it does not complete the credential integration.
