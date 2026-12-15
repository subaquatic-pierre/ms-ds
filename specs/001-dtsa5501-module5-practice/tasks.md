---

description: "Task list for the DTSA 5501 module 5 practice session"
---

# Tasks: DTSA 5501 Module 5 Practice Session

**Input**: Design documents from `/specs/001-dtsa5501-module5-practice/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/notebook-format.md, quickstart.md

**Tests**: Separate test-first tasks are not requested. Verification (stubs fail, reference passes, mutants caught) is part of the spec (FR-008) and is in the final phase.

**Organization**: Grouped by user story. All work happens in the private scratch folder below, except the final notebook, which is the only committed file.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependencies)
- **[Story]**: US1, US2 or US3

## Path Conventions

- `SCRATCH` = `/tmp/claude-1000/s/980719175024/scratchpad/dtsa5501-m5/` (private, never committed)
- `NOTEBOOK` = `01-data-structures-and-algorithms/01-algorithms-for-searching-sorting-and-indexing/module-05/practice-session.ipynb` (the deliverable)
- `PS1`-`PS4` = the course problem sets in `module-01` to `module-04` under `01-data-structures-and-algorithms/01-algorithms-for-searching-sorting-and-indexing/`
- Problem files live in `SCRATCH/problems/pN.py`, one per problem, each exposing the problem's statement cells, stub cell, pseudocode and tests.
- Constitution rules apply to every task: no solutions in the notebook (II), pseudocode accurate and complete (III), no harder than the source problem set (IV).

---

## Phase 1: Setup

- [X] T001 Create `SCRATCH/` and `SCRATCH/problems/`, and confirm `module-05/` exists and is empty
- [X] T002 [P] Re-read PS1-PS4 notebooks in full and write a style note (`SCRATCH/style-notes.md`): wording, point values, how tests are phrased, typical input sizes, how written parts are prompted
- [ ] T003 [P] (NOT DONE: no web search was run; style came from PS1-PS4 only) Search public material for general-topic exercises on the seven topics and write style cues into `SCRATCH/style-notes.md`. Skip anything that is clearly a live graded assessment question or answer key (Principle VII)

---

## Phase 2: Foundational (blocks all stories)

- [X] T004 Write `SCRATCH/build_notebook.py` that assembles `NOTEBOOK` from `SCRATCH/problems/p1.py` to `p7.py` and the instructions cell, following `contracts/notebook-format.md` (no nbgrader metadata, plain asserts)
- [X] T005 Write the instructions cell text in `SCRATCH/problems/intro.py` (how to work, tests are local, no solutions included, the exam format is the problem sets' format)
- [X] T006 Write the problem-file template in `SCRATCH/problems/_template.py` (fields from `data-model.md`: statement, parts, stub, pseudocode, tests) so all seven problem files share one shape
- [X] T007 Write `SCRATCH/verify.py` skeleton with modes `--stubs`, `--reference`, `--mutants`, `--scan` as described in `quickstart.md`

**Checkpoint**: the build runs on empty problem files and produces a valid notebook.

---

## Phase 3: User Story 1 - Rehearse the Final Assessment (Priority: P1) MVP

**Goal**: seven problems whose format, wording, difficulty and scale match the problem sets and cover every FR-003 topic.

**Independent Test**: side by side with the problem sets, a reviewer cannot tell the questions apart by format, and no question is harder than its source.

- [X] T008 [P] [US1] Write Problem 1 (Binary search with loop invariants) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p1.py`, modeled on PS1 Problem 1 (crossover index) and Problem 2 (integer cube root), no harder than it
- [X] T009 [P] [US1] Write Problem 2 (Merge sort / multiway merge) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p2.py`, modeled on PS1 Problem 3 (multiway merge), no harder than it
- [X] T010 [P] [US1] Write Problem 3 (Dynamic arrays and heaps) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p3.py`, modeled on PS2 Problem 1 (least-k structure) and the dynamic-arrays notes, no harder than it
- [X] T011 [P] [US1] Write Problem 4 (Partitioning and quickselect) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p4.py`, modeled on PS3 Problem 1 (partition) and Problem 2 (bounded-range sort), no harder than it
- [X] T012 [P] [US1] Write Problem 5 (Universal hashing, Bloom filter, count-min sketch) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p5.py`, modeled on PS3 Problem 3 and PS4 Problems 1-2, no harder than it
- [X] T013 [P] [US1] Write Problem 6 (Cuckoo hashing) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p6.py`, modeled on the module-04 cuckoo hashing notes, no harder than it
- [X] T014 [P] [US1] Write Problem 7 (String matching with a rolling hash) statement and lettered parts (A design, B written, C code) in `SCRATCH/problems/p7.py`, modeled on the module-04 string matching notes, no harder than it
- [X] T015 [US1] Order the seven problems warm-up to exam level, check every FR-003 topic is covered, and record the final problem-to-source mapping in `specs/001-dtsa5501-module5-practice/research.md`

**Checkpoint**: statements and parts exist for all seven problems.

---

## Phase 4: User Story 2 - Guiding Pseudocode (Priority: P1)

**Goal**: every code stub carries step-by-step pseudocode from which the answer follows naturally.

**Independent Test**: a learner who knows the course can finish every question from the statement and pseudocode alone.

- [X] T016 [P] [US2] Write the pseudocode comment block for Problem 1's stub in `SCRATCH/problems/p1.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T017 [P] [US2] Write the pseudocode comment block for Problem 2's stub in `SCRATCH/problems/p2.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T018 [P] [US2] Write the pseudocode comment block for Problem 3's stub in `SCRATCH/problems/p3.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T019 [P] [US2] Write the pseudocode comment block for Problem 4's stub in `SCRATCH/problems/p4.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T020 [P] [US2] Write the pseudocode comment block for Problem 5's stub in `SCRATCH/problems/p5.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T021 [P] [US2] Write the pseudocode comment block for Problem 6's stub in `SCRATCH/problems/p6.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T022 [P] [US2] Write the pseudocode comment block for Problem 7's stub in `SCRATCH/problems/p7.py`: Input, Output, Edge cases, Time, Space, then numbered steps. Stub body is only `# your code here`
- [X] T023 [US2] Review all seven pseudocode blocks against `contracts/notebook-format.md` and the difficulty cap: steps in the right order, nothing missing that a student could not infer, no solution code

