# Feature Specification: DTSA 5501 Module 5 Practice Session

**Feature Branch**: `001-dtsa5501-module5-practice` (no git branch used; the spec directory name is the identifier)

**Created**: 2026-12-15

**Status**: Draft

**Input**: User description: "Module 5 practice session for 01-data-structures-and-algorithms/01-algorithms-for-searching-sorting-and-indexing (DTSA 5501). A notebook in that course's module-05/ folder that prepares the learner for the course's coding final exam/assessment, with questions as close to the real ones as possible, guiding pseudocode in comments, no concrete answers, and verified accuracy."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Rehearse the Final Assessment (Priority: P1)

The learner opens one practice notebook at the end of DTSA 5501 and works through coding questions that look, read and feel like the real final assessment: same kind of wording, same structure (a problem statement, functions to complete, tests to run), and the same scale of work.

**Why this priority**: This is the whole purpose. A practice session that does not resemble the exam does not prepare the learner for it.

**Independent Test**: Compare the notebook with the module 1-4 problem sets. A reviewer should be unable to tell the practice questions apart from real course questions by format, wording style and difficulty.

**Acceptance Scenarios**:

1. **Given** the finished notebook, **When** the learner reads a question, **Then** it follows the same layout as the course problem sets (statement, function stubs, tests).
2. **Given** the course topics, **When** the learner scans the notebook, **Then** every major topic from modules 1-4 is covered by at least one question.
3. **Given** a question, **When** the learner reads its stated difficulty, **Then** it is no harder than the hardest comparable problem-set question.

---

### User Story 2 - Learn the Thinking Flow from Guiding Pseudocode (Priority: P1)

For every function the learner must write, the stub contains comment pseudocode that walks through the method step by step: what goes in, what comes out, the loop or recursion structure, edge cases and expected running time. The learner can turn the pseudocode into working code without needing outside help, and in doing so builds the habit of solving this kind of problem in the same order.

**Why this priority**: The learner's stated goal is mechanical skill and a repeatable thinking flow, not memorized answers.

**Independent Test**: A learner who knows the course material can finish every question using only the problem statement and its pseudocode.

**Acceptance Scenarios**:

1. **Given** any function stub, **When** the learner reads the comments, **Then** the pseudocode names the inputs, outputs, edge cases and complexity.
2. **Given** the pseudocode translated faithfully into code, **When** the tests run, **Then** they pass.
3. **Given** the notebook, **When** the learner searches it, **Then** no complete working solution to any question appears anywhere in it.

---

### User Story 3 - Check My Work Without Seeing the Answer (Priority: P2)

The learner runs the tests after each question and gets a clear pass or fail with a useful message. An unfinished question fails clearly. The tests check behavior and edge cases and do not reveal how the solution is written.

**Why this priority**: Without feedback the learner cannot tell whether practice worked, but this is secondary to having good questions.

**Independent Test**: Run the notebook with every stub unimplemented and confirm each test fails clearly. Run it again against a private correct implementation and confirm each test passes.

**Acceptance Scenarios**:

1. **Given** an unimplemented stub, **When** the learner runs its test, **Then** the test fails with a clear message and not a confusing crash.
2. **Given** a wrong implementation with a common mistake, **When** the tests run, **Then** at least one test catches it.
3. **Given** a correct implementation, **When** the tests run, **Then** all pass within a few seconds.

---

### Edge Cases

- A question covers a topic the course taught only in lecture notes or PDFs (bloom filters, count-min sketches, cuckoo hashing, string matching): the pseudocode must carry enough context that the question is answerable.
- Public material for a topic is thin or absent: the question is written fresh in the course's style instead of being omitted.
- A found problem turns out to be an actual graded assessment item or answer key: it is skipped and a similar new problem is written (constitution, Principle VII).
- Hash-based questions involve randomness: tests must stay stable across runs.
- Large inputs make a slow, wrong approach time out: the tests must still finish promptly on correct code.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The notebook MUST be saved in the course's `module-05/` folder and run top to bottom without network access.
- **FR-002**: Each question MUST follow the layout and wording style of the module 1-4 problem sets: statement, stubs to complete, tests.
- **FR-003**: Questions MUST cover every major topic from modules 1-4: binary search and loop invariants, merge sort, dynamic arrays and heaps, partitioning and quickselect/quicksort, hashing and universal hash families, bloom filters, count-min sketches, cuckoo hashing, and string matching.
- **FR-004**: Every function the learner must write MUST include step-by-step pseudocode in comments, giving inputs, outputs, edge cases and expected time and space complexity.
- **FR-005**: The notebook MUST NOT contain a solution, full or partial, to any practice question.
- **FR-006**: Tests MUST check behavior and edge cases without exposing the solution, and an unimplemented stub MUST fail clearly.
- **FR-007**: No question MAY be harder than the real assessment it models. Each MUST be answerable from its statement plus pseudocode using only course techniques.
- **FR-008**: Every pseudocode block, test and complexity claim MUST be verified against a private reference implementation that is not stored in the repo's study files.
- **FR-009**: Question styles MAY draw on openly available public practice material. Items that are clearly live graded assessment questions or answer keys MUST NOT be used.
- **FR-010**: Questions SHOULD be ordered from warm-up to exam level, and each SHOULD state which course topic it practices.
- **FR-011**: The spec's planning documents MUST record what each question was modeled on. The notebook itself carries no citations.

### Key Entities

- **Practice Question**: A problem statement, one or more function stubs with pseudocode, tests, the course topic it practices, and a record of what it was modeled on.
- **Course Topic**: One of the module 1-4 subjects the final assessment can draw on.
- **Reference Implementation**: A private correct solution used only to verify pseudocode and tests. It is never stored in the study notebook.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of module 1-4 topics listed in FR-003 are covered by at least one question.
- **SC-002**: 100% of the pseudocode blocks, when translated faithfully, pass all tests in the private verification run.
- **SC-003**: 0 complete solutions appear anywhere in the notebook.
- **SC-004**: With stubs unimplemented, 100% of tests fail with a readable message. With the reference implementation, 100% pass in under 30 seconds in total.
- **SC-005**: The learner can finish a practice question using only its statement and pseudocode, with no outside lookup, for at least 90% of the questions.
- **SC-006**: A side-by-side review finds each question matches a comparable course problem in format and difficulty, and none is harder.

## Assumptions

- The only user is the learner. The deliverable is one notebook, with no grading service or hosting.
- The real final assessment's exact format is unconfirmed (it is not in the repo). The working model is the module 1-4 problem sets: instructions, numbered problems with lettered parts, (A) algorithm design, (B) short written or conceptual answers, (C) code stubs with asserts. See constitution Principle V. The learner will correct this if the real exam differs.
- The course has no module-05 materials in the repo yet. The `module-05/` folder is empty.
- Python and the packages already used by the course notebooks are available in `.venv`.
- The learner is responsible for confirming the material they study is allowed under the course and honor-code rules.
- Practice sessions for other courses are separate specs and are out of scope here.
