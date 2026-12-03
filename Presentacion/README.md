# Presentación (18 diapositivas, ≈18.5 min)

Presentación oral del proyecto integrador, en formato de artifact de Claude (Slides, 1920×1080).

- **Versión en línea:** https://claude.ai/artifact/AHNGV8QXddz6ujRheUkcq9 (enlace privado de Isaac Espinosa; hay que pedirle que la comparta).
- `deck/`: fuente de la presentación. `deck.css` es el estilo compartido, `slides/*.html` una sección por diapositiva (con las notas del orador dentro de `<aside>`), `deck.json` la configuración.
- `figuras/`: las 8 figuras con la paleta de la presentación (se generan con `fuente/run_figs.py`, que reutiliza `Random_Walks/src` y `Cadenas_Markov/src` con la misma semilla 2026).
- `fuente/`: `build.py` genera `deck/slides/*.html` y `deck.json` a partir de `notes.json` (notas del orador). Tiene rutas absolutas del entorno donde se construyó: ajústalas si lo ejecutas en otro lado. Las imágenes del artifact se subieron como recursos propios (`/_blob/...`); fuera del artifact usa los PNG de `figuras/`.

## Reparto

| Quién | Diapositivas |
|---|---|
| Gabriel Cabrera | 1–5 (portada, motivación, modelo y ecuaciones de la caminata, escenarios) |
| Isaac Espinosa | 6–8 y 14–15 (resultados, horizonte, nudge, sensibilidad de Markov, conclusiones) |
| Xiao Li | 9–13 (cadena de Markov: estados, matriz, ecuaciones, absorción, estacionaria) |
| Dorian Alvarez | 16–18 (código, validación y demo) |

El guion completo con tiempos está en `../GUIA_EXPOSICION.md`.
