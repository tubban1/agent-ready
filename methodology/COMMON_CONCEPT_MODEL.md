# Shared conceptual model (P0.3)

v0.1 · 2026-12-25 · RESEARCH CANDIDATE / NON-NORMATIVE. Logical vocabulary only; not a new storage schema, wire protocol, identity provider, score or API. Reuse [existing cards](BUILDER_TOOLKIT.md), ARE S03/S05/S08 and AEnt shared evidence fields ([sources](../audits/2026-12-25-COMMON-ARCHITECTURE-AUDIT.md)). Stable identifiers are local to their owning namespace; references are typed and versioned.

| Concept | Meaning and minimum information | Existing representation / mapping |
|---|---|---|
| Actor | Person, organization, agent, service principal or role; identity/role, authority references, audience; identity ≠ permission | S03 A/P, AEnt principal/owner/reviewer, T04 |
| Resource | Digital, informational, physical or human-provided resource; ID, revision/time, owner, class, access, dependencies | S03 DATA/SOFTWARE etc., capability card, AEnt source/resource; person retains agency |
| Knowledge | Descriptive or prescriptive claim about resources/process; authority, source, effective period, units, uncertainty/conflicts | S04 UNDERSTANDABLE, G02; KNW-01–04; not always structured database |
| Capability | Bounded offered operation/service with actor/owner, inputs, outputs, preconditions, allowed audience and effects | A01 T02/T03, capability card, AEnt operation; human-only service valid |
| Task | Intent for a specified outcome and oracle, target revision, actor/context/budget, constraints | S03 T/K, T01/T05, AEnt task_id |
| Process | Ordered/conditional task and state transitions, responsibility and dependencies, handoff and stop | S03 BUSINESS_WORKFLOW/G08, OPS-01/02 |
| State | Relevant observed or expected condition with authority/source/time and version; not necessarily directly visible | S05 native effect oracle, AEnt initial_state/effects |
| Event | Attempt, trigger, delivery, acknowledgement, invocation, transition, observation or revision; actor/time/correlation, causal link when known | E02 lifecycle, run/observation IDs; receipt ≠ transition |
| Constraint | Applicable policy, permission, budget, safety, privacy, physical or domain rule; issuer, scope, expiry, precedence | S03 P/B/K, T04, AEnt risk/allowed_effects |
| Evidence | Record linking a claim and observation to exact target, task/run, source/revision, oracle, verdict, uncertainty, review and access | S05/E00, AEnt observation_id/artifact_id, task evidence card |

## Relationships and cardinalities (logical; no required serialization)

- Actor owns/stewards zero or more Resources/Capabilities; a Capability has an accountable owner role for its scope (multiple participating roles allowed). Actor may consume a Capability only under applicable Constraints; the grant is scoped, not inherited from discovery.
- Knowledge references one or more Resources, States or Constraints; conflicting claims coexist with explicit applicability and provenance. Unknown authority is not resolved by model confidence.
- A Capability uses zero or more Resources, publishes a contract to a specified audience and permits bounded effects on State. Access may be via a person, local file, DB, GUI, API, CLI, MCP, or combinations. Publication is optional and audience-scoped.
- A Task binds one or more Capabilities, Actor(s), expected outcome and relevant Constraints. A Process composes Tasks and transitions (parallel/conditional/retry allowed); its claim depends on all critical transitions, not on component PASS counts.
- An Event is tied to a run/attempt and may indicate a transition from prior State to observed State; record distinction between delivery, actually triggered agent inference, execution and verified effect.
- Evidence supports/disputes a Claim about a specific Task/Capability/State/Constraint; it references one or more observations/artifacts with provenance. Multiple requirements can reference one evidence_id; independent unit is defined by study, not number of references.
- Constraints may deny any relation; absence of an explicit grant is not permission. Where rules conflict, explicit deny and unsafe uncertainty block affected action until competent resolution. No deletion of evidence to hide contradictions.

## Identity and data mapping

Current Engineering uses S03 target identity/revision and assessment profile; AEnt uses enterprise_id/scope_id/process_id/unit_id, task_id/case_id/plan_id/trial_id/run_id, observation_id/artifact_id, policy_version/knowledge_version and effect identity. Preserve these fields and owners. A logical reference needs namespace, local ID, revision (or explicit UNKNOWN), type and permitted access. Reuse existing ledgers; private cross-references may stay entirely in authorized custody. Hash is integrity evidence, not proof of identity, runtime version or truth. An Actor can be both owner and operator but not its own independent reviewer. Store no secrets or protected content in public registries.

## Worked hybrid example (illustrative, not tested)

A manufacturer receives an RFQ. Actors: buyer, sales role, authorized agent and ERP principal. Resources: Excel product sheet, Word discount rule, ERP inventory record, email, physical stock. Knowledge: approved units and quote validity; discrepancy between Excel and ERP becomes an explicit conflict. Capability: create review-only quote draft. Task: answer RFQ with a draft; Process: identify SKU → check authoritative inventory → apply valid pricing rule → draft → buyer verifies and decides send. State: inventory at observed time, draft ID/status. Event: query, draft creation, readback and reviewer decision. Constraint: no shipment, payment or send; read permission limited. Evidence: independent price recomputation, draft-state readback and negative send test. The same ten concepts describe this process and a one-person local spreadsheet task; only applicable controls differ. Physical inventory requires separate evidence if claimed; digital state alone cannot establish it.

Unresolved research questions: sufficiency of concept vocabulary, cross-domain semantic interoperability, time-varying authority, inaccessible physical states and multi-party conflict resolution. Record counterexamples and do not treat schema consistency as empirical validation.
