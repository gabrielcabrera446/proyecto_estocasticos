# Proyecto Integrador — Procesos Estocásticos (2026-1)

**Institución:** Universidad San Francisco de Quito (USFQ) — Colegio de Ciencias e Ingenierías  
**Asignatura:** Procesos Estocásticos  
**Profesor:** Henry Carvajal Mora  
**Documento rector:** [ProyectoIntegrador_2026_1_Proc_Estocasticos.pdf](./ProyectoIntegrador_2026_1_Proc_Estocasticos.pdf)

---

## 1. Propósito del Repositorio

Este proyecto desarrolla de forma **modular, reproducible y 100% local** dos aplicaciones independientes basadas en procesos estocásticos discretos, orientadas a modelado cuantitativo, simulación computacional, análisis e interpretación en contextos reales:

| Dominio | Carpeta Aislada | Modelo Estocástico | Temática Aplicada | Guía de Arranque |
| :--- | :--- | :--- | :--- | :--- |
| **Módulo 1** | [`Random_Walks/`](./Random_Walks/) | Caminatas Aleatorias (*Random Walks*) | **Economía del Comportamiento** | [`Random_Walks/GUIA_INVESTIGACION.md`](./Random_Walks/GUIA_INVESTIGACION.md) |
| **Módulo 2** | [`Cadenas_Markov/`](./Cadenas_Markov/) | Cadenas de Markov en Tiempo Discreto | **Banca y Ahorro** | [`Cadenas_Markov/GUIA_INVESTIGACION.md`](./Cadenas_Markov/GUIA_INVESTIGACION.md) |
| **Integración** | [`Paper_IEEE/`](./Paper_IEEE/) | Informe Técnico IEEE (doble columna) | Síntesis conjunta (3–4 páginas) | Compilación local vía `tectonic` |

> **Principio de diseño (Fase 1):** Las carpetas `Random_Walks/` y `Cadenas_Markov/` están estrictamente separadas para que distintos agentes trabajen en paralelo sin interferencias, generando investigación, datos, código y resultados independientes por cada temática antes de integrarse en el artículo final.

---

## Ejecutar el código en tu computadora

Necesitas Python 3.9 o superior. Con estas líneas bajas el repositorio, instalas las librerías y corres los dos módulos (tarda unos 6 segundos):

```bash
git clone https://github.com/gabrielcabrera446/proyecto_estocasticos.git
cd proyecto_estocasticos
python -m pip install -r requirements.txt
python ejecutar.py
```

En Mac o Linux usa `python3` en lugar de `python` si el primero no existe. Para correr un solo módulo: `python ejecutar.py rw` (caminata aleatoria) o `python ejecutar.py mc` (cadena de Markov). También se pueden correr por separado: `python Random_Walks/src/main.py` y `python Cadenas_Markov/src/main.py`. Las figuras y tablas se regeneran en `results/` de cada módulo.

---

## 2. Arquitectura Modular de Directorios

```text
Procesos Estocásticos/
├── ProyectoIntegrador_2026_1_Proc_Estocasticos.pdf   # Enunciado, requisitos y rúbrica oficial USFQ
├── README.md                                         # Arquitectura maestra, fases y entorno local
├── AGENTS.md                                         # Gobernanza multi-agente, permisos y compuertas
│
├── Random_Walks/                                     # [Aislado] Dominio: Economía del Comportamiento
│   ├── GUIA_INVESTIGACION.md                         # Hoja de ruta de investigación (Fase 2)
│   ├── research/                                     # Marco teórico, parámetros y formulación formal
│   ├── data/                                         # Tablas de calibración y literatura empírica
│   ├── src/                                          # Módulos Python de simulación (>=10,000 rutas)
│   └── results/
│       ├── figures/                                  # Gráficas listas para IEEE (.pdf / .png)
│       └── tables/                                   # Métricas y resúmenes cuantitativos (.csv / .json)
│
├── Cadenas_Markov/                                   # [Aislado] Dominio: Banca y Ahorro
│   ├── GUIA_INVESTIGACION.md                         # Hoja de ruta de investigación (Fase 2)
│   ├── research/                                     # Justificación de P y diseño absorbente/ergódico
│   ├── data/                                         # Benchmarks bancarios y fuentes empíricas
│   ├── src/                                          # Módulos Python analíticos (P^n, N, pi) y Monte Carlo
│   └── results/
│       ├── figures/                                  # Gráficas listas para IEEE (.pdf / .png)
│       └── tables/                                   # Matrices, tiempos medios y estacionarias (.csv / .json)
│
└── Paper_IEEE/                                       # [Integración - Fase 4] Informe técnico LaTeX
    └── figures/                                      # Copia o enlace controlado de figuras finales
```

