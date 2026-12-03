# Cadenas_Markov/src — Ciclo de vida de una cuenta de ahorro (Ecuador)

## Cómo ejecutar
```bash
pip install numpy pandas matplotlib
python3 Cadenas_Markov/src/main.py      # desde la raíz del repo (~3 s)
```
Regenera `Cadenas_Markov/results/figures/` y `Cadenas_Markov/results/tables/`.

## Qué hace cada archivo
| Archivo | Responsabilidad |
|---|---|
| `model.py` | Estados, lectura de las 4 matrices desde `data/tabla_calibracion_transiciones_banca.csv`, validación (filas suman 1), escenarios de estrés (δ) y adopción (λ). |
| `analytics.py` | Los 4 análisis obligatorios exactos: `P^n`, `π^(n) = π^(0) P^n`, `π*`, y absorción (`N = (I−Q)^{-1}`, `t = N1`, `B = NR`, tiempos condicionales). |
| `simulation.py` | Monte Carlo: 50 000 cuentas hasta absorción (régimen A) y una cartera de 50 000 cuentas durante 120 meses (régimen B). |
| `plotting.py` | Figuras IEEE. |
| `main.py` | Orquestador con criterios de aceptación: \|B_MC − B\| < 0.006, error relativo de t < 1.5 %, TV(MC, π*) < 0.008. |

## Estados
E1 ahorro activo · E2 esporádico/transaccional · E3 dormante · E4 choque de liquidez · A1 conversión a DPF · A2 cierre.
- **Régimen A (absorbente):** A1 y A2 son finales → vida de una cuenta.
- **Régimen B (ergódico):** el DPF vence/renueva y las bajas se reponen → composición de la cartera del banco a largo plazo.

## Resultados clave
| Métrica | Tradicional | Programado |
|---|---|---|
| P(DPF) desde E2, `B[E2,A1]` | 0.233 | 0.621 |
| Meses hasta absorción desde E2 | 19.1 | 18.3 |
| Meses en ahorro activo desde E2, `N[E2,E1]` | 2.5 | 6.5 |
| Fondeo estable π*(E1)+π*(A1) | 22.7 % | 56.9 % |
| \|λ₂\| (velocidad de convergencia) | 0.873 | 0.870 |
| Adopción mínima λ* para P(DPF \| E2) > 50 % | — | 0.685 |
