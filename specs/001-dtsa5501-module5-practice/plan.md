# Implementation Plan: DTSA 5501 Module 5 Practice Session

**Branch**: `001-dtsa5501-module5-practice` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-dtsa5501-module5-practice/spec.md`

## Summary

Produce one Jupyter notebook, `module-05/practice-session.ipynb`, in the DTSA 5501 course folder. It has seven problems in the problem sets' format (A design, B written, C code with asserts), covering every module 1-4 topic. Each code stub carries guiding pseudocode in comments and no solution. A private reference implementation, kept in the session scratchpad and never committed, verifies the pseudocode and tests: tests must fail on empty stubs and pass on the reference.

## Technical Context

**Language/Version**: Python 3.13 (`.venv`)

**Primary Dependencies**: standard library only (`random`, `math`, `heapq` if the course uses it). `numpy` is available but not needed. Course notebooks use plain Python.

**Storage**: files only. One `.ipynb`.

**Testing**: plain `assert` cells, as in the course notebooks. Verification harness is a private script that executes the notebook's cells with the reference solutions injected.

**Target Platform**: the learner's local Jupyter in `.venv`, no network.

**Project Type**: study material (a single notebook), not an application.

**Performance Goals**: all tests finish in under 30 seconds in total with a correct solution (spec SC-004).

**Constraints**: no solutions in the committed notebook. No harder than the problem sets. Tests deterministic (seeded randomness).

**Scale/Scope**: 7 problems, roughly 3 parts each. Comparable in length to one problem set.

## Constitution Check

*GATE: passed before Phase 0 and re-checked after Phase 1.*

| Principle | How the plan satisfies it |
|---|---|
| I. Fidelity | Each problem is mapped to the problem-set question it imitates (research.md, "Question blueprint"). |
| II. No concrete answers | Notebook ships stubs only. Reference solutions live outside the repo. |
| III. Guiding pseudocode | Every code stub has pseudocode comments with inputs, outputs, edge cases and complexity (contracts/notebook-format.md). |
| IV. Calibrated difficulty | Each problem is capped at the difficulty of its source problem-set question. |
| V. Course-style notebooks | A/B/C structure and asserts per Principle V. |
| VI. Verified accuracy | Verification workflow in quickstart.md: stubs fail, reference passes, plus mutant checks. |
| VII. Integrity of sources | Public material is for style only. Live assessment items and answer keys are skipped. |

No violations, so Complexity Tracking is not needed.

## Project Structure

### Documentation (this feature)

```text
specs/001-dtsa5501-module5-practice/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── notebook-format.md
├── checklists/requirements.md
└── tasks.md            # created later by /speckit-tasks
```

### Source Code (repository root)

```text
01-data-structures-and-algorithms/
└── 01-algorithms-for-searching-sorting-and-indexing/
    └── module-05/
        └── practice-session.ipynb     # the deliverable (committed)

<session scratchpad>/dtsa5501-m5/       # NOT in the repo
├── reference_solutions.py              # private correct implementations
├── build_notebook.py                   # generates the notebook
└── verify.py                           # runs the checks in quickstart.md
```

**Structure Decision**: one deliverable file in the existing empty `module-05/` folder. Build and verification scripts and the reference solutions stay outside the repo so no solution is ever committed (Principle II, VI).
