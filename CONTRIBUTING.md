# Contributing to CIPs

CIPs are open technical RFCs for privacy-preserving credential circuits. Contributions should focus on precise statements, explicit trust assumptions, implementation independence, and reproducibility.

## Proposal process

1. Open an issue describing the credential source and desired predicate.
2. Discuss the trust anchor, public information, privacy goals, freshness, revocation, and expected use of nullifiers.
3. Reserve or receive a CIP number after initial review.
4. Copy [`cip-template.md`](cip-template.md) and submit the specification as a pull request under `CIPS/`.
5. A reference implementation is optional while a proposal is `Draft`.
6. Moving to `Review` generally requires a reproducible implementation or test vector.
7. Moving to `Final` requires stable normative semantics.

## Review checklist

- [ ] Credential source is explicit
- [ ] Trust anchor is explicit
- [ ] Statement or predicate is precise
- [ ] Public inputs are specified
- [ ] Private inputs are specified
- [ ] Nullifier and linkability semantics are documented
- [ ] Freshness and revocation are considered
- [ ] Profile scope and boundaries are specified
- [ ] Reference implementation is pinned when available
- [ ] Deployment information is verified against deployment records
- [ ] Security-review status is explicit
- [ ] Conformance requirements are implementation-independent
- [ ] Circuit constraints and consumer acceptance policies are distinguished
- [ ] Profile version, compatibility and nullifier migration are explicit
- [ ] Signer variants, private signer choices and trust-anchor rotation are documented
- [ ] Reference ABI, VK digest, toolchain and per-variant deployment records are pinned
- [ ] Candidate-identifier testing and external prover/observer visibility are described

## Status changes

Specification, implementation, deployment, and security-review status are independent. A pull request that changes one should not silently imply changes to the others.

When proposing a status change, explain:

- which normative semantics have stabilized;
- which implementation or test vector supports review;
- whether any backwards-incompatible changes remain likely; and
- what security review, if any, has actually occurred.

## Style

Use neutral technical language. Prefer `reference implementation`, `trust assumption`, `known limitation`, and `reference deployment`. Describe maturity and security-review status factually. Present supported behavior, assumptions and verification responsibilities in neutral language. Keep shared qualifications in the relevant common section instead of repeating warnings in every proposal.

## License

Contributions to CIPs are released under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
