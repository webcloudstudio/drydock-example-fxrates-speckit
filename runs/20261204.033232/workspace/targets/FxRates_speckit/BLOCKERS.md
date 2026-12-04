# Blockers: Uat Stage
- target: FxRates_speckit
- source: drydock uat FxRates_speckit
- declared: 2026-12-03T22:39:39-05:00

<!-- drydock-state: {"owner": "uat FxRates_speckit", "execution": "", "attempts": 1} -->

## blocker-001: initial-build-1
- kind: environmental
- class: uat stage
- auto-continue: no

### Error

drydock build FxRates_speckit exited 1.

stderr:
error: Final candidate failed independent governing verification; prior passing state preserved.
82df4d02-92f3-5f2f-9699-bc174273a1f8: execution FAIL: not passing
146669a3-5838-5273-980d-d3f64125bb4d: execution FAIL: not passing
c66bab79-8d44-5fb8-aa42-1bb6f7041963: execution FAIL: not passing

Evidence:
  stderr: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/evidence/commands/07-initial-build-1.stderr.log
  stdout: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/evidence/commands/07-initial-build-1.stdout.log

### Why blocked

The build did not complete. UAT stopped before acceptance tests and scoring because the application is unfinished. Resolve the build error above before rerunning UAT.
