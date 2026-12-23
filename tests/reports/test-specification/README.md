# Evidence of the Test Specification

Results of the test runs in Section 4 of the Test Specification v1.0 (fifth deliverable), run on
2026-12-22 and 2026-12-23. The run and test IDs are those of that document.

| Run | Tests | Build | Files |
|---|---|---|---|
| RUN-01 | Backend unit and integration tests | `a55a1a0` | `junit-api.xml`, `junit-rules.xml`, `junit-rest.xml` |
| RUN-02 | Client unit tests | `a55a1a0` | `vitest.json` |
| RUN-04, 05, 09, 11 | BB-01 – 35 | `a55a1a0`; 09 and 11 with the fixes of #75 | `bb-run-04.json` … `bb-run-11.json`; script `run_bb.py` with `fake_model.py` |
| RUN-06 | BB-36 | `a55a1a0` | `bb-36-mock-judge.md` |
| RUN-07 | BB-38 – 40, AT-01, 02, 06 – 08, 16 | staging, `a55a1a0` | `staging-tests.md` |
| RUN-08 | All unit and integration tests | with the fixes of #75 | `junit-fixes-*.xml`, `vitest-fixes.json` |
| RUN-10, 15 | Retests after the fixes | with the fixes of #75 | `fixes.md`, `bb-41-after-the-fix.json`; script `bb41.py` |
| RUN-12 | BB-42 | with the fixes of #75 | `citations.md`; server `cite_server.py` |
| RUN-13 | AT-14 | staging, `a55a1a0` | `staging-load.json`; script `staging_load.py` |
| RUN-14 | AT-17 | with the first fixes of #75 | `walkthrough.md` |
| RUN-17 | Client unit tests, coverage | `8117211` | `vitest-final.json`, `coverage.json`, `fixes.md` |

- RUN-16 (AT-15) and AT-18 were reported by the team and have no file here.
- The judge evaluation (AT-05, 09) is in [../../judge/reports](../../judge/reports), the load tests
  (AT-10 – 13, 19) are in [../../load/results](../../load/results).
- Local paths, the computer's name and the coverage map of Vitest were removed from the result files.
- The scripts were tidied for the linter after the runs. On `ebb711f` they gave the same results:
  BB-01 – 35 all passed, BB-41 answered 500 after 5.2 s.
