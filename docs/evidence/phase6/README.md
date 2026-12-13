# Phase 6 supporting evidence

## Historical AC-19 — PASS

Original operator files: [prepare](ac19-prepare.txt), [expected state](ac19-state.json), [verify](ac19-verify.txt). [Render deployment metadata](ac19-render-deployment.json) was independently retrieved from the system service deployment history. The synthetic ticket ID matches the saved state; prepare 2026-11-22 21:32:02 UTC, deployment start 21:44:22.592 UTC, finish 21:44:41.550 UTC, verification 21:51:39 UTC. The web service moved from d83ec6f to e6e16a9; later deployments explain the historical event's deactivated status. The script compared ticket fields, recorded early warning and three audit records. Evidence supports survival across that redeployment, not database loss recovery or a December 7 release rerun. Historical application logs are unavailable. [Verification script](../../../scripts/ac19_restart_check.py) and [Render event](https://dashboard.render.com/web/srv-dbjo9m0473hc73af1g10/deploys/dep-dc1m4dnb9u1s738g0s00).

## December deployment and CI

- [Final models and diagrams](../../phase6-final-models.md) (GitHub-rendered Mermaid architecture/DFD and fault tree).
- [Evidence index](../../phase6-evidence.md) (selected CI logs, resource records and historical tests).
- User-provided screenshot 1: canonical system, Docker, main, ffb13ca Live; PR 21 Auto-Deploy duration 35.2s.
- User-provided screenshot 2: same system, paid $7/month compute tier, 0.5 CPU / 512 MB RAM.
- User-provided screenshot 3: CI #70, ffb13ca on main, Success, 52s total, test and postgres jobs green. [Original run](https://github.com/WConrad44/cra-reporting-service/actions/runs/47886996171).
- Original screenshots: [system deployment](system-deployment.png), [system compute](system-compute.png), [CI](final-ci.png).
- Readable exports: [architecture/DFD](architecture-dfd.png), [fault tree](fault-tree.png), [deployment evidence PDF](deployment-evidence.pdf).
- All six files were uploaded by the operator and their repository presence was verified on December 13. No new test or redeployment was performed.
