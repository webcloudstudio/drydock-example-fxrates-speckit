# FxRates_speckit

Spec Kit UAT kit. Target `FxRates_speckit`. Python 3.11 standard library, no storage; rates come from
a local CSV named by `--data`. The baseline feature carries a task list with phases, explicit task
prerequisites and two stories; R01 adds a second feature that depends on the first, so the two
features have separate owners.

## Layout

| Path | Role | Admitted as build input |
|---|---|---|
| `speckit/` | Baseline Spec Kit root: constitution, `specs/001-dated-quotes/{spec,plan,tasks}.md` | Yes |
| `changes/R01/` | Adds `specs/002-rate-history/{spec,plan,tasks}.md` to the run-local copy | Only after R01 is applied |
| `grader/baseline.py`, `grader/delta.py` | Independent black-box graders | No |
| `grader/fixtures/rates.csv` | Hand-authored rate data used by the graders | No |
| `grader/cases.py`, `grader/harness.py` | Case definitions and expected bytes | No |
| `grader/controls/` | Baseline, revised and regressed control implementations | No |
| `grader/selftest.py` | Authoring self-test | No |
| `bin/apply_change.py`, `bin/scenario.py` | R01 overlay and Manifest assertions | No |

## Manual component checks

```sh
K=/home/barlo/projects/drydock/uat/FxRates_speckit
T="$DRYDOCK_WORKSPACE/targets/FxRates_speckit"
W=$(mktemp -d); cp -r "$K/speckit" "$W/speckit"
drydock init FxRates_speckit
drydock speckit FxRates_speckit "$W/speckit"
drydock build FxRates_speckit
APP="${DRYDOCK_BUILD_DIRECTORY:?Set the build directory}/FxRates_speckit"
python3 "$K/grader/baseline.py" "$APP"
python3 "$K/grader/delta.py" --against-baseline "$APP"
python3 "$K/bin/apply_change.py" R01 "$W/speckit"
drydock refit FxRates_speckit
python3 "$K/bin/scenario.py" --target-dir "$T" scheduled 002-rate-history-us1 integration
drydock build FxRates_speckit
python3 "$K/grader/baseline.py" "$APP" && python3 "$K/grader/delta.py" "$APP"
drydock refit FxRates_speckit
python3 "$K/bin/scenario.py" --target-dir "$T" nothing-owed
```

The runner binds a private copy of `speckit/`. The first invocation grades the baseline. The
R01 invocation selects that passing run with `--original-run` and grades the copied application
before changing the bound sources. The [operator packet](../../design/plans/speckit/uat-handoff.md)
contains both commands and the receipt paths.

Grader exits are `0` for pass, `1` for a failed case and `2` for usage or an absent entry point.
For each new R01 case, `delta.py --against-baseline` requires usage exit 2 and empty
stdout. Preserved cases must pass. Run `python3 grader/selftest.py` for the offline controls.

## Cases

Invocation is `python fxrates.py ARGS` in a temporary directory holding a copy of
`grader/fixtures/rates.csv` as `rates.csv`. That file is unordered, has USD and JPY rows for
2025-01-02/03/06/07/08, a USD-only row for 2025-01-10, and no rows for 2025-01-04/05. Every argument
list below starts with `--data rates.csv` unless shown otherwise. Success requires exact stdout
bytes, the exit code and empty stderr. Failure requires the exit code and empty stdout.

### Baseline (001-dated-quotes US1 and US2)

| ID | Story | Args | Exit | Expected stdout |
|---|---|---|---|---|
| B01 | US1 | `quote 2025-01-03 USD` | 0 | `2025-01-03 USD 1.0299\n` |
| B02 | US2 | `quote 2025-01-06 USD JPY` | 0 | `2025-01-06 USD 1.0426\n2025-01-06 JPY 164.08\n` |
| B03 | US2 order | `quote 2025-01-06 JPY USD` | 0 | `2025-01-06 JPY 164.08\n2025-01-06 USD 1.0426\n` |
| B04 | US1 missing date | `quote 2025-01-04 USD` | 4 | empty |
| B05 | US1 unknown currency | `quote 2025-01-03 GBP` | 5 | empty |
| B06 | US2 missing pair | `quote 2025-01-10 USD JPY` | 4 | empty |
| B07 | FR-005 | `--data absent.csv quote 2025-01-03 USD` | 1 | empty |
| B08 | FR-005 | no subcommand | 2 | empty |
| B09 | FR-005 | `quote 2025-1-3 USD` | 2 | empty |
| B10 | US1 exact text | `quote 2025-01-03 JPY` | 0 | `2025-01-03 JPY 162.40\n` |

### R01: rate history (adds feature 002-rate-history, depends on 001-dated-quotes)

| ID | Kind | Args | Exit | Expected stdout |
|---|---|---|---|---|
| D01 | new, inclusive endpoints | `history USD 2025-01-02 2025-01-06` | 0 | `2025-01-02 1.0321\n2025-01-03 1.0299\n2025-01-06 1.0426\n` |
| D02 | new, ascending dates | `history JPY 2025-01-02 2025-01-08` | 0 | five JPY lines, 01-02 to 01-08 ascending |
| D03 | new, one-day window | `history USD 2025-01-07 2025-01-07` | 0 | `2025-01-07 1.0393\n` |
| D04 | new, empty interval | `history USD 2025-01-04 2025-01-05` | 0 | empty |
| D05 | new, no currency leakage | `history JPY 2025-01-08 2025-01-10` | 0 | `2025-01-08 163.98\n` |
| D06 | new, unknown currency | `history GBP 2025-01-02 2025-01-08` | 5 | empty |
| D07 | neutral, reversed range | `history USD 2025-01-08 2025-01-02` | 2 | empty |
| D08 | preserved dated quotes | `quote 2025-01-06 USD JPY` | 0 | as B02 |

D02 expects `2025-01-02 162.53\n2025-01-03 162.40\n2025-01-06 164.08\n2025-01-07 164.61\n2025-01-08 163.98\n`.
Affected story: R01 adds `002-rate-history-us1`. Preserved behavior: B01–B10 and D08. After the R01
Refit the Manifest schedules exactly `002-rate-history-us1` and the new cross-feature
`integration` node; no `001-dated-quotes` node is reset.
The unchanged second Refit schedules nothing. Evidence: oracle stdout in the run's command logs and
the Target's `refit/` records.

## Provenance

The Spec Kit files follow the **github/spec-kit v0.0.90** templates, commit
`9111699cd27879e3e6301651a03e502ecb6dd65d` (`templates/spec-template.md`, `plan-template.md`,
`tasks-template.md` and `memory/constitution.md`). Authored deviations: placeholders filled and
guidance comments removed; plan Options 2 and 3 and Complexity Tracking removed; the template's
test-first subsections, parallel examples and implementation strategy omitted from `tasks.md`;
placeholder `TXXX` polish tasks replaced by one numbered task; task prerequisites written as
`(depends on Tnnn)`; only plan, spec and tasks are provided per feature (no research, data model,
quickstart, contracts or checklists). `grader/fixtures/rates.csv` is hand-authored, not ECB data.
