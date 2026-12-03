"""
model.py — Estados, matrices de transición y parámetros del módulo de Markov.

Aplicación: ciclo de vida mensual de una cuenta de ahorro minorista en Ecuador.
Estados (en este orden en todas las matrices):
    E1 Ahorro activo      E2 Ahorro esporádico / transaccional
    E3 Saldo dormante     E4 Desahorro por choque de liquidez
    A1 Conversión a DPF   A2 Cierre / abandono de la cuenta
Dos productos (escenarios):
    trad = cuenta de ahorro tradicional (depósitos manuales)
    prog = ahorro programado con débito automático
Dos regímenes:
    A (absorbente): A1 y A2 son finales -> vida de UNA cuenta.
    B (ergódico):   el DPF vence/renueva y las bajas se reponen -> CARTERA del banco.
Las probabilidades se leen de data/tabla_calibracion_transiciones_banca.csv,
donde cada fila tiene su justificación empírica y su fuente.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 2026
N_SIM = 50_000                      # trayectorias Monte Carlo por experimento
STATES = ["E1", "E2", "E3", "E4", "A1", "A2"]
LABELS = {
    "E1": "Ahorro activo", "E2": "Esporádico", "E3": "Dormante",
    "E4": "Choque de liquidez", "A1": "DPF", "A2": "Cierre",
}
TRANSIENT = [0, 1, 2, 3]            # índices de E1..E4
ABSORBING = [4, 5]                  # índices de A1, A2

MODULE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = MODULE_DIR / "data" / "tabla_calibracion_transiciones_banca.csv"
FIG_DIR = MODULE_DIR / "results" / "figures"
TAB_DIR = MODULE_DIR / "results" / "tables"

# Distribuciones iniciales de cartera (análisis de evolución pi^(n))
INITIAL_DISTRIBUTIONS = {
    "transaccional": np.array([0, 1, 0, 0, 0, 0], dtype=float),
    "ahorro_activo": np.array([1, 0, 0, 0, 0, 0], dtype=float),
    "mixta": np.array([0.15, 0.50, 0.25, 0.10, 0.00, 0.00]),
}
HORIZONS = [1, 3, 6, 12, 24, 36]    # meses reportados
DELTA_GRID = np.round(np.arange(0, 0.0801, 0.01), 3)    # estrés de liquidez (M3)
LAMBDA_GRID = np.round(np.linspace(0, 1, 21), 3)         # adopción del producto (M4)


def load_matrices(path: Path = DATA_FILE) -> dict:
    """
    Construye las 4 matrices 6x6 desde el CSV de calibración:
    P['abs']['trad'], P['abs']['prog'], P['erg']['trad'], P['erg']['prog'].
    """
    df = pd.read_csv(path)
    regime_key = {"Regimen_A_Absorbente": "abs", "Regimen_B_Ergodico": "erg"}
    product_col = {"trad": "prob_escenario_tradicional", "prog": "prob_escenario_ahorro_programado"}
    P = {"abs": {}, "erg": {}}
    for reg_name, reg in regime_key.items():
        sub = df[df["regimen"] == reg_name]
        for prod, col in product_col.items():
            M = np.zeros((6, 6))
            for _, row in sub.iterrows():
                M[STATES.index(row["estado_origen"]), STATES.index(row["estado_destino"])] = row[col]
            validate_stochastic(M, f"{reg}/{prod}")
            P[reg][prod] = M
    # Las filas E1..E4 deben ser idénticas en ambos regímenes (misma dinámica operativa)
    for prod in ("trad", "prog"):
        assert np.allclose(P["abs"][prod][:4], P["erg"][prod][:4])
    return P


def validate_stochastic(M: np.ndarray, name: str = "") -> None:
    """Toda matriz de transición: entradas >= 0 y filas que suman 1."""
    assert (M >= -1e-15).all(), f"{name}: probabilidad negativa"
    assert np.allclose(M.sum(axis=1), 1.0, atol=1e-12), f"{name}: filas no suman 1"


def split_canonical(P_abs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Forma canónica P = [[Q, R], [0, I]] -> devuelve Q (4x4) y R (4x2)."""
    return P_abs[np.ix_(TRANSIENT, TRANSIENT)], P_abs[np.ix_(TRANSIENT, ABSORBING)]


def stress_matrix(P: np.ndarray, delta: float) -> np.ndarray:
    """
    Escenario M3 (estrés macro): sube en +delta la prob. de pasar a E4 desde
    E1, E2, E3 y lo compensa restando delta de la permanencia p_ii.
    """
    S = P.copy()
    for i in (0, 1, 2):
        S[i, 3] += delta
        S[i, i] -= delta
    validate_stochastic(S, f"estres delta={delta}")
    return S


def blend(P_trad: np.ndarray, P_prog: np.ndarray, lam: float) -> np.ndarray:
    """Escenario M4: adopción parcial lambda del ahorro programado."""
    return (1 - lam) * P_trad + lam * P_prog
