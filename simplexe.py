import numpy as np


class SimplexProblem:
    def __init__(self, c, A, b):
        self.c = np.array(c, dtype=float)
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)


class SimplexTableau:
    def __init__(self, problem):
        rows, cols = problem.A.shape
        self.tableau = np.zeros((rows + 1, cols + rows + 1))
        self.tableau[:-1, :cols] = problem.A
        self.tableau[:-1, cols:cols + rows] = np.eye(rows)
        self.tableau[:-1, -1] = problem.b
        self.tableau[-1, :cols] = -problem.c

    def display(self):
        print(np.round(self.tableau, 4))


class SimplexSolver:
    def __init__(self, problem):
        self.problem = problem
        self.tableau = SimplexTableau(problem)

    def _find_pivot(self):
        last_row = self.tableau.tableau[-1, :-1]
        pivot_col = int(np.argmin(last_row))
        if last_row[pivot_col] >= 0:
            return None, None
        col_vals = self.tableau.tableau[:-1, pivot_col]
        rhs = self.tableau.tableau[:-1, -1]
        ratios = np.where(col_vals > 0, rhs / col_vals, np.inf)
        pivot_row = int(np.argmin(ratios))
        return pivot_row, pivot_col

    def _pivot(self, row, col):
        self.tableau.tableau[row] /= self.tableau.tableau[row, col]
        for r in range(len(self.tableau.tableau)):
            if r != row:
                self.tableau.tableau[r] -= self.tableau.tableau[r, col] * self.tableau.tableau[row]

    def solve(self):
        n_vars = len(self.problem.c)
        n_constraints = len(self.problem.b)
        basis = list(range(n_vars, n_vars + n_constraints))

        for iteration in range(1, 20):
            print(f"\n{'='*40}")
            print(f"  ITERATION {iteration}")
            print(f"{'='*40}")
            self.tableau.display()

            pivot_row, pivot_col = self._find_pivot()
            if pivot_row is None:
                print("\n✔ Solution optimale atteinte.")
                break
            print(f"  → Pivot : ligne {pivot_row + 1}, colonne {pivot_col + 1}")
            basis[pivot_row] = pivot_col
            self._pivot(pivot_row, pivot_col)

        print(f"\n{'='*40}")
        print("  RÉSULTATS FINAUX")
        print(f"{'='*40}")
        solution = np.zeros(n_vars)
        for i, b in enumerate(basis):
            if b < n_vars:
                solution[b] = round(self.tableau.tableau[i, -1], 4)

        noms = ['x1 (Tajines)', 'x2 (Tanjias)', 'x3 (Lham Barkouk)']
        for i, val in enumerate(solution):
            print(f"  {noms[i]} = {val}")

        z = round(self.problem.c @ solution, 4)
        print(f"\n  Profit maximal Z = {z} DH")
        return solution, z

