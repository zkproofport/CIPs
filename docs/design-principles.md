# CIP Design Principles

## Start with the capability

Explain what a holder can prove and how an application uses the result. Follow with credential authentication, input encodings and acceptance steps. Describe each assumption once where it affects those steps; link shared specifications for common rules and keep service configuration in the reference appendix.

## Selective disclosure

A credential proof should reveal only the information needed to evaluate its predicate. Public inputs must be listed explicitly, including policy lists, thresholds, provider identifiers, scopes, and nullifiers.

Describe identifier-matching semantics and data visible to a prover or observation service alongside the public/private input distinction.

## Explicit trust anchors

A proof is meaningful only in relation to its credential and issuer assumptions. Each CIP must identify trusted issuers, signing keys, Merkle roots, contracts, registries, schemas, or other external parameters and explain who selects or maintains them.

## Scope and domain separation

Nullifiers and contextual hashes should separate applications, campaigns, or actions where appropriate. A CIP must describe when two proofs are linkable, which inputs affect the nullifier, and what an application must keep stable for duplicate detection.

Nullifier storage is normally an application decision. An on-chain mapping, off-chain database, accumulator, or another registry may be used without changing the circuit statement unless the CIP explicitly requires a storage mechanism.

## Implementation independence

Reference implementations and application integrations should remain non-normative unless explicitly required by the specification.

## Verifier interoperability

The statement, public-input ordering, proof system, and verifier interface should be precise enough for independent provers and verifiers to interoperate. Differences in application transport or user experience are non-normative.

Distinguish proof validity from request acceptance. Consumers must compare trust anchors, requested conditions and time/request bindings against their own policy. Version incompatible profiles and identify each signer variant's VK rather than assuming a stable circuit ID implies compatible artifacts.

## Reproducibility

Reference source and deployment records should be pinned to a commit or release. Deployment addresses must be traceable to source-controlled artifacts.

## Profile boundaries

State the scope of credential authenticity, issuer authorization, freshness, revocation, key rotation and chain-state handling. Draft status records profiles whose parameters are being developed.

## Chain-independent verification where possible

A credential may originate on one system while a derived proof is verified on another EVM-compatible network, provided the statement, trusted source parameters, and public inputs remain well-defined. This does not make credential state automatically portable or current; freshness and revocation still require an explicit design.
