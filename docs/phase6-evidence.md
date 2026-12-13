# Phase 6 evidence index — Team 21 / Pod K

Runtime release: [ffb13cae4be1edd0557e47f171df48376b26868e](https://github.com/WConrad44/cra-reporting-service/tree/ffb13cae4be1edd0557e47f171df48376b26868e). Documentation assembled from recorded evidence; this is not a new test run.

## Models and engineering records (Q2, Q7, Q9)

- [Final models, DFD, fault tree, FMEA, reliability decision](phase6-final-models.md)
- [Models A–D and historical Model E](phase5-models.md); [field matrix](phase4-models.md)
- [Design requirements](phase5-design.md), [final Phase 6 runbook](phase6-operations.md), [historical runbook](phase5-operations.md), [registry/access and run notes](registry-access-run-notes.md)
- [Shared contract 0.3.0](https://github.com/team17-ece30861/pod-k-shared/blob/1d21fbef2e994906e5c77925bb5977e69e47a83c/openapi.yaml)
- [PR 21: corrective implementation and reviewable diff](https://github.com/WConrad44/cra-reporting-service/pull/21)

## Final release CI (Q4.3, Q4.4, Q9.2)

[CI run 47886996171](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171) succeeded on runtime release ffb13ca. Selected non-secret lines retrieved directly from GitHub Actions job logs (timestamps UTC; terminal color codes removed):

Job [146866634440](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171/job/146866634440):
```text
2026-12-07T18:08:16.1653190Z No broken requirements found.
2026-12-07T18:08:16.1852433Z ##[group]Run python -m compileall app tester tests
2026-12-07T18:08:16.2593464Z ##[group]Run ruff check app tester tests --select E9,F63,F7,F82
2026-12-07T18:08:16.2744166Z All checks passed!
2026-12-07T18:08:22.7430868Z 57 passed, 1 warning in 4.89s
```
Job [146866635071](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171/job/146866635071):
```text
2026-12-07T18:08:47.8405923Z 57 passed, 1 warning in 7.46s
```
These are selected excerpts, not full raw logs. CI exercised SQLite and PostgreSQL separately. Not a proof of deployed performance or security against all threats.

## Historical live acceptance (Q4.2, Q5.3, Q6, Q9.2)

| Run (November 22) | Recorded result | Scope |
|---|---|---|
| [45068594561](https://github.com/WConrad44/cra-reporting-service/actions/runs/45068594561) | 18/18 | Team 21 tester source on GitHub runner against deployed Team 21 |
| [45069249377](https://github.com/WConrad44/cra-reporting-service/actions/runs/45069249377) | 18/18 outgoing; 241/241 incoming | Reciprocal deployed validation |
| [45063917221](https://github.com/WConrad44/cra-reporting-service/actions/runs/45063917221) | 241/241 | Independent functional tests |
| [45064603073](https://github.com/WConrad44/cra-reporting-service/actions/runs/45064603073) | 664/664 across 133 categories | Independent malformed input |
| [45065040575](https://github.com/WConrad44/cra-reporting-service/actions/runs/45065040575) attempt 2 | p95 583 ms, 200 requests, 1,000 tickets, no unexpected statuses | Independent sequential load test; earlier attempt failed |
| [45067009901](https://github.com/WConrad44/cra-reporting-service/actions/runs/45067009901) | 17/18; p95 3.778 s | Earlier hosted Team 21 self-test; AC-18 failed |

Results taken from the recorded project evidence; see [historical ledger](phase5-results.md) and [Team 17 records](https://github.com/team17-ece30861/pod-k-shared/blob/main/team17/SYSTEM.md). Do not equate different benchmark mixes or execution hosts. These runs predate final release; no final full deployed rerun is claimed.

## Official Phase 5 grading feedback (Q4.2, Q6)

Team-provided Gradescope feedback summary (not a staff-issued original export; exact run date/SHA unavailable):
- Response formats 26/30; missing component count keys in tester run/report.
- Reported coverage 20/30: code 288/978; system 18/19; model 3/4; component invalid; average 49.80%.
- Incoming 30/30: Team 17 reported 241 passes of 241.
- Outgoing 10/10: setup 201, run timeout, report polling 409 five times then 200 twice; 18 passes; unknown session 404.
- Total 86/100. No Phase 3/4 regrading took place.
- The final code corrects missing null keys and uses conservative model coverage, validated by CI. No new official score is claimed.

## Deployment identity (Q5.1, Q5.2)

Render connector inspection on December 12–13, 2026 (configuration snapshot, not screenshot or load measurement):

| Field | System | Tester |
|---|---|---|
| Base URL | https://team21-cra-reporting-service.onrender.com | https://cra-phase3-tester.onrender.com |
| Service ID | srv-dbjo9m0473hc73af1g10 | srv-dbajg0mq1p3s73btpumg |
| Live deploy ID | dep-dcbfbvmk1f9s73dpepmg | dep-dcdca3nlot8c73agbn50 |
| Finished UTC | 2026-12-07 18:08:34 | 2026-12-10 15:28:56 |
| Commit | ffb13cae4be1edd0557e47f171df48376b26868e | same |
| Runtime | Docker | Python (uvicorn tester.main:app) |
| Plan | 0.5 CPU / 512 MB | 0.5 CPU / 512 MB |
| Instances / region | 1 / Virginia | 1 / Virginia |

[System dashboard](https://dashboard.render.com/web/srv-dbjo9m0473hc73af1g10) and [tester dashboard](https://dashboard.render.com/web/srv-dbajg0mq1p3s73btpumg) may require authorized access. Tester plan changed Dec 10 without code change. No credential values recorded. Managed database previously recorded as free PostgreSQL 18, 1 GB storage, 100 configured maximum connections, expiration Dec 22; service environment binding must be verified privately. No resource-exhaustion experiment is claimed.

## Outstanding primary evidence

1. Original Gradescope Phase 5 feedback screenshot/export (redact personal data).
2. AC-19 historical evidence is now complete: [prepare, saved state, verification and matching Render deployment metadata](evidence/phase6/README.md). Application logs have expired; deployment metadata independently corroborates the intervening redeployment. This does not establish final-release persistence.
3. Final-release full hosted self/cross-team report JSON and current AC-18/19 results; coordinate before any destructive setup. Do not present historical results as final-release results.
4. Original system deployment, compute and CI screenshots plus the exported architecture, fault tree and deployment PDF are now [in the evidence folder](evidence/phase6/README.md). Tester/database configuration screenshots and private DATABASE_URL binding confirmation remain supplementary. No secret values should appear.
5. Component coverage definition, production concurrency, failure recovery and comprehensive security testing remain gaps. No invented results.

Q10: AI-assisted changes are traceable through PR 21 and CI. Each teammate must confirm actual personal contribution, review and judgment before submission.

## Primary historical test log excerpts (December 13 supplement)

[Original job-output excerpts and verified artifact archive links](evidence/phase6/primary-test-log-excerpts.md) preserve the reciprocal and self-run result counts, independent functional status matrix, malformed-input status distribution and AC-18 timing by operation, plus final CI/static checks. These are retrieved historical outputs, not newly executed tests. No live service or database was modified.