**Checkpoint**: all stubs are complete and guided.

---

## Phase 5: User Story 3 - Check My Work Without Seeing the Answer (Priority: P2)

**Goal**: local tests that fail clearly on unfinished code and pass on correct code, without revealing the solution.

**Independent Test**: stubs fail readably, a correct implementation passes everything in under 30 seconds.

- [X] T024 [P] [US3] Write the private reference implementation for Problem 1 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T025 [P] [US3] Write the private reference implementation for Problem 2 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T026 [P] [US3] Write the private reference implementation for Problem 3 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T027 [P] [US3] Write the private reference implementation for Problem 4 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T028 [P] [US3] Write the private reference implementation for Problem 5 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T029 [P] [US3] Write the private reference implementation for Problem 6 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T030 [P] [US3] Write the private reference implementation for Problem 7 in `SCRATCH/reference_solutions.py` (function names and signatures exactly as in the stub)
- [X] T031 [P] [US3] Write Problem 1's assert cell in `SCRATCH/problems/p1.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell
- [X] T032 [P] [US3] Write Problem 2's assert cell in `SCRATCH/problems/p2.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell
- [X] T033 [P] [US3] Write Problem 3's assert cell in `SCRATCH/problems/p3.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell
- [X] T034 [P] [US3] Write Problem 4's assert cell in `SCRATCH/problems/p4.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell
- [X] T035 [P] [US3] Write Problem 5's assert cell in `SCRATCH/problems/p5.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell
- [X] T036 [P] [US3] Write Problem 6's assert cell in `SCRATCH/problems/p6.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell
- [X] T037 [P] [US3] Write Problem 7's assert cell in `SCRATCH/problems/p7.py`: edge cases, seeded randomness where needed, messages that say what was tested, no solution code in the cell

**Checkpoint**: references and tests exist for all seven problems.

---

## Phase 6: Verify, Build and Polish

- [X] T038 Build `NOTEBOOK` with `SCRATCH/build_notebook.py`
- [X] T039 Run `SCRATCH/verify.py --stubs` and fix any assert that does not fail readably on an empty stub
- [X] T040 Run `SCRATCH/verify.py --reference` and fix any failure or any total runtime over 30 seconds (SC-004)
- [X] T041 Write at least two wrong variants per problem (common mistakes) into `SCRATCH/mutants.py`, run `verify.py --mutants`, and strengthen tests until every mutant fails (spec FR-008)
- [X] T042 Run `SCRATCH/verify.py --scan` to confirm no reference function body appears in `NOTEBOOK` and written-answer cells contain only `YOUR ANSWER HERE` (SC-003)
- [X] T043 Execute `NOTEBOOK` top to bottom in `.venv` with stubs untouched: failures only in assert cells, no network access
- [X] T044 Final review against `spec.md` success criteria SC-001 to SC-006 and the constitution principles I to VII. Fix anything that fails
- [X] T045 Tell the learner the notebook is ready and list anything flagged as unverified (constitution Principle VI)

---

## Dependencies & Execution Order

- Phase 1 first. Phase 2 needs Phase 1. Phases 3, 4 and 5 need Phase 2.
- Within a phase, tasks marked [P] touch different problem files and can run together.
- Phase 4 depends on the statements from Phase 3 (the stub signature comes from the problem). Phase 5's tests depend on the same signatures. Reference solutions (T024-T030) can start as soon as a problem's statement is written.
- Phase 6 needs Phases 3, 4 and 5 complete.

### Parallel example

After T015: run T016-T022 (pseudocode) and T024-T030 (references) at the same time, one per problem.

## Implementation Strategy

- **MVP**: User Story 1 alone gives questions that can be read and attempted, but not checked. Do not stop there: US3 is needed before the notebook is trustworthy.
- **Incremental**: finish one problem end to end first (Problem 1: statement, pseudocode, reference, tests, verify) to settle the style, then the rest in parallel.
- **Order of risk**: Problems 5-7 rely on the PDF-only topics (hashing, cuckoo, string matching) and need the most care for pseudocode context. Start them early.

