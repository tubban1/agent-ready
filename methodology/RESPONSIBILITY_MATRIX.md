# Responsibility and reuse matrix (P0.6)

v0.1 · 2026-12-25 · Proposed umbrella working governance, non-normative for ARE. See [audit](../audits/2026-12-25-COMMON-ARCHITECTURE-AUDIT.md), [existing governance](../governance/README.md), [release gates](../governance/RELEASE-GATES.md) and [Domain construction](DOMAIN_BUILD_STANDARD.md).

Four logical systems do not mean four deployments. Current three repositories stay separate. Research and Technology may remain logical responsibilities until real ownership/release separation is justified. Never move or rewrite historical evidence.

| Artifact / decision | Accountable authority | Responsible implementation | Consulted / independent check | Boundary |
|---|---|---|---|---|
| Mission, common vocabulary/requirements, profile composition, catalog | agent-ready umbrella maintainer | umbrella contributor | ARE/AEnt and domain reviewers | Candidate, no criteria or production status changes |
| Formal ARE specification, Developer Framework, assessment, benchmarks, profile definitions | ARE maintainers under S10 | ARE contributors | independent reviewers | No umbrella/AEnt override |
| E00 evidence, FD, Communication, Native research | ARE research owners | ARE research team | independent oracle and human reviewer | Keep plans, failures, provenance and versions; no commercialization interference |
| Cross-domain research questions and synthesis | umbrella research coordinator | contributing research/domain owner | independent domain/method reviewer | Source owner retains raw evidence; one study/observation ID |
| Technology mechanisms | owner of actual implementation (ARE/AEnt/other) | respective service team | consumer/security reviewer | Registry describes mechanism; no new universal API or runtime |
| Enterprise-specific STR/ORG/OPS/WRF/KNW, tasks/contracts | AEnt domain maintainer | AEnt researcher/builder | enterprise owner/independent reviewer | Reuse common CR/A01 and existing candidate IDs. Engineering stays ARE |
| Education/Science/other domains | designated domain owner before admission | domain contributors | qualified domain experts | D0 research pilot, no automatic service or new repo |
| Tenant data & business actions | actual capability/data owner / authorized delegate | client operator/approved agent | applicable security and qualified reviewer | Separate private consent, release/retention/withdrawal; no blanket upload |
| Independent adjudication and disclosure | designated independent review body for claim | reviewer | source/data owner consent | Not implementation contractor; conflicts documented and recused; self-review labeled |
| Commercial scope, implementation, maintenance | commercial delivery owner + customer agreement | delivery team | independent outcome reviewer | Payment cannot buy a PASS; no certification |
| DNS, OAuth, public endpoint, service releases | respective service/repository owner | service release team | security/real-client acceptance | No change via umbrella planning; explicit approval, no legacy aliases |
| Retirement and historical preservation | source authority | maintainer + evidence steward | review/consent as applicable | Delete obsolete active entry/help/config after approval; retain historical records isolated and labelled |

## Reuse and change admission

1. Identify the claim, task, owner, source and stable ID. Search existing S03/S04/S08, A01/T01–06/T08/T09, ARE profile catalogs, ecosystem seven-doc audit, domain registry, technology matrix, AEnt IDs and shared templates. Link pinned source, not copied definitions.
2. Classify overlap: same object/question/acceptance → reuse; same question but different context → overlay; truly distinct object/oracle → domain extension; mechanism → technology owner; unresolved → gap with counterexample. No new domain/criterion solely from a tool or file format.
3. Prepare a scoped PR with rationale, affected IDs, evidence class, review/negative cases, data/security implications and migration or retirement plan. Existing normative process remains S10; no formal ARE edit in an umbrella PR.
4. Independent review checks conflicts, accuracy, applicability and limits. Domain-specific acceptance requires qualified reviewer and authorized evidence. Public methods may be freely accessed; private processing remains under owner control.
5. Publish only the approved candidate/working artifact and source version. Use current canonical URLs; no new aliases/redirects/compatibility endpoints. On deprecation remove live navigation/registration and active tooling only with service-owner approval and verified inventory; historical fixed source/evidence is not an active route. Reassess material changes rather than rewriting earlier results.

## Distinguish stage namespaces

Umbrella DOMAIN_BUILD_STANDARD D0–D3 = domain dossier/delivery admission. ARE ecosystem DOMAIN_PROFILE_FRAMEWORK D0–D5 = research evidence advancement (proposed). AEnt M0–M5 = descriptive candidate enterprise observation maturity, not aggregate readiness. ARE current product/evaluator profile and evidence status are distinct. Never compare these literals without namespace; no auto-promotion by passing CI, hosting MCP or commercial engagement.

## P1 work after review

- Umbrella: trial common profiles with existing cards in 2–3 mixed resource tasks; no new runtime.
- AEnt: cross-reference five domain implementation guides to CRs and extend hybrid fixture task cards only when unique; use existing workbench tasks and tenant isolation. Independent buyer/owner permission needed for real pilot.
- ARE: keep E00, failure and communication/native studies on their own roadmap; optionally assess technically eligible components with existing profiles, never re-score past evidence.
- Education and Science: reuse existing synthetic D0/D1 task bank, secure domain reviewers and authorize real comparison before advancing; no fabricated evidence.
- Technology: consider shared implementation only after at least two independent consumers demonstrate actual reuse and require stable interface. No new repository/domain/endpoint by default.
