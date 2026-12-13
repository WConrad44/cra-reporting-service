# Phase 6 — Final system models and assurance record

Team 21 / Pod K / ECE 30861. Documentation snapshot December 12, 2026; describes runtime release [ffb13ca](https://github.com/WConrad44/cra-reporting-service/tree/ffb13cae4be1edd0557e47f171df48376b26868e), not a new runtime release.

## Model inventory and consistency

- Shared contract [spec.md](https://github.com/team17-ece30861/pod-k-shared/blob/1d21fbef2e994906e5c77925bb5977e69e47a83c/spec.md) and [OpenAPI 0.3.0](https://github.com/team17-ece30861/pod-k-shared/blob/1d21fbef2e994906e5c77925bb5977e69e47a83c/openapi.yaml).
- Models A–D (ticket lifecycle, report status, required fields and complete entity model): [Phase 5 models](phase5-models.md), [Phase 4 field matrix](phase4-models.md). These domain models remain applicable: PR 21 did not change entity or deadline rules. The older Model E and 3/4 model-coverage row describe historical evidence, not the current tester.
- Final Model E below supersedes the earlier deployment/coverage diagram. [Design requirements](phase5-design.md) explain conservative model coverage: DR-02 and DR-04 evaluated by a normal hosted self-test; DR-01 and DR-03 evaluated separately.
- Source: app/main.py, app/routes/tickets.py, app/routes/cross_team.py, app/test_sessions.py, app/coverage_runtime.py, app/models.py, app/database.py, tester/main.py; [PR #21](https://github.com/WConrad44/cra-reporting-service/pull/21).

## Final Model E — Architecture, deployment and data flow (Q2.1, Q9.1)

```mermaid
flowchart TB
    O["Operator / intake CLI"] -->|"HTTPS + bearer; X-Actor for mutations"| I
    G["Staff / peer tester"] -->|"HTTPS setup, run, report"| T
    G -->|"HTTPS project and system test API"| I
    subgraph R["Render workspace (Virginia)"]
      T["Team 21 tester, Starter 0.5 CPU / 512 MB"]
      S["Process-local session IDs, results, report cache"]
      T <--> S
      subgraph W["Team 21 system, Docker Starter 0.5 CPU / 512 MB"]
        I["HTTPS ingress / FastAPI routing, validation, auth"]
        B["Ticket, deadline, draft, audit business rules"]
        C["Fixed/real clock, one-active-setup gate, coverage"]
        I --> B
        I <--> C
        B <--> C
        B --> M["SQLAlchemy / psycopg"]
      end
      D[("Managed PostgreSQL 18: tickets, extensions, reports, audit")]
      M <-->|"SQL connection / persistent records"| D
      T -->|"Authorized target HTTP API / setup"| I
      I -->|"Code coverage / status / results"| T
    end
    T <-->|"HTTPS target API / coverage"| P["Team 17 independent system"]
```

Trust boundaries: external client to public service, tester to separately authorized target, application to database. Sensitive data: reporter contact, vulnerability details, credentials, report snapshots, audit metadata. The public tester is not an authorization boundary for production data. Test setup is destructive; serialize suites per target. Session gate prevents competing course setup until first report retrieval; direct resets are not isolated. Tester and clock state are volatile. Render system and tester are single-instance services; system deployment live Dec 7, tester redeployed Dec 10 after plan change with identical code. Database free-tier expiration was recorded as Dec 22; verify before retaining service.

## Q7.2 — Fault tree

```mermaid
flowchart TB
    TOP["Authorized GET /tickets does not return correct 200 JSON within 1 s"] --> OR0{"OR"}
    OR0 --> A["Transport failure or stall"]
    OR0 --> B["Application unavailable or incorrect"]
    OR0 --> C["Database unavailable"]
    OR0 --> D["Total end-to-end latency exceeds 1 s"]
    A --> OA{"OR"}
    OA --> A1["DNS / TLS / ingress / network failure"]
    OA --> A2["Connection or response interrupted"]
    B --> OB{"OR"}
    OB --> B1["Process crash / OOM / deployment outage"]
    OB --> B2["Unhandled exception or incorrect serialization"]
    C --> OC{"OR"}
    OC --> C1["Database outage / expiry"]
    OC --> C2["Credential, network or connection failure"]
    D --> OD{"OR"}
    OD --> D1["CPU queueing / memory pressure"]
    OD --> D2["Slow SQL / lock / connection pool wait"]
    OD --> D3["Large response / serialization / network delay"]
    OD --> D4["Combined individually small delays cross threshold"]
```

Success means correct response including filters/order and reporter confidentiality; a fast error is not success. Threshold comes from REQ-17 (p95 across the workload, not every request). Assumptions: valid token, well-formed request, <=1,000 tickets, no concurrent reset. Common dependencies and cumulative delays are not independent events. No redundant path is established and no numerical failure probabilities are inferred. Health checks/pre-ping may assist recovery but do not prove the latency target. Ordinary operator requests do not depend on the tester.

## Q7.1 / Q7.3 — FMEA and reliability decision

| Failure mode | Effect | Severity / occurrence / detectability (qualitative) | Control / limitation |
|---|---|---|---|
| Application crash or memory pressure | 5xx or unavailability | High / unknown / high via logs | Render events and health; no redundant instance |
| Slow list or database queries | AC-18 failure and delayed workflow | Medium-high / observed / high via latency | Bulk queries, orjson, gzip; sequential benchmark only |
| Database expires or unavailable | Cannot reliably read/write persistent records | High / scheduled expiry / high if DB-aware monitoring | External PostgreSQL and pre-ping; upgrade/export and readiness alert proposed |
| Concurrent destructive setup | Lost test state | High / plausible / medium | Session gate; direct reset remains unisolated |
| Tester abort / timeout | Missing or delayed report | High for grading / observed / high | Partial report and retrieval; sessions volatile |
| Shared credential or caller-supplied actor misuse | Unauthorized access or misleading audit | High / unknown / low | Bearer token and HTTPS, field filtering; scoped identity and restricted controls proposed |
| Incorrect human awareness decision | Incorrect regulatory deadlines | High / unknown / low | Validation, reason, audit; factual human review required |

Selected mitigation: non-expiring approved PostgreSQL plan/export plus database-aware readiness monitoring; proposed, not implemented. Validate in isolated environment using an interrupted DB connection, recovery and comparison of committed ticket/report/audit snapshots, then AC-19. Do not deliberately disrupt the grading deployment.

## Evidence and limitations

- [Final CI](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171): 57/57 SQLite and 57/57 PostgreSQL; no failures/skips. This is regression evidence, not deployed full-suite evidence.
- [Phase 5 ledger](phase5-results.md): November 22 self 18/18 on GitHub runner, reciprocal 18/18 outgoing and 241/241 incoming; independent 664 distinct malformed inputs and p95 583 ms; historical AC-19 prepare/restart/verify, now backed by [original transcripts, expected state and Render deployment record](evidence/phase6/README.md). Earlier hosted performance failed at 3.778 s.
- Course Phase 5 feedback supplied by team (run date and exact SHA not stated): score 86/100. Own setup 201/run 200; code 288/978, system 18/19, model 3/4; component count keys missing. Incoming Team 17 241/241. Outgoing Team 21 18/18 after initial HTTP run timeout and successful report polling. This is distinct from final-release CI. No Phase 3/4 regrade occurred.
- PR #21 explicitly preserves null count keys, structured errors, conservative model coverage, session protection and abort recovery. Corrected format is verified in CI; no new official grader result or final deployed full-suite execution is claimed. Component list not agreed; null counts remain honest.
- Remaining gaps: final deployed acceptance/restart reruns, comprehensive security assessment, full component coverage, multi-user isolation, production throughput and database disaster recovery. [Run instructions](registry-access-run-notes.md) remain applicable; references to the free tester describe its prior configuration.
