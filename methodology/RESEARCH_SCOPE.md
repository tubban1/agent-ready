# Agent-Ready Research Scope and Evidence Model

Version 0.1 | 2026-12-25 | Research agenda / candidate cross-domain questions, not formal evaluation criteria.

## Unit of study

A specific capability C and revision, task T, authorized actor/agent A, operating environment E, permission P, resource budget B, effect/risk K, comparator and independent acceptance oracle. Define who owns the capability, whom it is discoverable to, inputs/outputs, effects and boundaries. Changes to any material condition require a new observation or justified reuse. Distinguish target readiness, model/agent performance, adopter governance and outcome value. Reuse ARE's technical assessment tuple and current profiles; never double-count the same observation across domains.

| Object | Examples | What is studied |
|---|---|---|
| Information | PDF/Word policy, spreadsheet, dataset, catalog | Structure, provenance, scope, freshness, semantics, safe access |
| Capability/service | Human service, public offer, internal operation | Discovery, eligibility, input/output contract, escalation |
| Workflow | Inquiry, procurement, teaching preparation, experiment | Handoffs, approval, bounded effects, completion, recovery |
| Digital system/interface | API, CLI, GUI, MCP, SQL, file import, SDK | Technical readiness through ARE and applicable profiles |
| Governance/context | Owner, permission policy, review responsibility | Domain operating conditions, not person or AI intelligence scoring |

## Research questions and candidate observations

| Question | Observable evidence | Negative case / falsification |
|---|---|---|
| Can an authorized agent locate the applicable capability? | Task-based discovery trace and relevant result rate; audience rules | Wrong/obsolete resource; unauthorized metadata discovery |
| Can it correctly understand the task and semantics? | Input/output contract, unit and source verification, independent task outcome | Ambiguous units, stale version, prompt injection in documents |
| Can it act only as permitted? | Allowed and denied tests, scoped identity, approval evidence | Cross-tenant access or unapproved state change |
| Can it complete the intended task effectively? | Oracle/readback, time, effort and cost relative to baseline | Correct-looking output with wrong underlying state; no business advantage |
| Can failures be detected and recovered safely? | Fault trace, state transitions, repeat/idempotency and escalation tests | Duplicate effect, false success or unresolved failure |
| Can a different reviewer verify the claim? | Versioned scope, evidence references and independent validation | Missing logs, correlated repeats mislabelled independent |

These are candidate question families, not a new score, threshold or normative engineering rubric. Technical assessment uses the independent current ARE Specification/Assessment/Benchmark; organization and domain studies add only questions ARE does not own.

## Method

Predeclare task, hypothesis, control/baseline, variants, risk, sample plan, target/model/interface versions, acceptance, evidence access, missingness and analysis; use comparable inputs and budgets. Where feasible use blinded hidden oracle, separate implementation/evaluation authors, repeat with different clients and environments. Preserve failed, blocked and unknown runs. Synthetic, source-visible, runtime and authorized real-world evidence are distinct; provenance and digest do not prove truth. Document limits, confounds and sample dependence. A successful protocol call does not establish a successful business task. A pilot does not certify an organization. Reproducibility, privacy and independent review gate publication.

Use evidence states at the **observation level**: NOT_RUN, OBSERVED (unreviewed), REVIEWED, REPLICATED with outcome PASS/FAIL/BLOCKED/UNKNOWN only within the assigned protocol; independent review status and evidence type separate. These umbrella labels do not replace ARE statuses or release gates. Do not use an absent authorization as a failure of target quality or a public-fixture result as blinded evidence.

## Boundaries and priorities

In scope: readiness of external resources, capability representation, data and workflows, their digital interfaces, context-specific ownership and operating constraints. Out of scope: general AI intelligence or alignment, employee grading, compliance or clinical/physical safety certification, adoption mandates, unsupported predictions of ROI. Safely simulate high-impact effects; actual production exposure needs explicit owner permission and sector-specific oversight. In research prioritize independent ARE E00 evidence registry, Failure Detection, Communication & Execution, Native Engineering. New domains may reuse their results only when scope/versions match; do not redirect P0 effort into speculative domain growth.

Baseline: [ARE S03](https://github.com/tubban1/agent-ready-engineering/blob/faed5b35c39d7f879adab92fceddfa7bd578f6b1/specification/01-foundations/ARE-S03-scope.md) and [ARE unified architecture](https://github.com/tubban1/agent-ready-engineering/tree/02edbcd2f2d4a265bd7dcc79a6b99198f54123df/docs/research/ecosystem/unified).
