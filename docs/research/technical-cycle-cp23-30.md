# Technical cycle CP23–30 — TypeSafeX

## Existing contribution qualification (CP23–27)

[Run 49767764845](https://github.com/SamDevlab/typesafex/actions/runs/49767764845) completed 20/20 jobs on Ubuntu with Python 3.10, 3.11, 3.12 and 3.13, checking exact PR heads independently. All jobs passed pytest with coverage threshold 90% and Ruff.

| Upstream PR | Exact head |
|---|---|
| #26 | a9c1e43c36e8a7907d756f274ba0c903a92cfa16 |
| #29 | 8f7be6dbb95db891f7d05ce94f6773c51dc2d6e8 |
| #30 | 9ed269e2e90816943db752811297540c971fe84c |
| #31 | 838a4fcfec9efb889d63b98864c4c6dace2daca2 |
| #32 | 11be7c38e8fa96fa50343ca87437c0d4cb632e9c |

This is independent fork CI, not approval by the upstream project. These are existing contributions, not five new PRs. They have not been tested together.

## New candidate (CP28–29)

Base: 7459226a1e3841ff4317cc170be91a5e41b8d25b. Candidate source: 2c465c998d76656fe9e56ef40b413c3821af9c9f. Tested head: 2a08b80dc8eb47fb3fcd1baf2676359d48e19965.

The runtime checker compared the complete tuple or dict returned by inspect.Signature.bind against the annotation for a single argument. Convert ordinary variadic annotations to homogeneous tuple or string-keyed dictionary expectations, reusing existing recursive checking and mismatch reporting.

[Run 49767889006](https://github.com/SamDevlab/typesafex/actions/runs/49767889006): baseline 5/15, candidate 15/15 on each Python version. [Run 49768071390](https://github.com/SamDevlab/typesafex/actions/runs/49768071390): 4/4 jobs successful after adding six public decorator cases (sync/async times strict/warn/off). Python 3.10: 155 passed, one skipped; 3.11–3.13: 156 passed each; total 623 passing executions and one skip, not 623 unique tests. Coverage 94%, Ruff clean.

## Scope and limits

Ordinary homogeneous variadic annotations only. PEP 646/692 Unpack, ParamSpec and unresolved forward references have not been qualified; no claim of complete typing semantics. Linux only. No official upstream issue or PR has been created for this finding. The contributing guide requires coordination before starting contribution work; search found no matching variadic issue/PR, but this is not proof that no competing work exists. Keep the candidate in the fork for review and coordination before submission. AI-assisted investigation and implementation.

## Reproduction

In a disposable checkout of the tested head, install with python -m pip install -e '.[dev]'; run python -m pytest --cov --cov-fail-under=90 and python -m ruff check . . For differential reproduction follow .github/workflows/lab-variadic-contracts.yml, which temporarily replaces only the checker source with the exact baseline and restores it before candidate testing.
