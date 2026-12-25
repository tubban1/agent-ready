# Conditional readiness model (P0.4)

v0.1 · 2026-12-25 · RESEARCH CANDIDATE / NON-NORMATIVE. Reuse ARE S03/S04/S05, not a replacement. [Evidence and sources](../audits/2026-12-25-COMMON-ARCHITECTURE-AUDIT.md).

## Scope and condition vector

ARE's S03 records (S,A,T,E,P,B,K). For shared planning denote C as the bounded capability identity/revision; map C to S **only** when the ARE target is in scope. C can be a nondigital resource/service, never automatically admit it to ARE. Readiness R(C,A,T,E,P,B,K) is a conditional claim with evidence and uncertainty, not an intrinsic number.

| Parameter | Record before evaluation |
|---|---|
| C | Identity, revision, contract, dependencies, initial state, accountable owner |
| A | Agent/client/host/model/config (or human comparator), identity/role; unknown model revision explicit |
| T | Task, expected actual outcome, operating scope, comparison baseline |
| E | Resources, interface mode(s), source authority, environment and fault conditions |
| P | Permitted audience/read/write/dispatch/effects, principal, tenant, expiry, approval, revocation; public access may use no account |
| B | Time, effort, money, compute, limits and human review budget as material |
| K | Predeclared acceptance/oracle, effect severity, domain rules and stop conditions |

Use [common requirement IDs](COMMON_REQUIREMENTS.md) as planning questions. The existing ARE S04 candidate attributes and G01–G08 guide engineering only; resource efficiency cross-cutting. Nontechnical context may use analogous questions without claiming formal equivalence.

## Decision method (candidate operational guidance)

1. Define task, baseline and claim type: target readiness, consuming agent performance, adopter governance, business value. A test may collect evidence for several claims but adjudicate separately. No conversion, aggregate scores or automatic certification.
2. Select profile composition; for each relevant CR mark applicable, not applicable with reviewed reason, or applicability unknown. Select relevant official/current ARE evidence profile separately; don't evaluate nontechnical claims with MCP or Native score.
3. Before testing resolve relevant authority and risk; unresolved high-impact or unauthorized effects HOLD. Missing permission → BLOCKED for that test, not failure of target. No action on private resources merely because a user possesses a file or token. Public method access does not require enterprise OAuth.
4. Record plan, attempted, observed, adjudicated, oracle, actual effects, evidence class and review independently. Use PASS only for an applicable observation satisfying predeclared oracle, FAIL only contradicted observation, BLOCKED observed unmet prerequisite, UNKNOWN insufficient evidence, NOT_APPLICABLE reason. NOT_RUN is execution status, not a pass. Preserve negative/missing evidence and all planned denominators. A relevant failed/unknown critical control prevents favorable enablement. Review and release authorization remain independent.
5. For each applicable requirement, link evidence and limitations; conditions and evidence decide whether enable bounded task, revise/retest, hold or retire. No weights. Composition requires every in-scope critical transition supported and cross-boundary evidence; not all components passing.
6. Record baseline comparison with same conditions, cost/time per attempted and accepted task (zero accepted → undefined), user/qualified reviewer, independent oracle and conflicts. An oracle can be independent program or qualified human with justified judgment; implementation team self-check is not independent review. A passing build or synthetic test proves only those tested artifacts.
7. If any material C/A/T/E/P/B/K changes, record delta and require scoped retest or justified evidence reuse approved by owner/reviewer. Revoked authority stops activity. No old score translation or compatible legacy endpoint.

## Condition examples (illustrative)

| Scope | Decision if evidence described | Non-transferable |
|---|---|---|
| OPC local spreadsheet, read-only, owner-authorized, expected sum | If independent arithmetic matches, local task can be accepted under given conditions; no claim about public discoverability or remote auth | Missing currencies/IDs, sensitive data in unauthorized agent host, future refresh |
| Same company, remote ERP draft with write | Need identity, effect boundaries, denied action and independent readback/duplicate tests; missing permission BLOCKED/HOLD | Excel acceptance does not imply ERP write safe |
| Same ERP via CLI vs MCP | Matched task/permissions/initial state/budget/agent; choose current applicable ARE profile separately | NATIVE_PILOT not empirically equivalent to MCP_V55 |
| Teaching plan vs grade submission | Public materials may be used locally; grade submission is protected consequential effect and requires appropriate oversight | No student performance rating from lesson fixture |
| Instrument analysis vs actuator | Digital evidence may establish output; physical effect needs qualified safety authorization and physical oracle | Digital PASS cannot establish actuator safety |
| Household manual reservation | Human-only commitment may be appropriate, with agent preparing info | Human consent cannot be inferred from agent intent |

## Research agenda

Hypotheses, not findings: structured contracts improve bounded task accuracy; composing independent scopes exposes previously hidden handoff failures; condition-conditioned measures better predict outcomes than organization size or technology. Test with matched task inputs, version, risk, comparator, preregistered endpoints/denominators, negative examples and independent review. Compare hybrid representations; preserve unmeasured real-world outcomes. ARE E00 and Failure Detection / Communication / Native remain priority and own their original experiments.
