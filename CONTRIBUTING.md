# Contributing to CIPs

CIPs describe useful credential proofs precisely enough for an application to verify them and an independent implementer to reproduce their semantics.

## Proposal process

1. Open a discussion describing the credential and desired predicate.
2. Agree the scope and reserve a CIP number.
3. Use [the template](cip-template.md) and submit the proposal under CIPS/.
4. Include a reproducible implementation or test vector when moving to Review.
5. Move to Final when the normative semantics are stable.

See [CIP-0](CIPS/cip-0.md) for lifecycle and metadata rules.

## Review

A review should establish that:

- the credential, authentication and predicate are clear;
- the public ABI, private witnesses and policy encodings match the reference;
- consumer comparisons, time and nullifier behavior are specified;
- profile versions, variants and migrations are explicit;
- source, VK and deployment references are reproducible; and
- implementation and security-review metadata describe the available evidence.

A family can use circuit-ids for multiple predicates sharing a credential model. An artifact/toolchain rebuild does not automatically change the logical profile, but it must update the reference keys.

## Updating references

Update the pinned revisions and package mapping in scripts/reference_snapshot.py, fetch the required objects locally, and run:

    python3 scripts/reference_snapshot.py
    python3 scripts/reference_snapshot.py --check
    python3 scripts/check_docs.py

The generator reads git objects without changing source checkouts. Review generated ABI/VK/deployment changes with their affected CIP text. The document checker verifies local links, pinned source paths, metadata and published ABI tables.

## Style

Lead with the capability and use case, then describe authentication, inputs and verification. Use concrete conditions and exact encodings. Explain each assumption where it matters and link shared rules instead of repeating cautionary sections. Put operational configuration in the reference appendix.

Specification, implementation, deployment and security review have separate statuses. Record a status change with its supporting evidence; updating documentation alone does not imply a new audit.

## License

Contributions are released under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
