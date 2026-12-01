# AGENTS.md — Arquitectura de Orquestación y Reglas Multi-Agente

Este documento define las **direcciones de proceso, límites de escritura, contratos técnicos y compuertas de validación** que todo agente o colaborador debe cumplir al trabajar en este repositorio.

---

## 1. Principio Rector: Aislamiento Estricto por Dominio

El proyecto exige mantener completamente diferenciadas las dos aplicaciones estocásticas (Sección VIII del enunciado oficial). Para garantizar modularidad y evitar acoplamientos, colisiones de archivos o mezcla de parámetros:

1. **`Random_Walks/`** y **`Cadenas_Markov/`** operan como **espacios de trabajo aislados**.
2. Ningún agente temático puede crear, modificar o eliminar archivos dentro de la carpeta del otro dominio.
3. Ningún script en `Random_Walks/src/` puede importar módulos de `Cadenas_Markov/src/` (ni viceversa).
4. La convergencia de ambos mundos ocurre **únicamente en Fase 4** dentro de `Paper_IEEE/`, consumiendo salidas ya validadas de `results/`.

---

## 2. Mapa de Roles, Permisos y Direcciones de Proceso

| Agente | Dominio Temático | Lectura Permitida | Escritura Exclusiva | Guía Rectora |
| :--- | :--- | :--- | :--- | :--- |
| **Agente RW** | Caminatas Aleatorias — *Economía del Comportamiento* | Raíz (`README.md`, `AGENTS.md`, PDF oficial) + `Random_Walks/` | `Random_Walks/` (`research/`, `data/`, `src/`, `results/`) | [`Random_Walks/GUIA_INVESTIGACION.md`](./Random_Walks/GUIA_INVESTIGACION.md) |
| **Agente MC** | Cadenas de Markov — *Banca y Ahorro* | Raíz (`README.md`, `AGENTS.md`, PDF oficial) + `Cadenas_Markov/` | `Cadenas_Markov/` (`research/`, `data/`, `src/`, `results/`) | [`Cadenas_Markov/GUIA_INVESTIGACION.md`](./Cadenas_Markov/GUIA_INVESTIGACION.md) |
| **Agente Editorial IEEE** *(Fase 4)* | Redacción Científica y Compilación Local | Todo el proyecto (solo lectura en los módulos temáticos) | `Paper_IEEE/` | `README.md` + Sección X del PDF oficial |

### Reglas Operativas de Despliegue
- **Ejecución paralela segura:** En Fase 2 (Investigación) y Fase 3 (Simulación), el **Agente RW** y el **Agente MC** pueden ejecutarse en paralelo porque sus rutas de escritura son disjuntas.
- **Cero improvisación de estructura:** Todo artefacto generado debe ubicarse en su subcarpeta designada (`research/`, `data/`, `src/`, `results/figures/`, `results/tables/`). Nunca dejar archivos sueltos en la raíz del proyecto ni en subdirectorios temporales.

---

## 3. Compuertas de Calidad entre Fases (Stage Gates)

Ningún agente puede saltar directamente al siguiente despliegue sin satisfacer la compuerta correspondiente:

### Gate 1 → 2: Inicio de Investigación
- **Condición:** El agente leyó `README.md`, `AGENTS.md` y el `GUIA_INVESTIGACION.md` de su carpeta.
- **Acción permitida:** Exploración bibliográfica, búsqueda de benchmarks/fuentes reales y diseño de propuestas en `research/`.
- **Prohibición:** No escribir código de producción ni generar figuras antes de cerrar el modelo matemático.

### Gate 2 → 3: Aprobación Matemática antes de Código
El Agente RW o MC **no puede escribir archivos `.py` en `src/`** hasta que en su carpeta `research/` existan y estén verificados:
1. **Problema contextualizado:** Fenómeno real/plausible (prohibido usar ejemplos artificiales sin contexto, Sección VII del PDF).
2. **Formulación matemática completa:**
   - *En `Random_Walks/`:* Reglas de transición, probabilidades, condición inicial $X_0$, horizonte/barreras y justificación conductual.
   - *En `Cadenas_Markov/`:* Espacio de estados discreto explícito, matriz de transición $P$ válida ($\sum_j p_{ij} = 1$), justificación documentada de cada transición y diseño explícito para analizar $P^n$, evolución inicial, distribución estacionaria/límite y estados absorbentes.
3. **Mínimo 2–3 preguntas cuantitativas** formuladas antes de simular, junto con los escenarios comparativos (ej. escenario base vs. intervención/política).

