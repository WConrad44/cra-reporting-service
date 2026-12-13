# Phase 6 — Final deployment and grader runbook

Checked against runtime commit `ffb13cae4be1edd0557e47f171df48376b26868e` and Render service/deployment configuration on December 13, 2026. This is documentation only. No service was restarted, no secret value read or disclosed, and no destructive suite executed in this review.

## Registered endpoints and release

| Role | Base URL | Configuration |
|---|---|---|
| Team 21 system | https://team21-cra-reporting-service.onrender.com | Docker, one Starter 0.5 CPU / 512 MB instance, Virginia |
| Team 21 tester | https://cra-phase3-tester.onrender.com | Python, one Starter 0.5 CPU / 512 MB instance, Virginia |
| Team 17 system | https://team17-prod-7zneiwx4ba-uc.a.run.app | Registered peer target |
| Team 17 tester | https://team17-prod-7zneiwx4ba-uc.a.run.app/tester | Peer tester; use authorized credentials |

Both Team 21 services deploy the main branch; the live system deploy dep-dcbfbvmk1f9s73dpepmg completed Dec 7 18:08:34 UTC; tester deploy dep-dcdca3nlot8c73agbn50 completed Dec 10 15:28:56 UTC (same SHA, paid plan change). See [deployment evidence](evidence/phase6/README.md). The course registry should point to these system/tester base URLs (no /docs or /test/setup suffix), the [shared specification](https://github.com/team17-ece30861/pod-k-shared/blob/main/spec.md) and [access/run notes](registry-access-run-notes.md).

## Reproduce deployment (only if necessary; do not redeploy during grading)

1. Use the existing canonical Render services, not the retired older system. Connect the Team 21 repository, branch main. Confirm the release SHA against the final CI run [47886996171](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171).
2. System: Docker runtime, repository root, Dockerfile at ./Dockerfile, no command override. Dockerfile uses Python 3.12, installs requirements.txt, copies app and runs `uvicorn app.main:app --host 0.0.0.0 --port ${PORT}`. Render currently assigns port 10000. Configure health check /health.
3. System private variables: API_TOKEN (case sensitive) and DATABASE_URL (internal URL for the existing PostgreSQL database). Confirm database connection privately; never commit or display the URL or token. App normalizes postgres:// and postgresql:// URLs to psycopg and creates tables at startup. Without DATABASE_URL it falls back to SQLite, which is not durable on the ephemeral web filesystem.
4. Tester: Python runtime, repository root; build `pip install -r requirements.txt`; start `uvicorn tester.main:app --host 0.0.0.0 --port $PORT`. Use Python compatible with dependencies (3.12 is the tested CI/system baseline; exact hosted tester interpreter not independently captured). Configure TARGET_TOKENS_JSON using approved target base URL/host keys and private token values; TEAM21_SYSTEM_URL is the canonical Team 21 URL. TARGET_ACTOR defaults to team21-tester. TARGET_SETUP_TIMEOUT_SECONDS defaults to 120; TARGET_REQUEST_TIMEOUT_SECONDS defaults to 20. TARGET_API_TOKEN is a fallback if configured. Do not share secret values or configure unapproved targets.
5. Confirm successful deployment and release identity in Render Events. Public /health and /openapi.json and /docs are available. A 200 health response establishes process reachability only, not database readiness. Inspect events/logs and privately verify database connectivity. The tester currently has no configured Render health-check path; its /health route is available for manual checks.
6. Both services auto-deploy on main changes. Keep evidence-only commits on the documentation branch. Do not change plans, restart or merge while an evaluation is running. The managed free database's previously recorded expiry is December 22, 2026; verify status/binding privately and arrange approved upgrade/export if ongoing availability is needed.

## Grader protocol (no installation or GitHub checkout required)

Only run with exclusive access to the authorized evaluation target: setup deletes existing ticket/report/audit data. The tester supplies the target credential; its own endpoints require no bearer header. Do not put credentials in reports.

```bash
TESTER=https://cra-phase3-tester.onrender.com
TARGET=https://team21-cra-reporting-service.onrender.com
curl -i "$TESTER/health"
curl -i "$TARGET/health"
curl -i --max-time 180 -X POST "$TESTER/test/setup" \
  -H 'Content-Type: application/json' \
  -d "{\"target_url\":\"$TARGET\"}"
# Copy session_id from the HTTP 201 response:
SID='<returned-session-id>'
curl -i --max-time 1200 -X POST "$TESTER/test/run" \
  -H 'Content-Type: application/json' \
  -d "{\"session_id\":\"$SID\"}"
curl -i "$TESTER/test/report?session_id=$SID"
```

Example client waiting limits are not measured completion times. If run times out, poll report with the SAME ID at reasonable intervals (e.g. 10 seconds); 409 means unfinished, 200 means completed, 404 means unknown session. Do not repeat run/setup while the original run may still execute. A failed setup 429/502 should be investigated before replay. A competing target setup may return 409 until the active suite's first system report is retrieved. Session state is volatile; coordinate recovery if abandoned. For approved Team 17 target, substitute its system base URL and ensure credentials configured. Save all report results, including failures/skips. The current tester runs AC-01–AC-18; AC-19 is separate manual persistence validation. Current code preserves explicit null component counts; null is not measured coverage.

## Local validation and persistence

At final runtime commit, create a Python 3.12 virtual environment, install requirements-dev.txt and execute `python -m pytest -q` against an isolated database, never the deployed database. CI tests SQLite and PostgreSQL 16. A locally launched tester can use `uvicorn tester.main:app --host 127.0.0.1 --port 8001`; configure authorized target credentials privately and substitute the local tester base URL. Remote suite commands are destructive regardless of where the tester runs. For AC-19 see [historical runbook](phase5-operations.md) and [original evidence](evidence/phase6/README.md); the Nov 22 pass is corroborated by Render metadata, not claimed as a December 7 rerun.

See [final evidence index](phase6-evidence.md) for historical acceptance, CI, deployment identity, resource limits and unverified properties. No final-release hosted acceptance or live health result was obtained during this documentation review.
