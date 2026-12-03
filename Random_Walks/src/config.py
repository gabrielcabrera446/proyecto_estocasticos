"""
config.py — Parámetros del modelo de Caminata Aleatoria (Random Walk).

Aplicación: impulso vs. autocontrol en una sesión de compra online.
Cada paso t = 1..T es una micro-interacción de ~3 s (ver foto, precio, envío...).
El estado X_t es el "impulso neto" del consumidor:
    X_{t+1} = X_t + xi,   xi = +1 (prob p), 0 (prob r), -1 (prob q)
Barreras absorbentes:
    +B  -> compra impulsiva
    -A  -> abandono consciente del carrito (autocontrol)
Si en t = T no se tocó ninguna barrera -> sesión inconclusa ("solo miraba").

Valores sincronizados con Random_Walks/data/benchmarks_empiricos_rw.csv
y Random_Walks/research/03_escenarios_y_preguntas_cuantitativas.md
"""
from dataclasses import dataclass
from pathlib import Path

# ---------------------------------------------------------------------------
# Reproducibilidad y tamaños muestrales
# ---------------------------------------------------------------------------
SEED = 2026            # semilla única de todo el módulo
N_SIM = 50_000         # trayectorias por escenario principal (>= 10 000 exigido)
N_GRID = 10_000        # trayectorias por punto de la malla de sensibilidad
DT_SECONDS = 3.0       # duración física de un paso

# ---------------------------------------------------------------------------
# Rutas de salida (relativas a la carpeta Random_Walks/)
# ---------------------------------------------------------------------------
MODULE_DIR = Path(__file__).resolve().parents[1]
FIG_DIR = MODULE_DIR / "results" / "figures"
TAB_DIR = MODULE_DIR / "results" / "tables"


@dataclass(frozen=True)
class Scenario:
    """Un escenario conductual = un juego completo de parámetros."""
    code: str     # identificador corto (E1, E2, ...)
    name: str     # nombre legible
    A: int        # barrera inferior en -A
    B: int        # barrera superior en +B
    x0: int       # condición inicial (anclaje)
    p: float      # prob. paso +1 (impulso)
    q: float      # prob. paso -1 (autocontrol)
    r: float      # prob. paso 0 (pausa)
    T: int = 60   # horizonte de la sesión en pasos

    def __post_init__(self):
        # Validaciones básicas del modelo: probabilidades válidas y X0 interior
        assert abs(self.p + self.q + self.r - 1.0) < 1e-12, f"{self.code}: p+q+r != 1"
        assert min(self.p, self.q, self.r) >= 0, f"{self.code}: probabilidad negativa"
        assert -self.A < self.x0 < self.B, f"{self.code}: X0 debe estar entre las barreras"

    @property
    def mu(self) -> float:
        """Deriva media por paso E[xi] = p - q."""
        return self.p - self.q

    @property
    def var_step(self) -> float:
        """Varianza por paso Var(xi) = (p + q) - (p - q)^2."""
        return (self.p + self.q) - (self.p - self.q) ** 2


# ---------------------------------------------------------------------------
# Escenarios principales (tabla de research/03, sección 2)
# ---------------------------------------------------------------------------
E1 = Scenario("E1", "Base (checkout fluido)",         A=10, B=10, x0=0, p=0.43, q=0.37, r=0.20)
E2 = Scenario("E2", "Urgencia + anclaje",             A=10, B=10, x0=3, p=0.46, q=0.34, r=0.20)
E3 = Scenario("E3", "Nudge (fricción deliberativa)",  A=10, B=12, x0=0, p=0.40, q=0.38, r=0.22)
E3a = Scenario("E3a", "Ablación: solo alerta+pausa",  A=10, B=10, x0=0, p=0.40, q=0.38, r=0.22)
E3b = Scenario("E3b", "Ablación: solo 2 pasos (B=12)", A=10, B=12, x0=0, p=0.43, q=0.37, r=0.20)

MAIN_SCENARIOS = [E1, E2, E3, E3a, E3b]

# ---------------------------------------------------------------------------
# Mallas de sensibilidad (escenario E4)
# ---------------------------------------------------------------------------
GRID_P = [0.34, 0.36, 0.38, 0.40, 0.42, 0.43, 0.44, 0.46, 0.48, 0.50, 0.52]  # con r = 0.20
GRID_B = [8, 10, 12, 14, 16]
GRID_X0 = [-3, -2, -1, 0, 1, 2, 3, 4, 5]
GRID_T = [30, 45, 60, 90, 120, 180]
GRID_R = [0.00, 0.10, 0.20, 0.30]       # manteniendo p/(p+q) = 0.5375 como en E1
