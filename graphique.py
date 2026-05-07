import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog


def _find_optimal(A, b, c):
    A2 = [row[:2] for row in A]
    res = linprog([-c[0], -c[1]], A_ub=A2, b_ub=b, bounds=[(0, None), (0, None)])
    if res.success:
        return round(res.x[0], 2), round(res.x[1], 2)
    return 0, 0


def show_graph(A, b, c):
    labels = [
        f'Viande : x1 + 1.5x2 ≤ {b[0]}',
        f'Légumes : 0.5x1 + 0.03x2 ≤ {b[1]}',
        f'Huile : 0.05x1 + 0.1x2 ≤ {b[2]}',
        f'Épices : 0.002x1 + 0.004x2 ≤ {b[3]}',
    ]

    x = np.linspace(0, max(b[0] * 2, 50), 400)
    curves = []
    for i, row in enumerate(A):
        a1, a2 = row[0], row[1]
        ci = np.maximum(0, (b[i] - a1 * x) / a2) if a2 != 0 else np.full_like(x, np.inf)
        curves.append(ci)

    feasible = np.minimum.reduce(curves)

    plt.figure(figsize=(10, 8))
    for ci, label in zip(curves, labels):
        plt.plot(x, np.minimum(ci, max(b) * 3), label=label)

    plt.fill_between(x, 0, feasible, where=(feasible >= 0),
                     color='lightblue', alpha=0.5, label='Région réalisable')

    x_opt, y_opt = _find_optimal(A, b, c)
    z_opt = round(c[0] * x_opt + c[1] * y_opt, 2)

    plt.scatter(x_opt, y_opt, color='red', s=100, zorder=5)
    plt.text(x_opt + 0.5, y_opt + 0.5,
             f'Optimal ({x_opt}, {y_opt})\nZ = {z_opt} DH', fontsize=9)

    lim = max(b[0] * 1.5, 50)
    plt.xlim(0, lim)
    plt.ylim(0, lim)
    plt.xlabel('Nombre de Tajines (x1)')
    plt.ylabel('Nombre de Tanjias (x2)')
    plt.title('Optimisation de la Production – Méthode Graphique')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