### Función de cada subdirectorio
- **`research/`**: Documentación matemática y bibliográfica previa al código (supuestos, justificación de parámetros, preguntas cuantitativas).
- **`data/`**: Insumos de calibración o series de referencia documentadas con su fuente.
- **`src/`**: Código fuente en Python modular, comentado y reproducible (con semillas aleatorias fijas).
- **`results/figures/` y `results/tables/`**: Salidas generadas automáticamente por `src/` con formato editorial compatible con doble columna IEEE.
- **`Paper_IEEE/`**: Código fuente `.tex` en plantilla `IEEEtran` y el PDF final compilado localmente.

---

## 3. Flujo de Trabajo por Despliegues (4 Fases)

El proyecto se ejecuta de manera incremental con compuertas de validación definidas en [`AGENTS.md`](./AGENTS.md):

1. **Fase 1 — Arquitectura y Guías (completada):**  
   Creación del esqueleto modular, reglas de aislamiento entre agentes (`AGENTS.md`), documentación maestra (`README.md`) y guías de investigación para ambas temáticas. *Sin código, datos sintéticos ni redacción LaTeX prematura.*
2. **Fase 2 — Investigación y Modelado Matemático (completada):**  
   Cada agente temático investiga literatura/fuentes empíricas, selecciona una línea de aplicación, formaliza el modelo estocástico en `research/` y define las preguntas cuantitativas y escenarios comparativos.
3. **Fase 3 — Implementación Computacional y Resultados (completada):**  
   Desarrollo del código modular en `src/` (`python3`), ejecución de simulaciones (`>= 10,000` trayectorias en *Random Walks*; análisis matricial + simulación de validación en *Cadenas de Markov*), y exportación de figuras y tablas en `results/`.
4. **Fase 4 — Redacción IEEE, Empaquetado y Defensa Oral (completada; ver `GUIA_EXPOSICION.md`):**  
   Integración de resultados en `Paper_IEEE/` con extensión estricta de **3 a 4 páginas**, compilación local en PDF, verificación del paquete `.zip` entregable y preparación de la exposición oral ejecutiva de **20 minutos**.

---

## 4. Entorno Local de Ejecución y Compilación LaTeX

Todo el ciclo de trabajo se ejecuta **exclusivamente en entorno local** (sin Overleaf ni Google Colab):

- **Cómputo y Simulación (`python3`):**  
  Ejecución reproducible mediante scripts locales en cada módulo (`Random_Walks/src/` y `Cadenas_Markov/src/`).
- **Compilación LaTeX Local (`tectonic`):**  
  El entorno cuenta con `tectonic` instalado localmente (`/opt/homebrew/bin/tectonic`), lo cual permite compilar documentos `IEEEtran` directamente a PDF y resolver paquetes y referencias de forma automática sin servicios en la nube:
  ```bash
  tectonic Paper_IEEE/main.tex
  ```
  *(La creación de `Paper_IEEE/main.tex` corresponde únicamente a la Fase 4).*

---

## 5. Alineación con Requisitos y Rúbrica Oficial (USFQ)

De acuerdo con [`ProyectoIntegrador_2026_1_Proc_Estocasticos.pdf`](./ProyectoIntegrador_2026_1_Proc_Estocasticos.pdf), todo el desarrollo posterior debe satisfacer:

### Criterios de Evaluación (25% cada uno, sobre 10 puntos)
1. **Formulación y modelado del problema (25%):** Contextualización realista, supuestos explícitos y pertinencia matemática del modelo.
2. **Implementación computacional y resultados (25%):** Código limpio, modular, reproducible y con salidas gráficas/numéricas claras.
3. **Análisis e interpretación de resultados (25%):** Respuesta rigurosa a preguntas cuantitativas, análisis de sensibilidad/escenarios y discusión crítica de limitaciones.
4. **Informe técnico y exposición oral (25%):** Artículo IEEE claro y conciso (3–4 páginas) y defensa oral de 20 minutos donde **todos los integrantes** puedan explicar el modelo, el código y las conclusiones.

### Criterios Anti-Trivialidad e Integridad Académica
- Prohibido presentar simulaciones o matrices sin preguntas cuantitativas ni interpretación real (Sección VII).
- El código debe mantener estructura modular, nombres descriptivos, comentarios claros, semillas fijas y separación nítida entre ambas aplicaciones (Sección VIII).
- **Regla de dominio e integridad (Sección XIII):** El equipo humano debe comprender y poder defender cada ecuación, línea de código, supuesto y resultado generado.

---

## 6. Cómo reproducir todo

```bash
pip install numpy pandas matplotlib
python3 Random_Walks/src/main.py       # caminata aleatoria (≈3 s)
python3 Cadenas_Markov/src/main.py     # cadena de Markov (≈3 s)
tectonic Paper_IEEE/main.tex           # informe IEEE (4 páginas)
```

| Entregable | Ubicación |
|---|---|
| Código RW | `Random_Walks/src/` (ver su `README.md`) |
| Código Markov | `Cadenas_Markov/src/` (ver su `README.md`) |
| Figuras y tablas | `*/results/figures/` y `*/results/tables/` |
| Informe IEEE | `Paper_IEEE/main.tex` y `Paper_IEEE/main.pdf` |
| Reparto de la exposición | `GUIA_EXPOSICION.md` |
