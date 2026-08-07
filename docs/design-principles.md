# CIP Design Principles

## Selective disclosure

A credential proof should reveal only the information needed to evaluate its predicate. Public inputs must be listed explicitly, including policy lists, thresholds, provider identifiers, scopes, and nullifiers.

## Explicit trust anchors

A proof is meaningful only in relation to its credential and issuer assumptions. Each CIP must identify trusted issuers, signing keys, Merkle roots, contracts, registries, schemas, or other external parameters and explain who selects or maintains them.

## Scope and domain separation

Nullifiers and contextual hashes should separate applications, campaigns, or actions where appropriate. A CIP must describe when two proofs are linkable, which inputs affect the nullifier, and what an application must keep stable for duplicate detection.

Nullifier storage is normally an application decision. An on-chain mapping, off-chain database, accumulator, or another registry may be used without changing the circuit statement unless the CIP explicitly requires a storage mechanism.

## Implementation independence

A CIP must be implementable without a specific SDK, mobile application, relay, prover service, or hosted verifier. Reference implementations demonstrate one construction; they do not define product dependencies.

## Verifier interoperability

The statement, public-input ordering, proof system, and verifier interface should be precise enough for independent provers and verifiers to interoperate. Differences in application transport or user experience are non-normative.

## Reproducibility

Reference source and deployment records should be pinned to a commit or release. Deployment addresses must be traceable to source-controlled artifacts. A reference deployment is evidence of reproducible verification, not evidence of a security audit.

## Honest boundaries

Unresolved credential authenticity, issuer authorization, freshness, revocation, key rotation, metadata, or chain-inclusion requirements must be explicit. Draft status is appropriate when upstream production parameters or trust anchors are not stable.

## Chain-independent verification where possible

A credential may originate on one system while a derived proof is verified on another EVM-compatible network, provided the statement, trusted source parameters, and public inputs remain well-defined. This does not make credential state automatically portable or current; freshness and revocation still require an explicit design.
