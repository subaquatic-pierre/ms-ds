# Contract: Practice Notebook Format

The notebook is the interface the learner uses. These rules are checked during verification and review.

## Structure

1. First cell: instructions (how to work, that tests are local, no solutions included).
2. Problems 1 to 7, each starting with a markdown cell `## Problem N: <title>`.
3. Parts labeled `### (A)`, `### (B)`, `### (C)`.

## Code parts

- A stub cell with the signature, a pseudocode comment block, `# your code here`, then `raise NotImplementedError("<message>")` so an unfinished stub fails clearly (a body of only comments is a syntax error).
- The pseudocode block MUST list: `Input`, `Output`, `Edge cases`, `Time`, `Space`, then numbered steps.
- Directly after the stub, an assert cell.

## Tests

- Check behavior and edge cases. Never reproduce solution code.
- Failure messages say what was tested (for example "Test 3 failed: empty list").
- An unimplemented stub (body is only the comment) MUST produce a failing assert, not an unrelated crash where practical.
- Random behavior is seeded.

## Written parts

- A prompt with guiding questions, then a cell containing only `YOUR ANSWER HERE`.
- No answers anywhere in the notebook.

## Whole notebook

- Runs top to bottom in `.venv` with no network.
- With correct code the full run takes under 30 seconds.
