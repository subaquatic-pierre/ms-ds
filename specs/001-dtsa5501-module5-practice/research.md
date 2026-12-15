# Research: DTSA 5501 Module 5 Practice Session

No `NEEDS CLARIFICATION` items remained in Technical Context. The findings below drive the design.

## Decision 1: Notebook format

- **Decision**: Follow the problem-set format: instructions cell, numbered problems with lettered parts (A design, B written, C code), asserts for code parts, an answer cell for written parts.
- **Rationale**: All four problem sets (checked in this repo) use this structure and nbgrader metadata. The real final's format is unconfirmed, so the problem sets are the best evidence.
- **Alternatives considered**: code-only questions (rejected: the problem sets mix written and code parts). A format with hidden tests (rejected: practice must give clear local feedback).

## Decision 2: nbgrader metadata

- **Decision**: Do not include nbgrader metadata in the practice notebook.
- **Rationale**: It exists to support a grading service. The learner grades locally with asserts.
- **Alternatives considered**: copying the metadata for authenticity (rejected: no benefit, and it can confuse local Jupyter).

## Decision 3: Verification

- **Decision**: Keep reference solutions in a private scratch script. A verify script (a) runs the notebook with stubs and checks every assert-cell fails readably, (b) injects the references and checks every assert passes within the time limit, (c) injects a few deliberately wrong variants and checks at least one assert catches each.
- **Rationale**: satisfies Principle VI without storing solutions in the repo.
- **Alternatives considered**: storing the reference in a gitignored folder inside the repo (rejected: easy to commit by mistake, and the user asked for none in the repo's study files).

## Decision 4: Source material

- **Decision**: Use the module 1-4 problem sets as the main style guide. Search public material only for general-topic exercises and style cues. Skip any item that is clearly a live graded assessment question or answer key (constitution Principle VII). Record what each question was modeled on in the blueprint below, not in the notebook.
- **Rationale**: matches the constitution and the learner's instruction.

## Decision 5: Randomness

- **Decision**: Any hashing problem seeds its random generator in the tests and tests properties (no false negatives, bounded error) rather than exact outputs.
- **Rationale**: stable results across runs.

## Question blueprint

Seven problems. Each is modeled on a problem-set question and capped at its difficulty.

| # | Topic (spec FR-003) | Modeled on | Parts |
|---|---|---|---|
| 1 | Binary search with loop invariants | PS1 Problem 1 (crossover index), Problem 2 (integer cube root) | A design with invariant, B invariant/termination reason, C code |
| 2 | Merge sort / multiway merge | PS1 Problem 3 (multiway merge) | A design, B complexity, C code |
| 3 | Dynamic arrays and heaps | PS2 Problem 1 (least-k structure), dynamic-arrays notes | A design, B amortized cost, C code |
| 4 | Partitioning and quickselect | PS3 Problem 1 (partition), Problem 2 (bounded-range sort) | A design, B invariant, C code |
| 5 | Universal hashing, Bloom filter, count-min sketch | PS3 Problem 3, PS4 Problems 1 and 2 | A design, B error reasoning, C code |
| 6 | Cuckoo hashing | module-04 cuckoo hashing notes | A design, B why insertions can loop, C code |
| 7 | String matching (rolling hash) | module-04 string matching notes | A design, B collision reasoning, C code |

Exact wording, inputs and test cases are written during implementation and recorded here if they change.

## Final problem map (as implemented)

| # | Title | Points | Source it imitates |
|---|---|---|---|
| 1 | Lower Bound and Range Counting | 20 | PS1 P1 helper with left/right and invariants, P2 integer cube root |
| 2 | Merging Sorted Lists Without Duplicates | 20 | PS1 P3 multiway merge |
| 3 | Shrinking Dynamic Arrays and the k Largest Elements | 25 | dynamic-arrays notes, PS2 P1 (heap structure) |
| 4 | Partitioning and the k-th Smallest Element | 25 | PS3 P1 partition, P2 bounded-range sort |
| 5 | Bloom Filters and Count-Min Sketches | 30 | PS3 P3, PS4 P1-P2 (integer keys instead of words) |
| 6 | Cuckoo Hashing | 25 | module-04 cuckoo hashing notes |
| 7 | Rabin-Karp String Matching | 25 | module-04 string matching notes |

Public web search for extra style cues (T003) was not run.
