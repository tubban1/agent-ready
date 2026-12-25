# Composable Profile specification (P0.5)

v0.1 · 2026-12-25 · PLANNING SPECIFICATION CANDIDATE, not an ARE profile or certification. Use existing [domain dossier](templates/domain-profile.md), [common requirements](COMMON_REQUIREMENTS.md) and [condition tuple](CONDITIONAL_READINESS.md). Source: ARE DOMAIN_PROFILE_FRAMEWORK and DOMAIN_REGISTRY; the umbrella domain guidance remains existing implementation procedure. This document defines composition semantics rather than duplicating the domain dossier.

## Separate kinds of profile

| Layer | Purpose | Examples / authority |
|---|---|---|
| Domain tags | Organization/environment, function, industry; one primary question owner and secondary tags | dom:enterprise, dom:education, dom:science, dom:government, dom:household, dom:manufacturing; existing domain registry status unchanged |
| Resource | Multiple resource forms in a capability/task | document, tabular file, database, digital service, person-provided service, physical resource; labels for planning only |
| Interaction | One or more actual paths per task/transition | manual, local file, GUI, CLI, API, MCP, SQL, SDK, event/message, physical interface; independent of resource |
| Context | Task-specific deployment, audience, effect, sensitivity, scale/roles, regulation, risk, lifecycle | OPC/SME/group; public/restricted/local; read/draft/write/dispatch/physical; dynamic or one-off; private data; cross-boundary |
| Technical assessment | Distinct existing authoritative profile/version for digital target | MCP_V55 (32 existing product pilot items), NATIVE_PILOT (32 experimental), offline adopter pilot (23, separate axis); select using current ARE authority, never invented by overlay |
| Study | Research overlay/task/oracle/hazard and evidence scope | Existing DPR IDs and task bank; use E00 and original study version, not a new maturity label |

The word Profile here means a **planning composition** referencing those layers, not an approved engineering evidence profile. Track target type and primary perspective per S03; OPC is a persona, manufacturing industry, education function, not mutually exclusive enterprise types. No requirement to create a new ID for every combination.

## Record contract

A composition is a versioned extension of the existing domain dossier and capability/task cards. Record composition_id, revision/status, owner/reviewer, primary_domain, secondary_domains, resource_forms[], interactions[], context (scale optional, audience, effects, risk and data classification), capability/task and C/A/T/E/P/B/K references, applicable CR IDs with rationale, exclusions with rationale and undecided IDs, domain-specific references, technical assessment reference per digital target or explicit none reason, evidence/acceptance, dependencies, conflicts, release/withdraw and source versions. Record private values privately; reference profiles/IDs publicly. A domain may have multiple profiles; a profile may span several resource forms and interactions.

## Deterministic composition procedure

1. Select actual capability/task; choose primary domain based on the question/owner, other context as tags. Do not infer maturity from size.
2. Inventory resources and interaction transitions; add context and constraints. Select relevant CRs; deduplicate by CR id. Each selected requirement may have multiple evidence needs tied to scoped transitions. All CRs are explicitly applicable, excluded with rationale or undetermined. Unknown must not silently become excluded.
3. Add domain-specific items by existing namespaced IDs and source version. If same question/evidence overlaps, record crosswalk and one primary claim owner; distinct independent observations needed for distinct empirical assertions. No inheritance from enterprise to education except shared method/questions.
4. Apply current ARE technical profile separately to each eligible target/task. For source-only use explicit source review limits; an API and MCP serving same capability can warrant matched comparisons, not merged criteria. Adopter pilot distinct from product profiles; reference AEnt candidate items only for context.
5. Resolve constraints conservatively: deny takes precedence; if two overlays impose incompatible obligations, HOLD impacted task until authorized domain owner resolves and documents; no downgrade of risk by optional tag. Exclusion may not bypass applicable authority or safety.
6. Produce one versioned task evidence record with evidence references and independent review; reuse evidence only with conditions matched and original identifiers preserved. Advance/retest only by existing domain release gates and ARE governance if changing its rules.

## Examples (design fixtures, no actual results)
| Composition | Layers | Candidate applicability and evidence |
|---|---|---|
| P-EX-01 OPC invoicing | enterprise; document+tabular file; local/manual; owner-authorized read; no new service | CR-01–04, 06–07, 09–13 as appropriate; CR-08 missing data handling; CR-05/14 if dependencies material; recompute; no technical verdict unless separately scoped |
| P-EX-02 same enterprise RFQ | enterprise/manufacturing/commerce; Word/Excel, ERP, human, stock; file+API+GUI+manual; restricted draft | All CRs considered, per-transition applicability; ENT-OPS-02/KNW-01/etc; Native/MCP as suitable per target; independent price/oracle + no-send |
| P-EX-03 industrial training | education primary, enterprise/manufacturing secondary; materials + LMS + teacher; local+GUI | Pedagogical oracle owned by educator, business governance AEnt only where applicable; no real student records fixture |
| P-EX-04 research lab | science; dataset + instrument + notebook; file+CLI; restricted read | Version and independent rerun; physical testing outside digital assertion |
| P-EX-05 city inquiry | government primary, city secondary; public policy file + catalog + official; file+web/manual; public read | Public eligible source, deny access to private case; no OAuth for anonymous public inquiry; separate case workflow |
| P-EX-06 household | household; notes + calendar + person; local+GUI; private read/draft | Consent and conflicts checked; no automatic external commitment |

Use [example manifest](../registry/profile-examples.json) for structural fixtures only. It references CR IDs and the three axes but is neither a production registry nor a new schema/API. The CI verifies ID resolution/partition and conflict disposition, not readiness or actual domain evidence.
