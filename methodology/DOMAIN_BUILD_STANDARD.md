# Domain Construction Guidance

Version 0.1 | 2026-12-25 | Umbrella working governance; no new formal assessment standard.

## Common architecture

A Domain applies the universal supply-side method in a particular context (who builds what capability, for whom and under what constraints). It adds task patterns, vocabulary, domain evidence, authority/risk and acceptance not already covered by ARE. Do not produce a domain agent as the default product. Domain resources may be human-operated or software, files or connected services. An interface or runtime is a Technology mechanism, not a separate application domain. ARE Engineering crosscuts all domains.

## Classification

Retain the upstream multi-axis [domain registry](https://github.com/tubban1/agent-ready-engineering/blob/02edbcd2f2d4a265bd7dcc79a6b99198f54123df/docs/research/ecosystem/unified/DOMAIN_REGISTRY.md). Primary domain owns question and evidence; tags add context, never independent counts. Stable lowercase IDs `dom:<slug>`; scale/persona, industry and deployment path are independent axes.

| Entry | Role | Current status / expression |
|---|---|---|
| Enterprise | Organization overlay (Strategy, Organization, Operations, Workforce, Knowledge + ARE Engineering) | AEnt existing prototype; manufacturing under Enterprise, no separate service |
| Education | Functional overlay (curriculum, teaching workflows, resources, accessibility and educator review) | Research pilot; no production endpoint |
| Science | Functional overlay (datasets, methods, experiments, provenance, reproducibility and reviewer acceptance) | Research pilot; no production endpoint |
| OPC / individual professionals / SMEs / groups | Scale/persona tags, cross-domain | File-first or connected patterns as warranted; not separate domains merely due to size |
| City, government, household, commerce, etc. | Candidate organization/function/industry overlays | Deferred or proposed per upstream registry; admit by evidence and owner, not homepage branding |

Case cross-axes: training in a manufacturer = Enterprise owner with Education/manufacturing tags unless education-specific research is primary. Public procurement = government owner with commerce tag. A dataset = technical DATA target plus Science overlay where research provenance matters.

## Composable profiles (candidate clarification)

For the planning composition, use [shared requirement IDs](COMMON_REQUIREMENTS.md), [concept model](COMMON_CONCEPT_MODEL.md), [conditional readiness](CONDITIONAL_READINESS.md) and [Profile specification](PROFILE_SPECIFICATION.md). Domain tags, resource forms, interaction modes and context are independent; a single task or enterprise may combine all forms. Apply current ARE assessment profiles separately. Existing D0–D3 gates here are domain dossier/delivery gates, distinct from ARE ecosystem research D0–D5 and AEnt descriptive M0–M5. See [responsibility and reuse](RESPONSIBILITY_MATRIX.md).

## Required dossier and ownership

Use [domain profile template](templates/domain-profile.md). Logical artifacts may be combined in one README for a small domain, expanded when evidence warrants; no placeholder repository factory.

| Artifact | Required content and acceptance |
|---|---|
| Foundations / Scope (candidate specification) | Object, builder, task, risk, applicability, exclusions, conflicts; explicit source versions |
| Research | Unique question, comparator, protocol, counterexamples, evidence and review |
| Implementation Framework / Guide | Cross-map seven stages to actual domain owner tasks and artifacts |
| Assessment (candidate) | Scoped observations, evidence requirements, unknown/blocked rules; technical items reference current ARE profile |
| Benchmark | Task-level fixtures, baseline, independent oracle, negative tests, version and limits |
| Toolkit | Reusable templates, offline/file-first and connected paths, access/effect and data boundaries |
| Reference Implementation | Only justified adapters, synthetic demo, source/tests; no claim of production |
| Case Studies | Distinguish illustrative, synthetic, observed, authorized client and reviewed evidence; consent and limitations |
| Commercial Products (if offered) | Optional deliverables, pricing basis, ownership, scope, acceptance, conflict and privacy separation |

Every artifact needs an owner, status, revision, dependencies, evidence references and release limitations. No duplicated formal criteria, inferred PASS, unapproved data or scientific claim. Public content methods require no tenant account; actual client engagement is separately authorized.

## Admission gates

- D0 proposal: scope, owner role, non-overlap review, research plan and no service claim.
- D1 prototype: practical dossier, synthetic/non-sensitive fixtures, usable implementation guide and independent-oracle plan; mark sources and known gaps.
- D2 authorized pilot: independent task verification, consent, review, failure evidence, comparison and bounded operational acceptance.
- D3 maintained delivery: service owner, release decisions, authorization/tenant tests where applicable, incident/retention/revocation, versioned repeat verification and independent review. Not certification or maturity of all organizations.

These are dossier development gates, not an ARE validity/score model. A domain may legitimately remain document-only; a separate repository or endpoint requires demonstrated ownership, independent release/security/data boundary and value. Registry and portal labeling must reflect the evidence; no fictitious active service. Production routes, repository rename and OAuth changes require separate approval per [release gates](../governance/RELEASE-GATES.md).
