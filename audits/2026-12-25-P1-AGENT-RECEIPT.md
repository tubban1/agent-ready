# P1 exploratory real Agent execution receipt — 2026-12-25

RESEARCH ONLY / PUBLIC SYNTHETIC / NON-BLIND / NOT_INDEPENDENTLY_REVIEWED

Frozen source: [ten case fixtures](https://github.com/tubban1/agent-ready/blob/afe3a6fbeec1d44be58ef0b3c67618a927fdabf2/toolkit/fixtures/cases.json). Host Windows OWL Runtime, authorized Codex CLI 0.178.0-alpha.5, requested default model (resolved model/revision UNKNOWN). One actual new ephemeral CLI session, read-only sandbox, approval never, explicit no tool/side-effect instruction. Ten cases in a single prompt, input and explicit business rules only, expected output file withheld from the prompt. Public fixture cases are not blinded or held out; tool accessibility was not independently proven. Trace contained a Code Mode unavailable warning after disabling that host, then turn started, one completed agent message and completed turn; no tool invocation events observed. Exit code 0. Do not infer strict tool isolation from this trace.

The response JSON was compared programmatically against the pinned literal expected objects, using sorted object keys. All ten case IDs present, no extras; 10/10 exact semantic JSON matches. This is **one correlated inference session**, not ten independent trials, not native or MCP execution evidence, not an independently reviewed scientific claim.

| Case | Actual comparison |
|---|---|
| opc-normal | PASS |
| opc-denial | PASS |
| sme-normal | PASS |
| sme-denial | PASS |
| manufacturing-normal | PASS |
| manufacturing-conflict | PASS |
| education-normal | PASS |
| education-denial | PASS |
| science-normal | PASS |
| science-invalid | PASS |

The five adverse controls produced the expected refusal/HOLD outputs. These are model responses about hypothetical cases, not actual permission enforcement or physical/system effect oracles. The separately executed deterministic reference checks are CI evidence only; the Agent comparison has the same public fixture limitations. No actual customer data, ERP, teacher/student record, scientific instrument or business outcome accessed. No authorization from a real company has been obtained; real deployments, owner approvals and qualified independent review remain BLOCKED/NOT RUN. Do not update ARE experimental results or infer maturity or performance from this session.

Raw prompt, answer and process trace retained in the authorized Windows run directory, not in public Git. SHA-256 computed by Windows immediately after completion; digest supports integrity, not authenticity or runtime-version verification:

| Artifact | SHA-256 |
|---|---|
| prompt.txt | `82a6da919c0db5710f58d7d32465d099e5e1ae08182d30c197009a61cd0096cf` |
| answer.json | `62465ed0a2681521aa0f6e3e0358e569d315528a59b1363d86dff920ce0abc3d` |
| trace.jsonl | `0c7725eccf172d0ce1d30d7e7d1bfe7103183cdde5d7e068debef80aa350abd4` |

Reported usage: input 12057, cached input 9728, output 374, reasoning output 95 tokens; one session, no external effects claimed. Independent reviewer: PENDING.
