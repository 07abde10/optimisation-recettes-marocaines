from simplexe import SimplexProblem, SimplexSolver
from graphique import show_graph


def get_user_inputs():
    print("=" * 50)
    print("  OPTIMISATION DES RECETTES MAROCAINES")
    print("=" * 50)

    print("\n── Profits par plat (DH) ──")
    c1 = float(input("  Profit Tajine      (défaut 60) : ") or 60)
    c2 = float(input("  Profit Tanjia      (défaut 80) : ") or 80)
    c3 = float(input("  Profit Lham Barkouk(défaut 70) : ") or 70)

    print("\n── Stock disponible ──")
    b1 = float(input("  Viande   en kg  (défaut 40) : ") or 40)
    b2 = float(input("  Légumes  en kg  (défaut 10) : ") or 10)
    b3 = float(input("  Huile    en L   (défaut  4) : ") or 4)
    b4 = float(input("  Épices   en kg  (défaut  1) : ") or 1)

    return [c1, c2, c3], [b1, b2, b3, b4]


# ── Saisie utilisateur ──────────────────────────
c, b = get_user_inputs()

# ── Matrice des contraintes (fixe) ─────────────
A = [
    [1,     1.5,  1   ],
    [0.5,   0.03, 0   ],
    [0.05,  0.1,  0.15],
    [0.002, 0.004, 0.2]
]

# ── Méthode graphique (2 variables) ────────────
print("\n[Méthode Graphique] Affichage du graphique...")
show_graph(A, b, c)

# ── Méthode du simplexe (3 variables) ──────────
problem = SimplexProblem(c, A, b)
solver = SimplexSolver(problem)
solver.solve()
