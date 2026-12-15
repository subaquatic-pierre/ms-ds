# Quickstart: Verify the Practice Notebook

Prerequisites: repo root, `.venv` active, the private scripts in the session scratchpad (`dtsa5501-m5/`).

## 1. Build

Generate `module-05/practice-session.ipynb` with the build script.

## 2. Stubs fail clearly

Run `verify.py --stubs`. Expected: every assert cell fails, each with a readable message, and there are no unrelated crashes.

## 3. Reference passes

Run `verify.py --reference`. Expected: every assert passes and total time is under 30 seconds.

## 4. Mutants are caught

Run `verify.py --mutants`. Expected: each deliberately wrong variant fails at least one assert.

## 5. No solutions

Run `verify.py --scan`. Expected: no reference function body appears in the notebook text, and written-answer cells contain only `YOUR ANSWER HERE`.

## 6. Fresh run

In `.venv`, open the notebook and run all cells with stubs untouched. Expected: failures only in the assert cells, nothing else.

Format rules: see [contracts/notebook-format.md](contracts/notebook-format.md). Entities: see [data-model.md](data-model.md).
