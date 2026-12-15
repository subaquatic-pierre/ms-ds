# Data Model: DTSA 5501 Module 5 Practice Session

This is study material, so the "data" is the structure of the notebook and its verification artifacts.

## Practice Notebook

- **Location**: `module-05/practice-session.ipynb`
- Contains an instructions cell, then 7 Problems in order.

## Problem

| Field | Rule |
|---|---|
| number | 1 to 7, in warm-up to exam order |
| title | names the task, not the technique, where the technique would give the answer away |
| topic | one of the FR-003 topics |
| statement | markdown cell, in the style of the problem sets |
| parts | one or more of A (design), B (written), C (code) |
| modeled on | a problem-set question (recorded in research.md, not in the notebook) |

## Part

| Field | Rule |
|---|---|
| kind | design, written or code |
| prompt | markdown cell with guiding prompts |
| answer area | written parts: an empty "YOUR ANSWER HERE" cell. Code parts: a stub |
| tests | code parts only: assert cell checking behavior and edge cases |

## Code Stub

| Field | Rule |
|---|---|
| signature | given, matching what the tests call |
| pseudocode | comment block: inputs, outputs, edge cases, complexity, steps in order |
| body | `# your code here`, nothing else |

## Reference Implementation (private)

One correct function per code stub, kept outside the repo. Used only by the verify script.

## Relationships

Notebook 1-to-many Problem, Problem 1-to-many Part, code Part 1-to-1 Code Stub and 1-to-1 test cell, Code Stub 1-to-1 Reference Implementation.
