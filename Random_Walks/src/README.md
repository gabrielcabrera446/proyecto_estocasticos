# Random_Walks/src — Impulso vs. autocontrol en una sesión de compra online

## Cómo ejecutar
```bash
pip install numpy pandas matplotlib     # dependencias
python3 Random_Walks/src/main.py        # desde la raíz del repo (~3 s)
```
Regenera todo en `Random_Walks/results/figures/` y `Random_Walks/results/tables/`.
Si alguna validación falla, el script se detiene con un `AssertionError`.

## Qué hace cada archivo
| Archivo | Responsabilidad |
|---|---|
| `config.py` | Parámetros de los escenarios E1, E2, E3, E3a, E3b; semilla 2026; N = 50 000; mallas de sensibilidad. |
| `analytics.py` | Cálculo **exacto**: matriz Q tridiagonal, propagación hasta T, matriz fundamental N = (I−Q)⁻¹, ruina del jugador, chequeos (conservación, Wald, espectral). |
| `simulation.py` | Monte Carlo vectorizado con números aleatorios comunes (CRN) e intervalos de Wilson. |
| `plotting.py` | Figuras IEEE (pdf + png). |
| `main.py` | Orquestador: valida, simula, compara exacto vs. MC (tolerancia 3.5 σ), barre parámetros y exporta. |

## Modelo en una línea
`X_{t+1} = X_t + ξ`, con ξ = +1 (p), 0 (r), −1 (q); se absorbe en +B (compra) o −A (abandono); si llega a T = 60 pasos sin tocar barrera, la sesión queda inconclusa.

## Resultados clave (T = 60 pasos ≈ 3 min)
| Escenario | P(compra) exacta | P(compra) MC | P(abandono) | P(inconclusa) |
|---|---|---|---|---|
| E1 Base | 0.2910 | 0.2920 | 0.0648 | 0.6442 |
| E2 Urgencia + anclaje | 0.6805 | 0.6814 | 0.0057 | 0.3138 |
| E3 Nudge | 0.1075 | 0.1073 | 0.1110 | 0.7815 |
| E3a Solo alerta+pausa | 0.1854 | 0.1857 | 0.1110 | 0.7036 |
| E3b Solo B = 12 | 0.1873 | 0.1875 | 0.0648 | 0.7479 |
