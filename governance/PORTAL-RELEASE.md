# Public navigation release — 2026-12-24

Approved scope: publish a new static umbrella hostname `agentready.world2.co`, with ordinary navigation links into existing ARE and AEnt. No route proxy, migration, redirects, shared authentication, shared database or new MCP endpoint.

Existing production hosts and MCP endpoints remain exactly as registered. Education and Science are research pilots only. Public enterprise cooperation describes candidate implementation services, not certification or guaranteed outcomes. No prospect identity, private proposal or confidential data is published.

Gate: static CI, all nine pages accessible, canonical metadata and HTTPS checked, existing service routes unchanged. If the new host fails, remove only its newly added DNS/project alias or restore the preceding portal deployment; do not change ARE/AEnt. Existing governance gates for migrations and client-impacting changes remain in force.

## Release verification

- Portal source commit: d7a37a0c5e4cbb6d48b647555206bf10fb36c751; portal-ci run 51496191199 succeeded.
- Production deployment READY; custom hostname DNS confirmed configured with no conflict. Direct unauthenticated HTTPS: nine pages and three static resources returned 200; page canonicals matched; no noindex response header.
- AEnt navigation deployed from main 2cb77162c646a40346d028fbb9516670d854278a; direct homepage GET verified backlink.
- ARE backlink PR #102 remains open: required public-case-safety guard blocks historical public/index.html modification. No evidence manifest was changed or gate bypassed.
- Both independent service homepages returned HTTP 200; MCP initialize POST returned HTTP 200 and server identity (ARE 0.16.0; AEnt 0.1.2). This is a protocol smoke check, not full OAuth/tenant regression or an assessment result.
