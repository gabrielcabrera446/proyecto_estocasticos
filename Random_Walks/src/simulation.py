"""
simulation.py — Simulación Monte Carlo vectorizada de la caminata aleatoria.

Se simulan N trayectorias a la vez (matriz N x T). Para comparar escenarios
de forma justa se usan NÚMEROS ALEATORIOS COMUNES (CRN): todos los escenarios
reciben la MISMA matriz de uniformes U, y cada U[i, t] se convierte en un paso:
    U < p              -> +1  (impulso)
    p <= U < p + r     ->  0  (pausa)
    U >= p + r         -> -1  (autocontrol)
Así, la diferencia entre E1 y E3 se debe a los parámetros, no al azar.
"""
import numpy as np

from config import Scenario, SEED

Z95 = 1.959964  # cuantil normal para IC 95 %


def common_uniforms(n_paths: int, T: int, seed: int = SEED) -> np.ndarray:
    """Matriz maestra de uniformes U[0,1) compartida por todos los escenarios."""
    rng = np.random.default_rng(seed)
    return rng.random((n_paths, T))


def steps_from_uniforms(U: np.ndarray, sc: Scenario) -> np.ndarray:
    """Inversión monótona: uniformes -> pasos en {+1, 0, -1}."""
    steps = np.full(U.shape, -1, dtype=np.int8)
    steps[U < sc.p + sc.r] = 0
    steps[U < sc.p] = 1
    return steps


def simulate(sc: Scenario, U: np.ndarray) -> dict:
    """
    Simula todas las trayectorias del escenario y aplica las barreras.
    Devuelve el resultado de cada ruta (+1 compra, -1 abandono, 0 inconclusa),
    el tiempo de absorción tau y las trayectorias DETENIDAS (quedan congeladas
    en la barrera una vez absorbidas).
    """
    n_paths, T = U.shape
    steps = steps_from_uniforms(U, sc)
    free_path = sc.x0 + np.cumsum(steps, axis=1, dtype=np.int32)   # sin barreras

    hit_up = free_path >= sc.B
    hit_down = free_path <= -sc.A
    hit_any = hit_up | hit_down
    absorbed = hit_any.any(axis=1)
    first_hit = np.where(absorbed, hit_any.argmax(axis=1), T)      # índice 0-based

    outcome = np.zeros(n_paths, dtype=np.int8)
    rows = np.where(absorbed)[0]
    outcome[rows] = np.where(hit_up[rows, first_hit[rows]], 1, -1)
    tau = np.where(absorbed, first_hit + 1, T + 1)                  # +1: paso 1..T

    # Trayectoria detenida: después de tau se queda en la barrera tocada
    t_idx = np.arange(T)[None, :]
    stopped = free_path.copy()
    frozen = t_idx >= first_hit[:, None]
    barrier_value = np.where(outcome == 1, sc.B, -sc.A)[:, None]
    stopped = np.where(frozen & absorbed[:, None], barrier_value, stopped)
    stopped = np.hstack([np.full((n_paths, 1), sc.x0), stopped])   # agrega t = 0

    return {"outcome": outcome, "tau": tau, "stopped": stopped}


def wilson_ci(k: int, n: int, z: float = Z95) -> tuple[float, float]:
    """Intervalo de Wilson al 95 % para una proporción k/n."""
    phat = k / n
    denom = 1 + z ** 2 / n
    center = (phat + z ** 2 / (2 * n)) / denom
    half = z * np.sqrt(phat * (1 - phat) / n + z ** 2 / (4 * n ** 2)) / denom
    return center - half, center + half


def summarize(sim: dict) -> dict:
    """Proporciones simuladas, IC de Wilson y tiempos medios condicionales."""
    out, tau = sim["outcome"], sim["tau"]
    n = len(out)
    res = {}
    for key, val in (("up", 1), ("down", -1), ("inc", 0)):
        k = int((out == val).sum())
        res[f"P_{key}"] = k / n
        res[f"CI_{key}"] = wilson_ci(k, n)
    res["E_tau_up"] = tau[out == 1].mean() if (out == 1).any() else np.nan
    res["E_tau_down"] = tau[out == -1].mean() if (out == -1).any() else np.nan
    res["mean_stopped"] = sim["stopped"].mean(axis=0)
    res["se_stopped"] = sim["stopped"].std(axis=0, ddof=1) / np.sqrt(n)
    return res