### Gate 3 → 4: Validación Computacional antes del Paper IEEE
Antes de habilitar al **Agente Editorial IEEE** en `Paper_IEEE/`:
1. **Reproducibilidad:** Toda ejecución usa semilla aleatoria explícita (`np.random.default_rng(seed)`) e imprime o guarda sus parámetros de corrida.
2. **Validación mínima por dominio:**
   - *Random Walks:* Al menos **`10,000` trayectorias simuladas** por escenario, verificación de conservación de probabilidades y chequeo de consistencia con cotas analíticas cuando aplique.
   - *Cadenas de Markov:* Validación numérica de estocasticidad de $P$, cálculo analítico exacto ($P^n$, $\pi^{(n)}$, $N=(I-Q)^{-1}$, $B=NR$, $\pi P=\pi$) **y** contraste con simulación Monte Carlo para confirmar convergencia.
3. **Salidas estandarizadas:** Todas las figuras y tablas requeridas están exportadas en `results/figures/` y `results/tables/`.

---

## 4. Contratos Técnicos Obligatorios (Fases 3 y 4)

### 4.1 Estándar de Código Python (`src/`)
Para cumplir la Sección VIII (*Requisitos mínimos del código*) y facilitar la defensa oral (Sección XIII):
- **Modularidad clara:** Separar responsabilidades en archivos dedicados dentro de `src/`:
  - `config.py` / `model.py`: definición de parámetros, supuestos, validaciones y estructuras matemáticas.
  - `simulation.py` / `analytics.py`: motores de simulación Monte Carlo y cálculo exacto.
  - `plotting.py`: generación de figuras con estilo editorial IEEE.
  - `main.py` (o `run_experiments.py`): orquestador único que reproduce todas las tablas y figuras de la carpeta desde cero.
- **Legibilidad y trazabilidad:** Nombres de variables descriptivos en español o inglés técnico consistente, *docstrings* concisos por función y comentarios sobre el *porqué* matemático (no ruido trivial), de modo que cualquier integrante del grupo pueda explicar cada bloque en la defensa.
- **Instrucciones de ejecución:** Cada carpeta (`Random_Walks/` y `Cadenas_Markov/`) deberá documentar en Fase 3 el comando exacto para reproducir sus resultados desde `python3`.

### 4.2 Contrato de Figuras y Tablas para IEEE (`results/`)
Las gráficas generadas en Fase 3 deben diseñarse directamente para papel académico **IEEE doble columna**:
- **Dimensiones recomendadas:** Ancho de 1 columna (`3.45 in` / `8.8 cm`) o ancho completo de 2 columnas (`7.16 in` / `18.2 cm`).
- **Tipografía y legibilidad:** Tamaño de texto equivalente a `8–10 pt` en el documento final; etiquetas con unidades, leyendas limpias, grillas sutiles y paletas distinguibles también en escala de grises.
- **Formatos de exportación:** Guardar cada figura en `.pdf` (vectorial, preferido por LaTeX/Tectonic) y `.png` (`300 DPI` para inspección rápida).
- **Tablas numéricas:** Exportar resultados exactos en `.csv` o `.json` dentro de `results/tables/` para evitar transcripción manual propensa a errores en el `.tex`.

### 4.3 Contrato de Redacción y Compilación Local (`Paper_IEEE/`)
- **Compilador obligatorio:** Local mediante `tectonic` (prohibido depender de Overleaf o servicios externos).
- **Formato:** `IEEEtran` (`\documentclass[conference]{IEEEtran}` o configuración IEEE estándar en doble columna), idioma español académico.
- **Extensión estricta:** **3 a 4 páginas** totales (máximo absoluto 4 páginas según Sección X.A y Resumen final del PDF).
- **Secciones obligatorias:**
  1. Título, autores (3–4 integrantes), asignatura y afiliación (USFQ).
  2. Resumen (**6 a 10 líneas**).
  3. Introducción.
  4. Metodología (subsección clara para Random Walk y subsección clara para Cadena de Markov).
  5. Resultados y discusión.
  6. Conclusiones (**3 a 5 conclusiones concretas**).
  7. Referencias.

---

## 5. Política de Integridad Académica y Defensa Oral

De acuerdo con la Sección XIII del enunciado:
- La IA y los agentes actúan como soporte de diseño, investigación, depuración y redacción técnica, pero **todo resultado, ecuación y bloque de código debe ser comprensible y defendible por todos los integrantes del grupo** en la exposición oral de 20 minutos.
- En consecuencia, todo agente debe priorizar modelos claros, bien justificados y elegantes por encima de complejidad innecesaria o cajas negras difíciles de explicar (Sección XIV: *"Un proyecto sencillo pero bien modelado, bien implementado y bien explicado será mejor evaluado que un proyecto excesivamente ambicioso pero confuso o incompleto"*).
