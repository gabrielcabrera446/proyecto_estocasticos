"""
analytics.py — Resultados EXACTOS de la caminata aleatoria con dos barreras.

Idea central: los estados interiores {-A+1, ..., B-1} forman una matriz
tridiagonal Q (transiciones entre estados no absorbidos). Con Q podemos:
  1) Propagar la distribución paso a paso hasta T  -> probabilidades exactas en
     horizonte finito (compra, abandono, inconclusa).
  2) Invertir (I - Q) -> matriz fundamental N  -> resultados con T = infinito
     (ruina del jugador, tiempos medios de absorción).
Todo esto sirve como "verdad" contra la que se valida la simulación Monte Carlo.
"""
import numpy as np

from config import Scenario


# ---------------------------------------------------------------------------
# Construcción de la matriz de estados transitorios
# ---------------------------------------------------------------------------
def interior_states(sc: Scenario) -> np.ndarray:
    """Estados no absorbentes: -A+1, ..., B-1."""
    return np.arange(-sc.A + 1, sc.B)


def build_Q(sc: Scenario) -> np.ndarray:
    """Matriz tridiagonal Q: p arriba, q abajo, r en la diagonal."""
    n = sc.A + sc.B - 1
    Q = np.zeros((n, n))
    for i in range(n):
        Q[i, i] = sc.r
        if i + 1 < n:
            Q[i, i + 1] = sc.p
        if i - 1 >= 0:
            Q[i, i - 1] = sc.q
    return Q


def build_R(sc: Scenario) -> np.ndarray:
    """Matriz R (n x 2): columna 0 -> absorción en +B, columna 1 -> en -A."""
    n = sc.A + sc.B - 1
    R = np.zeros((n, 2))
    R[-1, 0] = sc.p   # desde B-1 un paso +1 llega a +B
    R[0, 1] = sc.q    # desde -A+1 un paso -1 llega a -A
    return R


def idx(sc: Scenario, x: int) -> int:
    """Índice de fila/columna de Q que corresponde al estado x."""
    return x + sc.A - 1


# ---------------------------------------------------------------------------
# 1) Horizonte finito T (lo que realmente pasa en una sesión de 3 min)
# ---------------------------------------------------------------------------
def finite_horizon(sc: Scenario, T: int | None = None) -> dict:
    """
    Propaga la distribución de X_t restringida a 'no absorbido todavía'.
    Devuelve:
      f_up[t]   = P(tau = t, X_tau = +B)   densidad de tiempos de compra
      f_down[t] = P(tau = t, X_tau = -A)   densidad de tiempos de abandono
      mean_stopped[t] = E[X_{t ^ tau}]     trayectoria media detenida
    """
    T = sc.T if T is None else T
    Q = build_Q(sc)
    states = interior_states(sc)
    v = np.zeros(len(states))
    v[idx(sc, sc.x0)] = 1.0                       # arranca en X0 con prob 1

    f_up = np.zeros(T + 1)
    f_down = np.zeros(T + 1)
    mean_stopped = np.zeros(T + 1)
    mean_stopped[0] = sc.x0

    for t in range(1, T + 1):
        f_up[t] = v[-1] * sc.p                    # masa que salta de B-1 a +B
        f_down[t] = v[0] * sc.q                   # masa que salta de -A+1 a -A
        v = v @ Q                                 # masa que sigue en el interior
        mean_stopped[t] = (v @ states
                           + sc.B * f_up[: t + 1].sum()
                           - sc.A * f_down[: t + 1].sum())

    P_up, P_down = f_up.sum(), f_down.sum()
    P_inc = v.sum()
    t_axis = np.arange(T + 1)
    E_tau_trunc = (t_axis * (f_up + f_down)).sum() + T * P_inc    # E[tau ^ T]

    return {
        "P_up": P_up, "P_down": P_down, "P_inc": P_inc,
        "f_up": f_up, "f_down": f_down,
        "mean_stopped": mean_stopped,
        "E_tau_up_in_session": (t_axis * f_up).sum() / P_up if P_up > 0 else np.nan,
        "E_tau_down_in_session": (t_axis * f_down).sum() / P_down if P_down > 0 else np.nan,
        "E_tau_trunc": E_tau_trunc,
    }


# ---------------------------------------------------------------------------
# 2) Horizonte infinito (ruina del jugador): matriz fundamental N
# ---------------------------------------------------------------------------
def infinite_horizon(sc: Scenario) -> dict:
    """
    N = (I - Q)^{-1}: N[i, j] = visitas esperadas al estado j partiendo de i.
    t = N 1         : tiempo esperado hasta absorción.
    Bm = N R        : probabilidades de absorción (+B, -A).
    Tiempos condicionales (transformada h de Doob): t_a = N b_a / b_a.
    """
    Q, R = build_Q(sc), build_R(sc)
    n = Q.shape[0]
    N = np.linalg.inv(np.eye(n) - Q)
    t = N @ np.ones(n)
    t_var = (2 * N - np.eye(n)) @ t - t ** 2
    Bm = N @ R
    i0 = idx(sc, sc.x0)
    b_up, b_down = Bm[:, 0], Bm[:, 1]
    t_up = (N @ b_up) / b_up
    t_down = (N @ b_down) / b_down
    return {
        "u": Bm[i0, 0], "v": Bm[i0, 1],
        "E_tau": t[i0], "SD_tau": np.sqrt(t_var[i0]),
        "E_tau_up": t_up[i0], "E_tau_down": t_down[i0],
    }


def gambler_ruin_closed_form(sc: Scenario) -> float:
    """
    Fórmula cerrada clásica de la ruina del jugador (comprobación de N R).
    La pausa r no cambia QUIÉN gana, solo CUÁNDO: se usa p* = p/(p+q).
    """
    k, L = sc.x0 + sc.A, sc.A + sc.B          # distancia a -A y ancho total
    if abs(sc.p - sc.q) < 1e-15:
        return k / L
    rho = sc.q / sc.p
    return (1 - rho ** k) / (1 - rho ** L)


def dominant_eigenvalue(sc: Scenario) -> float:
    """Autovalor dominante de Q: controla la cola geométrica de tau."""
    return float(np.max(np.abs(np.linalg.eigvals(build_Q(sc)))))


# ---------------------------------------------------------------------------
# Comprobaciones numéricas automáticas (Gate 3 -> 4 de AGENTS.md)
# ---------------------------------------------------------------------------
def validate_exact(sc: Scenario) -> None:
    fh = finite_horizon(sc)
    ih = infinite_horizon(sc)
    # (a) conservación de probabilidad en T
    assert abs(fh["P_up"] + fh["P_down"] + fh["P_inc"] - 1) < 1e-12
    # (b) matriz fundamental = fórmula cerrada de ruina del jugador
    assert abs(ih["u"] - gambler_ruin_closed_form(sc)) < 1e-10
    # (c) identidad de Wald truncada: E[X_{T^tau}] = X0 + mu E[tau ^ T]
    wald = sc.x0 + sc.mu * fh["E_tau_trunc"]
    assert abs(fh["mean_stopped"][-1] - wald) < 1e-10
    # (d) Q^T por descomposición espectral = Q^T por potencia de matriz
    Q = build_Q(sc)
    w, V = np.linalg.eig(Q)
    QT_spec = (V @ np.diag(w ** sc.T) @ np.linalg.inv(V)).real
    assert np.max(np.abs(QT_spec - np.linalg.matrix_power(Q, sc.T))) < 1e-10
