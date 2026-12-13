# Primary test evidence — Phase 6 supplement

Retrieved directly from existing GitHub Actions job logs on December 13, 2026 UTC. Selected original timestamped output only; ANSI terminal color codes removed. No new test runs, no secrets, no manufactured reports. The November 22 runs are historical Phase 5 evidence, not a rerun of release ffb13ca; December 7 CI is the final release regression evidence. Original artifact ZIP files remain available at the verified links below as of retrieval (sign-in/permission may be required); this page preserves key outputs after Actions retention expires.

## Reciprocal deployed validation (Q4.2, Q6.1)

[Original job 137352286711](https://github.com/WConrad44/cra-reporting-service/actions/runs/45069249377/job/137352286711)

```text
2026-11-22T21:01:58.6850173Z Team 21 -> Team 17: {'pass': 18}
2026-11-22T21:07:11.6240557Z Team 17 -> Team 21: {'pass': 241}
```

## Deployed system self-validation with tester on GitHub runner (Q4.2, Q6.1)

[Original job 137350243670](https://github.com/WConrad44/cra-reporting-service/actions/runs/45068594561/job/137350243670)

```text
2026-11-22T20:50:01.0563736Z Target deployed system: https://team21-cra-reporting-service.onrender.com
2026-11-22T20:53:20.6087902Z Team 21 self-validation: {'pass': 18}
```

## Independent functional suite (Q3.2, Q4.2, Q6.2)

[Original job 137335740807](https://github.com/WConrad44/cra-reporting-service/actions/runs/45063917221/job/137335740807)

```text
2026-11-22T20:02:57.1504613Z | GET /health | none listed | success observed | passed (passed: 200) | not defined |
2026-11-22T20:02:57.1505270Z | POST /tickets | REQ-01, REQ-12, REQ-13, REQ-14 | success observed | passed (passed: 201) | partial (passed: 400, 401, 413; untested: 422) |
2026-11-22T20:02:57.1505822Z | GET /tickets | REQ-10, REQ-15 | success observed | passed (passed: 200) | passed (passed: 400, 401) |
2026-11-22T20:02:57.1506336Z | GET /tickets/{id} | REQ-04, REQ-05, REQ-15 | success observed | passed (passed: 200) | passed (passed: 401, 404) |
2026-11-22T20:02:57.1506901Z | PATCH /tickets/{id} | REQ-04, REQ-06 | success observed | passed (passed: 200) | passed (passed: 400, 401, 404, 409, 413, 422) |
2026-11-22T20:02:57.1507753Z | POST /tickets/{id}/triage | REQ-02, REQ-03, REQ-04 | success observed | passed (passed: 200) | passed (passed: 400, 401, 404, 409, 413, 422) |
2026-11-22T20:02:57.1508375Z | GET /tickets/{id}/reports/{type} | REQ-07, REQ-15 | success observed | passed (passed: 200) | passed (passed: 401, 404, 409) |
2026-11-22T20:02:57.1509005Z | POST /tickets/{id}/reports/{type}/submission | REQ-05, REQ-08 | success observed | passed (passed: 200) | passed (passed: 400, 401, 404, 409, 413, 422) |
2026-11-22T20:02:57.1509607Z | POST /tickets/{id}/close | REQ-09 | success observed | passed (passed: 200) | passed (passed: 400, 401, 404, 409) |
2026-11-22T20:02:57.1510146Z | GET /tickets/{id}/audit | REQ-11 | success observed | passed (passed: 200) | partial (passed: 401, 404; untested: 405) |
2026-11-22T20:02:57.1510991Z | POST /test/reset | REQ-16 | success observed | passed (passed: 204) | passed (passed: 401) |
2026-11-22T20:02:57.1511425Z | GET /test/clock | REQ-16 | success observed | passed (passed: 200) | passed (passed: 401) |
2026-11-22T20:02:57.1512088Z | PUT /test/clock | REQ-16 | success observed | passed (passed: 200) | passed (passed: 400, 401) |
2026-11-22T20:02:57.1512545Z | DELETE /test/clock | REQ-16 | success observed | passed (passed: 204) | passed (passed: 401) |
2026-11-22T20:02:57.1513043Z Success observed means a contract-checked expected 2xx in a passing test, not full feature coverage.
2026-11-22T20:02:57.1513545Z Passed/partial describe observed checks and explicit status-code coverage, not every behavior.
2026-11-22T20:02:57.1514028Z Untested statuses are not passes. Unfinished/failed/skipped tests never count as passing evidence.
2026-11-22T20:02:57.1514922Z 241 passed in 137.14s (0:02:17)
```

## Independent malformed-input corpus (AC-13; Q4.2, Q9.2)

[Original job 137337828886](https://github.com/WConrad44/cra-reporting-service/actions/runs/45064603073/job/137337828886)

```text
2026-11-22T20:07:49.5205039Z Generated 664 malformed requests, each with a different invalid input (seed 17, corpus 34824b069854e3e9).
2026-11-22T20:09:16.1808783Z Sent 664 malformed requests in 85.8 s (corpus 34824b069854e3e9): 664 distinct invalid inputs, 133 fault categories (operation, location/field, rule)
2026-11-22T20:09:16.1809817Z By status: 400: 485, 404: 153, 413: 26
2026-11-22T20:09:16.1810122Z   GET /tickets: 400: 64
2026-11-22T20:09:16.1810457Z   GET /tickets/{id}/reports/{type}: 404: 68
2026-11-22T20:09:16.1811240Z   PATCH /tickets/{id}: 400: 125, 413: 14
2026-11-22T20:09:16.1811556Z   POST /tickets: 400: 146, 413: 10
2026-11-22T20:09:16.1811848Z   POST /tickets/{id}/close: 400: 3
2026-11-22T20:09:16.1812224Z   POST /tickets/{id}/reports/{type}/submission: 400: 55, 404: 85
2026-11-22T20:09:16.1812643Z   POST /tickets/{id}/triage: 400: 92, 413: 2
2026-11-22T20:09:16.1812967Z Server errors (5xx): 0
2026-11-22T20:09:16.1813230Z Contract mismatches: 0
2026-11-22T20:09:16.1813491Z Stored data unchanged: yes
2026-11-22T20:09:16.1814610Z Cleanup: POST /test/reset done.
2026-11-22T20:09:16.1814902Z Cleanup: DELETE /test/clock done.
```

## Independent performance, attempt 2 (AC-18; Q4.2, Q5.3, Q7)

[Original job 137344114684](https://github.com/WConrad44/cra-reporting-service/actions/runs/45065040575/job/137344114684)

```text
2026-11-22T20:31:08.8699821Z AC-18 against https://team21-cra-reporting-service.onrender.com (1000 tickets at the start, 1010 at the end; validated: true)
2026-11-22T20:31:08.8700929Z Connection: keep-alive, gzip requested (Accept-Encoding: gzip) (5 opened in all, 0 during the measured requests)
2026-11-22T20:31:08.8701781Z Gzip-encoded responses: 200 of 200 measured responses received
2026-11-22T20:31:08.8702436Z Cold start (untimed warm-up, n=5): first    120.7 ms, max    888.8 ms, unexpected statuses 0
2026-11-22T20:31:08.8703140Z Measured n=200: p50     95.2 ms  p95    583.0 ms  p99    756.8 ms  max    857.9 ms
2026-11-22T20:31:08.8703913Z operation     request                                        n         p50         p95         max
2026-11-22T20:31:08.8704794Z list          GET /tickets                                  20    583.0 ms    806.8 ms    857.9 ms
2026-11-22T20:31:08.8705453Z close         POST /tickets/{id}/close                      10     96.8 ms    112.2 ms    112.2 ms
2026-11-22T20:31:08.8706124Z audit         GET /tickets/{id}/audit                       20     86.4 ms    110.9 ms    150.5 ms
2026-11-22T20:31:08.8706779Z list_status   GET /tickets                                  10    345.7 ms    433.2 ms    433.2 ms
2026-11-22T20:31:08.8707438Z patch         PATCH /tickets/{id}                           20     99.1 ms    127.2 ms    142.6 ms
2026-11-22T20:31:08.8708110Z triage        POST /tickets/{id}/triage                     10     95.2 ms    113.0 ms    113.0 ms
2026-11-22T20:31:08.8708772Z get           GET /tickets/{id}                             50     86.0 ms    125.1 ms    176.8 ms
2026-11-22T20:31:08.8709410Z list_state    GET /tickets                                  10    146.9 ms    554.7 ms    554.7 ms
2026-11-22T20:31:08.8710086Z draft         GET /tickets/{id}/reports/{type}              30     88.2 ms    118.0 ms    125.6 ms
2026-11-22T20:31:08.8710639Z create        POST /tickets                                 10     94.8 ms    111.5 ms    111.5 ms
2026-11-22T20:31:08.8711176Z submission    POST /tickets/{id}/reports/{type}/submission  10     98.6 ms    110.1 ms    110.1 ms
2026-11-22T20:31:08.8711639Z Unexpected statuses or responses: 0
2026-11-22T20:31:08.8711964Z PASS: p95 583.0 ms (within the 1 s limit, 0 unexpected)
2026-11-22T20:31:08.8712598Z The deployment still holds the loaded tickets. A final POST /test/reset is the operator's call. The script did not set the test clock.
```

## Final-release SQLite and static checks (Q4.3, Q4.4)

[Original job 146866634440](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171/job/146866634440)

```text
2026-12-07T18:08:16.1653190Z No broken requirements found.
2026-12-07T18:08:16.1852433Z ##[group]Run python -m compileall app tester tests
2026-12-07T18:08:16.2593464Z ##[group]Run ruff check app tester tests --select E9,F63,F7,F82
2026-12-07T18:08:16.2744166Z All checks passed!
2026-12-07T18:08:22.7430868Z 57 passed, 1 warning in 4.89s
```

## Final-release PostgreSQL regression (Q4.3)

[Original job 146866635071](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171/job/146866635071)

```text
2026-12-07T18:08:47.8405923Z 57 passed, 1 warning in 7.46s
```

## Original artifact archive links

| Run | Artifact | Download | Expires (UTC) |
|---|---|---|---|
| 45069249377 | cross-team-reports (5072 bytes; not expired at retrieval) | [14773100793](https://github.com/WConrad44/cra-reporting-service/actions/runs/45069249377/artifacts/14773100793) | 2027-02-20T20:56:32Z |
| 45068594561 | deployed-self-report (1450 bytes; not expired at retrieval) | [14771993400](https://github.com/WConrad44/cra-reporting-service/actions/runs/45068594561/artifacts/14771993400) | 2027-02-20T20:49:25Z |
| 45063917221 | phase5-independent-full-functional (15017 bytes; not expired at retrieval) | [14770443751](https://github.com/WConrad44/cra-reporting-service/actions/runs/45063917221/artifacts/14770443751) | 2027-02-20T20:00:23Z |
| 45064603073 | phase5-independent-malformed (1543 bytes; not expired at retrieval) | [14770936521](https://github.com/WConrad44/cra-reporting-service/actions/runs/45064603073/artifacts/14770936521) | 2027-02-20T20:07:16Z |
| 45065040575 | phase5-independent-performance (3980 bytes; not expired at retrieval) | [14771925902](https://github.com/WConrad44/cra-reporting-service/actions/runs/45065040575/artifacts/14771925902) | 2027-02-20T20:28:30Z |
| 45065040575 | phase5-independent-performance (4081 bytes; not expired at retrieval) | [14771505734](https://github.com/WConrad44/cra-reporting-service/actions/runs/45065040575/artifacts/14771505734) | 2027-02-20T20:11:48Z |

## Interpretation and remaining limitations

- Functional: 241 passing cases; original interface matrix explicitly leaves POST /tickets 422 and GET audit 405 untested by that particular run. Do not equate a passing test count with exhaustive contract validation.
- Malformed: 664 distinct inputs across 133 categories, no 5xx or contract mismatches, stored data unchanged; includes 26 HTTP 413 cases. This supports historical AC-13 and body-limit behavior, not exhaustive security assurance.
- Performance: 1,000 tickets initially and 1,010 finally; 200 measured sequential requests, p95 583 ms, max 857.9 ms. Unfiltered list p95 806.8 ms versus single-ticket GET p95 125.1 ms; five connections opened overall and none during measurement, 200 gzip responses. This supports observed list latency and connection reuse; it does not isolate CPU/database/network contributions or prove concurrent capacity. Different workload from Team 21's own tester.
- Reciprocal and self-run counts do not establish a fresh final-release hosted run. Staff Phase 5 feedback remains separately documented. No Phase 3/4 rerun occurred. See [historical AC-19 evidence](README.md) and [Phase 6 index](../../phase6-evidence.md).
