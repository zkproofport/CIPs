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

A public pseudonymous value derived inside the circuit to support duplicate detection or controlled linkability. Direct-hash constructions permit matching known candidate values; wallet OPRF constructions additionally require the evaluator's secret key or an authorized evaluation. Exact rules are in [Nullifiers and Context](nullifiers.md).

## Profile version

A version of a CIP's statement, trust assumptions, input semantics and verification requirements. It is independent of the CIP number, lifecycle and software release versions.

## Circuit family

Related predicates or tiers sharing a credential model within one CIP. Each has a canonical ID and verification artifact, and can have a distinct ABI. The metadata uses `circuit-ids`.

## OPRF

An oblivious pseudorandom function: an evaluator applies its secret key to a blinded input, allowing the client to obtain a keyed output. Wallet profiles prove correct evaluation and bind it to the authenticated wallet and requested context.

## Policy commitment

A public hash of requested conditions, such as KProof's condition/region sets or a TLS claim. The consumer recomputes it from its request; the circuit opens it and evaluates that policy privately.

## Signer variant

A circuit package implementing a profile with a particular statement-signer trust path. Variants may share public inputs and nullifiers while requiring different witnesses, verification keys and deployed verifiers.

## Signed observation

A trusted signer's report about external data at a stated time, authenticated inside the circuit. Its meaning is the signer's observation at that time; the consumer applies the freshness policy.

## Domain separation

The use of explicit context so hashes or nullifiers created for one application, action, or protocol are not unintentionally reused in another.

## Reference implementation

A linked implementation demonstrating the specification. It is informative rather than normative unless a CIP explicitly states otherwise.

## Reference deployment

A deployed verifier recorded for reproducibility and interoperability.

## Conforming implementation

An independent implementation that proves the statement and preserves the public/private input semantics required by a CIP.

## Security review

A separately recorded assessment state: `None`, `Internal`, or `External`. See [CIP-0](../CIPS/cip-0.md) for status definitions.

Specification lifecycle, implementation maturity, deployment status, and security review are tracked independently.
