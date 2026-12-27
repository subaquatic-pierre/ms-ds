# Problem Set 4: worked solutions

SAT, DPLL and 3-coloring. The code blocks run in order inside `problem-set-4.ipynb` (same folder), after the cells that define the provided classes and helpers.

## 1. CNF satisfiability

### Question 1

**Question.** Satisfy $(x_1 \lor x_2 \lor \lnot x_4)(\lnot x_2 \lor \lnot x_3 \lor x_1)(\lnot x_1 \lor \lnot x_2 \lor \lnot x_3)$.

**Answer.** `x1 = True, x2 = False`; `x3`, `x4` can be anything. `x1` satisfies clauses 1 and 2, and `¬x2` satisfies clause 3.

### `evaluate`

**Question.** Return +1 (satisfied), -1 (violated) or 0 (undecided) for a partial assignment.

**Idea.**
- A clause is **true** if any literal is true.
- It is **false** only if every literal is false.
- One false clause sinks the formula. All true clauses satisfy it. Anything else is undecided.

```python
def evaluate(self, partial_truth_assignment):
    result = 1
    for clause in self.clauses:
        values = [self.evaluate_literal(partial_truth_assignment, l) for l in clause]
        if 1 in values:
            continue
        if 0 not in values:
            return -1
        result = 0  # keep going: a later clause may be false
    return result


SATInstance.evaluate = evaluate  # in the notebook this is a method of the class
```

**Complexity.** Θ(L), where L is the total number of literals.

### DPLL

**Question.** Search recursively for a satisfying assignment. Return `(True, assignment)` or `(False, None)`.

**Idea.** Backtracking: set `x_j`, evaluate, recurse only if undecided. If both values fail, **remove `x_j`** before returning, because the dictionary is shared with the caller.

```python
def dpll_algorithm(formula, partial_truth_assign, j):
    for value in (True, False):
        partial_truth_assign[j] = value
        e = formula.evaluate(partial_truth_assign)
        if e == 1:
            return True, partial_truth_assign
        if e == 0:
            ok, result = dpll_algorithm(formula, partial_truth_assign, j + 1)
            if ok:
                return True, result
    del partial_truth_assign[j]
    return False, None


def solve_formula(formula):
    return dpll_algorithm(formula, {}, 1)
```

**Complexity.** O(2ⁿ · L) worst case. Pruning on -1 helps in practice, not in the worst case.

**Watch for.** Every successful branch needs an explicit `return`. Without it the code carries on, overwrites `x_j`, and can report a satisfiable formula as unsatisfiable. Test with `SATInstance(1, [[1]])`.

## 2. 3-coloring with a SAT solver

### Part A: Check a coloring

**Question.** Is the given map from vertices to `{1,2,3}` a valid 3-coloring?

**Idea.** Every vertex has a legal color, and no edge joins two equal colors.

```python
def is_three_coloring(graph, coloring):
    if any(coloring.get(v) not in (1, 2, 3) for v in range(graph.n)):
        return False
    return all(coloring[i] != coloring[j] for i, j in graph.get_list_of_edges())
```

**Complexity.** Θ(n + m) for n vertices and m edges.

### Question B: The clauses

**Question.** Express the coloring rules with variables `x_{i,c}` ("vertex i has color c").

| Rule | Clauses |
|---|---|
| Vertex `i` has a color | $x_{i,1} \lor x_{i,2} \lor x_{i,3}$ |
| Not two colors | $\lnot x_{i,a} \lor \lnot x_{i,b}$ for (a,b) = (1,2), (1,3), (2,3) |
| Edge `(i,k)` not monochrome | $\lnot x_{i,c} \lor \lnot x_{k,c}$ for c = 1, 2, 3 |

**Idea.** "Not both P and Q" is the same as `¬P ∨ ¬Q`.

That is `4n + 3m` clauses over `3n` variables.

### Translation and solving

**Question.** Build the SAT instance, solve it and read the coloring back.

**Idea.** Vertices are `0..n-1`, so `x_{i,c}` gets the variable number `3i + c`, which covers `1..3n`.

```python
def var(i, c):
    return 3 * i + c


def translate_three_coloring(graph):
    s = SATInstance(3 * graph.n, [])
    for i in range(graph.n):
        s.add_clause([var(i, 1), var(i, 2), var(i, 3)])
        for a, b in [(1, 2), (1, 3), (2, 3)]:
            s.add_clause([-var(i, a), -var(i, b)])
    for i, k in graph.get_list_of_edges():
        for c in (1, 2, 3):
            s.add_clause([-var(i, c), -var(k, c)])
    return s


def extract_graph_coloring_from_truth_assignment(graph, truth_assign):
    return {
        i: c
        for i in range(graph.n)
        for c in (1, 2, 3)
        if truth_assign.get(var(i, c))  # .get: DPLL may leave variables unset
    }


def solve_three_coloring(graph):
    ok, truth_assign = solve_formula(translate_three_coloring(graph))
    if not ok:
        return None
    return extract_graph_coloring_from_truth_assignment(graph, truth_assign)
```

**Complexity.** Translation is Θ(n + m). Solving is exponential in the worst case.

**Big picture.** A coloring can be *checked* quickly (3-coloring is in NP). Reducing it to SAT shows SAT is at least as hard. NP-completeness of 3-coloring needs the *other* direction: SAT reduces to 3-coloring.
