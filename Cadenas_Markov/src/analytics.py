"""
analytics.py — Los 4 análisis obligatorios de la cadena de Markov, en forma exacta.

 1. Probabilidades en n pasos           P^n  (Chapman-Kolmogorov)
 2. Evolución de una distribución       pi^(n) = pi^(0) P^n
 3. Distribución estacionaria           pi* P = pi*,  sum(pi*) = 1
 4. Estados absorbentes                 N = (I-Q)^-1, t = N 1, B = N R
"""
import numpy as np

from model import split_canonical


# --------------------------------------------------------------------------
# 1 y 2. P^n y evolución de distribuciones
# --------------------------------------------------------------------------
def n_step(P: np.ndarray, n: int) -> np.ndarray:
    """Matriz de transición en n pasos."""
    return np.linalg.matrix_power(P, n)


def evolve(pi0: np.ndarray, P: np.ndarray, n_max: int) -> np.ndarray:
    """Devuelve una matriz (n_max+1) x 6 con pi^(0), pi^(1), ..., pi^(n_max)."""
    out = np.zeros((n_max + 1, len(pi0)))
    out[0] = pi0
    for n in range(1, n_max + 1):
        out[n] = out[n - 1] @ P
    return out


# --------------------------------------------------------------------------
# 3. Distribución estacionaria y velocidad de convergencia
# --------------------------------------------------------------------------
def stationary(P: np.ndarray) -> np.ndarray:
    """
    Resuelve pi (P - I) = 0 junto con sum(pi) = 1.
    Se reemplaza una ecuación redundante por la de normalización.
    """
    n = P.shape[0]
    A = (P - np.eye(n)).T
    A[-1, :] = 1.0
    b = np.zeros(n)
    b[-1] = 1.0
    pi = np.linalg.solve(A, b)
    assert np.allclose(pi @ P, pi, atol=1e-12) and (pi > 0).all()
    return pi


def spectral_gap(P: np.ndarray) -> dict:
    """|lambda_2| controla qué tan rápido pi^(n) se acerca a pi*."""
    lam = np.sort(np.abs(np.linalg.eigvals(P)))[::-1]
    l2 = lam[1]
    return {"lambda2": l2, "gap": 1 - l2, "t_relax": -1 / np.log(l2)}


def total_variation(a: np.ndarray, b: np.ndarray) -> float:
    return 0.5 * np.abs(a - b).sum(axis=-1)


def is_regular(P: np.ndarray, n_max: int = 10) -> int:
    """Menor n tal que P^n > 0 (todas las entradas): prueba de ergodicidad."""
    for n in range(1, n_max + 1):
        if (n_step(P, n) > 0).all():
            return n
    return -1


# --------------------------------------------------------------------------
# 4. Análisis absorbente (régimen A)
# --------------------------------------------------------------------------
def absorbing_analysis(P_abs: np.ndarray) -> dict:
    """
    N[i,j]   meses esperados en el estado transitorio j partiendo de i
    t        meses esperados hasta absorción (DPF o cierre)
    t_var    varianza de ese tiempo (Kemeny & Snell)
    Bm       Bm[i,0] = P(terminar en DPF), Bm[i,1] = P(terminar en cierre)
    t_cond   tiempo esperado condicionado al destino (transformada h de Doob)
    """
    Q, R = split_canonical(P_abs)
    assert np.max(np.abs(np.linalg.eigvals(Q))) < 1          # rho(Q) < 1
    N = np.linalg.inv(np.eye(4) - Q)
    t = N @ np.ones(4)
    t_var = (2 * N - np.eye(4)) @ t - t ** 2
    Bm = N @ R
    assert np.allclose(Bm.sum(axis=1), 1)
    t_cond = np.column_stack([(N @ Bm[:, a]) / Bm[:, a] for a in (0, 1)])
    return {"Q": Q, "R": R, "N": N, "t": t, "sd": np.sqrt(t_var), "B": Bm,
            "t_cond": t_cond, "rhoQ": float(np.max(np.abs(np.linalg.eigvals(Q))))}


def cumulative_absorption(P_abs: np.ndarray, n_max: int) -> np.ndarray:
    """
    Probabilidad acumulada de estar en A1 / A2 al mes n, desde cada E_i.
    Devuelve array (n_max+1, 4, 2): [n, estado inicial, destino].
    """
    out = np.zeros((n_max + 1, 4, 2))
    Pn = np.eye(6)
    for n in range(1, n_max + 1):
        Pn = Pn @ P_abs
        out[n] = Pn[:4, 4:]
    return out


def coupling_check(P_erg: np.ndarray) -> float:
    """
    Proposición del research/02: pi*_T = (pi*_A P_{A,T}) N.
    Liga el régimen ergódico con la matriz fundamental del régimen absorbente.
    Devuelve el error máximo (debe ser ~1e-16).
    """
    pi = stationary(P_erg)
    Q = P_erg[:4, :4]
    N = np.linalg.inv(np.eye(4) - Q)
    phi = pi[4:] @ P_erg[4:, :4]
    return float(np.max(np.abs(pi[:4] - phi @ N)))


def stationary_sensitivity(P_trad: np.ndarray, P_prog: np.ndarray) -> np.ndarray:
    """
    Derivada exacta d pi*/d lambda en lambda = 0 usando la matriz fundamental
    ergódica Z = (I - P + 1 pi*)^-1:  d pi* = pi* (P_prog - P_trad) Z.
    """
    pi = stationary(P_trad)
    Z = np.linalg.inv(np.eye(6) - P_trad + np.outer(np.ones(6), pi))
    return pi @ (P_prog - P_trad) @ Z
