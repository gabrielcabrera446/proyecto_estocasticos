"""
simulation.py — Monte Carlo de la cadena de Markov (valida los cálculos exactos).

Se simulan muchas cuentas en paralelo. En cada mes, para cada cuenta en el
estado i se sortea el siguiente estado con la fila i de P (método de la
transformada inversa sobre la suma acumulada de la fila).
"""
import numpy as np

from model import SEED


def step(states: np.ndarray, P: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Avanza un mes a todas las cuentas a la vez."""
    cum = np.cumsum(P, axis=1)                  # suma acumulada por fila
    u = rng.random(len(states))
    nxt = (u[:, None] > cum[states]).sum(axis=1)
    return np.minimum(nxt, P.shape[0] - 1)      # protección por redondeo


def simulate_absorption(P_abs: np.ndarray, start: int, n_paths: int,
                        seed: int = SEED, max_months: int = 2000) -> dict:
    """
    Régimen A: sigue n_paths cuentas desde 'start' hasta que caen en A1 o A2.
    Devuelve el destino (4 = A1, 5 = A2), el mes de absorción y los meses
    pasados en cada estado transitorio (estimador MC de la fila de N).
    """
    rng = np.random.default_rng(seed)
    s = np.full(n_paths, start)
    tau = np.zeros(n_paths, dtype=int)
    visits = np.zeros((n_paths, 4))
    alive = np.ones(n_paths, dtype=bool)
    for m in range(1, max_months + 1):
        idx = np.where(alive)[0]
        if idx.size == 0:
            break
        visits[idx, s[idx]] += 1                # cuenta el mes en el estado actual
        s[idx] = step(s[idx], P_abs, rng)
        absorbed = idx[s[idx] >= 4]
        tau[absorbed] = m
        alive[absorbed] = False
    assert not alive.any(), "aumentar max_months"
    return {"dest": s, "tau": tau, "visits": visits}


def simulate_portfolio(P_erg: np.ndarray, pi0: np.ndarray, n_paths: int,
                       n_months: int, seed: int = SEED) -> np.ndarray:
    """
    Régimen B: cartera de n_paths cuentas que arranca con distribución pi0.
    Devuelve la distribución empírica de la cartera en cada mes (n_months+1 x 6).
    """
    rng = np.random.default_rng(seed)
    s = rng.choice(len(pi0), size=n_paths, p=pi0)
    hist = np.zeros((n_months + 1, len(pi0)))
    hist[0] = np.bincount(s, minlength=len(pi0)) / n_paths
    for n in range(1, n_months + 1):
        s = step(s, P_erg, rng)
        hist[n] = np.bincount(s, minlength=len(pi0)) / n_paths
    return hist
