# Universal Agent-Ready Implementation Method

Version 0.1 | 2026-12-25 | Builder guidance; not certification or ARE assessment criteria.

The person responsible for a capability starts with one valuable, bounded task. Do not begin by buying a model, building an agent or publishing an MCP endpoint. Every stage produces an artifact and a stop/continue decision; stages can repeat. Use [templates](BUILDER_TOOLKIT.md) even offline.

| Stage | Owner's task | Minimum output | Exit gate | ARE adoption cross-reference |
|---|---|---|---|---|
| 1 Inventory | Select outcome and current alternative; inventory files, knowledge, services, dependencies and owners | Asset/capability card; task, baseline, audience, risk | Owner and purpose known; stop when no value | P0/P1 |
| 2 Assessment | Inspect data, semantics, discoverability, access, failure modes and acceptance; record missing evidence | Readiness gaps and prioritized tasks | Scope, evidence and exclusions clear; no score inferred from missing data | P1/P2/P5 |
| 3 Design | Specify contract, discovery scope, inputs/outputs, permission and effects, human approvals, fallback and oracle | Target capability card and test plan | Data use authorized; design controls for all material effects | P2/P3/P4/P5 |
| 4 Implementation | Clean files/knowledge, document services, improve workflows; adapt existing interfaces only as needed | Versioned artifact, method or integration plus change log | Native behavior works in isolated permitted environment; no uncontrolled exposure | P2–P6 |
| 5 Verification | Compare baseline vs agent-assisted task; check output and actual effects against oracle; run negative, failure and recovery cases appropriate to risk | Task record, evidence, independent/business review, gaps | Accepted task outcome, denial/recovery checks as applicable; unresolved critical gaps block release | P3/P4/P5/P7 |
| 6 Publication / enablement | Release to intended audience through local files, restricted catalog, documentation, API/GUI/CLI/MCP as suitable | Published revision, audience and permission, rollback/withdrawal plan | Owner approval, required independent review, privacy and permission checks; no public requirement | P7 |
| 7 Evolution | Monitor actual usage, errors, costs and value; review changes, feedback and revocation | Versioned recheck, action log, scale/revise/retire decision | Reassess material changes; stop ineffective or unsafe use | P8 |

Mapping to [ARE-A01](https://github.com/tubban1/agent-ready-engineering/blob/faed5b35c39d7f879adab92fceddfa7bd578f6b1/adoption/ARE-A01-agent-ready-implementation-checklist.md) is explanatory, not a replacement or linear equivalence. Where technical assessment is in scope use current ARE profile, S05/S08 and release decisions. No maturity label grants permission.

## Select the smallest adequate implementation path

| Path | When appropriate | Minimum safeguards |
|---|---|---|
| Local / file-based | OPC, small team, one-off analysis of already authorized files | Clean headings, IDs, units, effective dates, data minimization, authorized agent environment, no uncontrolled writes, human checks |
| Public knowledge / capability | Public catalog, terms, service description, open research fixtures | Provenance, revision, audience, accuracy, accessibility and no implicit invocation rights |
| Restricted connected workflow | Ongoing private data, repeated requests or tenant-scoped business state | Verified identity, least privilege, explicit consent, audit, revocation, isolation, readback and retention |
| Consequential actions | Write, dispatch, commitments or physical effect | Separate effects and authorization, explicit approval where needed, safe test environment, failure handling, independent effect oracle and rollback or compensation |

All paths are legitimate; none is a ranking. Read-only can leak data or trigger external effects. OAuth may be appropriate for private remote access, not for reading a public guide or running a local template. Existing native interfaces are valid. Agent provider availability is separate from our method.

## First week: practical owner checklist

1. Pick one measurable task and owner, name the existing manual path.
2. Inventory one to three relevant sources (local is fine), dates, units, authority, privacy, lifecycle and known ambiguity.
3. Write a capability card, including who may discover and use it, what is allowed, how to stop and what a correct result looks like.
4. Fix the highest-impact ambiguity or missing control; prefer reversible lightweight work.
5. Run a small baseline and candidate comparison with synthetic/redacted/authorized inputs in an appropriate agent environment; record counterexamples and what was not run.
6. Ask a qualified person who did not produce the result to check the output, evidence and limits before connecting real systems.
7. Decide whether to enable, revise or stop. Only then expand to a second task.

## Acceptance and rollout

For low-risk file-only analysis, a human recomputation/source check and no-write boundary can suffice for operational acceptance, not an ARE certification. For remote multi-user/private write workflows, require adversarial permission tests, independent state oracle, change management and rollback/compensation. No forced upload, account or API credentials for public method access; no forced publication of original documents. A commercial pilot is a separate scope agreement, not an approval shortcut.
