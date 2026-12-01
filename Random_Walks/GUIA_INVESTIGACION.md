# Guía de Investigación — Módulo `Random_Walks/` (Economía del Comportamiento)

**Rol asignado:** Agente RW (`Random_Walks/`)  
**Temática:** Economía del Comportamiento y Toma de Decisiones Secuenciales  
**Fase destino:** Despliegue de Investigación (Fase 2) — *Sin generar código ni archivos `.tex` todavía.*

---

## 1. Objetivo del Despliegue de Investigación

Diseñar, fundamentar teóricamente y parametrizar un modelo basado en **Caminatas Aleatorias (*Random Walks*)** que represente un fenómeno realista de **Economía del Comportamiento**, cumpliendo integralmente los criterios de rigor y anti-trivialidad del curso (Secciones IV.A y VII del enunciado).

> **Regla de aislamiento:** Todos los apuntes, fuentes, tablas de calibración y formulaciones deben guardarse únicamente dentro de `Random_Walks/research/` y `Random_Walks/data/`.

---

## 2. Checklist de Requisitos Obligatorios (Sección IV.A del PDF)

Antes de cerrar la investigación (Gate 2 → 3 en `AGENTS.md`), el modelo propuesto debe especificar de forma explícita:

1. **Descripción clara del fenómeno conductual:** Contexto real, agente decisor, sesgo cognitivo involucrado y relevancia práctica.
2. **Definición matemática completa del Random Walk:**
   - Regla de evolución discreta: $X_{t+1} = X_t + \xi_{t+1}$ (o variante con barreras/pasos asimétricos).
   - Distribución y probabilidades de cada incremento $\xi_t$.
   - Condición inicial $X_0$ (y su interpretación conductual, p. ej., *efecto anclaje* o saldo emocional/presupuestario inicial).
   - Horizonte temporal $T$ y/o barreras absorbentes/reflectantes.
3. **Diseño computacional para Fase 3:** Protocolo para simular **al menos `10,000` trayectorias independientes** por escenario con semilla fija.
4. **Al menos 2–3 preguntas cuantitativas concretas:**
   - Probabilidad de alcanzar un umbral o barrera crítica ($\mathbb{P}(\text{evento})$).
   - Tiempo esperado de llegada o decisión ($\mathbb{E}[\tau]$) y su dispersión.
   - Comportamiento promedio de la trayectoria ($\mathbb{E}[X_t]$) frente a la deriva teórica.
   - Comparación cuantitativa entre escenarios (p. ej., **sin intervención vs. con *nudge* conductual** o sensibilidad paramétrica).

---

## 3. Líneas Candidatas de Investigación (Evaluar y Elegir Una en Fase 2)

El agente investigador debe evaluar las siguientes tres líneas, contrastar literatura y proponer **una línea ganadora** bien acotada y defendible en 20 minutos:

### Línea A (Recomendada por claridad y riqueza analítica): *Acumulación Secuencial de Impulso vs. Autocontrol en Decisiones de Consumo Digital*
- **Base teórica:** Versión discreta de modelos secuenciales de decisión (*Biased Random Walk / Discrete Drift-Diffusion Model*, Ratcliff; Krajbich & Rangel).
- **Fenómeno:** Un consumidor navega sesiones/exposiciones sucesivas a estímulos comerciales (*one-click checkout*, notificaciones, descuentos relámpago). En cada paso $t$, su balance de impulso neto $X_t$ avanza hacia la **compra impulsiva** ($+B$) o retrocede hacia el **autocontrol / abandono del carrito** ($-A$).
- **Sesgos modelables naturalmente:**
  - *Sesgo de anclaje / exposición previa:* desplaza la condición inicial $X_0 \neq 0$.
  - *Sesgo del presente (present bias) y urgencia promocional:* sesga la probabilidad de deriva $p > 0.5$ hacia el consumo inmediato.
  - *Intervención (*nudge*):* fricción deliberativa (confirmación en dos pasos, alerta de presupuesto o enfriamiento de 24h) que reduce $p$ o amplía la barrera $+B$.
- **Preguntas cuantitativas naturales:** Probabilidad de compra impulsiva antes de $T$ pasos, tiempo esperado hasta claudicar frente a resistir, e impacto porcentual de un *nudge* de fricción sobre la tasa de compra impulsiva.

### Línea B: *Cuentas Mentales y Quiebre de Presupuesto Semanal bajo Aversión a las Pérdidas*
- **Base teórica:** Contabilidad mental (*Mental Accounting*, Thaler) y asimetría de valor (*Prospect Theory*, Kahneman & Tversky).
- **Fenómeno:** Evolución de la holgura presupuestaria percibida $X_t$ de un hogar o joven profesional durante el mes cuando enfrenta gastos hormiga y choques imprevistos.
- **Mecánica estocástica:** Caminata con **asimetría de pasos o probabilidades** dependiente del signo de $X_t$ respecto al punto de referencia $X_{\text{ref}} = 0$ (cuando entra en "zona de pérdida" percibida, cambia la propensión a justificar gastos adicionales o "efecto qué más da" / *what-the-hell effect*).
- **Preguntas cuantitativas naturales:** Probabilidad de agotar la cuenta mental antes de fin de mes (día $T=30$), día esperado de quiebre presupuestario y sensibilidad al tamaño del colchón inicial $X_0$.

### Línea C: *Efecto Disposición en Inversionistas Minoristas (Caminata con Deriva Dependiente del Punto de Referencia)*
- **Base teórica:** *Prospect Theory* y *Disposition Effect* (Shefrin & Statman; Odean).
- **Fenómeno:** Trayectoria del valor percibido de una posición minorista respecto al precio de compra $P_{\text{ref}}$, donde el inversionista tolera más riesgo en pérdidas que en ganancias, alterando la varianza/paso de su exposición.
- **Nota de cautela:** Asegurar que no parezca una simple "evolución genérica de precio de activo" (demasiado común), sino centrar el modelo en la **regla conductual del decisor** y sus umbrales psicológicos de realización de ganancias/pérdidas.

---

## 4. Ejes de Búsqueda Bibliográfica y Calibración

En la Fase 2, el agente debe consultar literatura académica verificable y documentar citas exactas (para usarlas luego en la Sección de Referencias del paper IEEE):

1. **Fundamentos de Economía del Comportamiento:**
   - Kahneman, D., & Tversky, A. (1979) — *Prospect Theory* (punto de referencia y aversión a las pérdidas).
   - Thaler, R. H. (1985 / 1999) — *Mental Accounting Matters*.
   - Thaler, R. H., & Sunstein, C. R. (2008) — *Nudge* (arquitectura de decisiones y fricciones positivas).
   - Laibson, D. (1997) — *Golden Eggs and Hyperbolic Discounting* (sesgo del presente / autocontrol).
2. **Modelos Secuenciales (Random Walk / Drift-Diffusion en Economía):**
   - Ratcliff, R., & McKoon, G. (2008) — *The Diffusion Decision Model*.
   - Krajbich, I., & Rangel, A. (2011) — Modelos estocásticos de acumulación de evidencia en elección económica y de consumo.
3. **Calibración empírica plausible:**
   - Buscar tasas reales reportadas en estudios sobre abandono de carrito e-commerce, eficacia cuantitativa de *nudges* financieros (ej. reducción en puntos porcentuales de compras impulsivas o aumento en ahorro/autocontrol) o encuestas de gasto impulsivo para justificar los rangos de $p$, $X_0$, $A$, $B$ y $T$.
   - *Regla de rigor:* Ningún parámetro numérico puede ser "inventado sin explicación". Cada valor debe tener un rango justificado por literatura o análisis de sensibilidad explícito.

---

## 5. Criterio de Verificación Analítica vs. Simulación

Siempre que sea posible según la variante elegida (p. ej., caminata aleatoria simple con sesgo $p$ y barreras absorbentes $-A, +B$), el agente deberá verificar en Fase 2 las **fórmulas cerradas clásicas** (como el problema de la ruina del jugador con deriva $p \neq 0.5$ y tiempo esperado de absorción) para que en Fase 3 sirvan de **benchmark exacto** frente a las `>= 10,000` trayectorias Monte Carlo y sus extensiones no triviales (horizonte finito $T$, pasos asimétricos o deriva variable).

---

## 6. Entregables Esperados de la Fase 2 (`Random_Walks/research/`)

Al ejecutarse el siguiente despliegue, el Agente RW deberá producir **únicamente** documentación técnica en `Random_Walks/research/` (y referencias tabulares en `data/` si aplica):

1. `01_marco_conductual_y_fuentes.md`: Selección justificada de la línea de investigación, revisión bibliográfica con citas completas (formato IEEE) y rangos empíricos para calibración.
2. `02_modelo_matematico_rw.md`: Definición formal de variables, espacio de estados, probabilidades de paso, condición inicial, horizonte/barreras, supuestos explícitos, limitaciones y ecuaciones analíticas de referencia.
3. `03_escenarios_y_preguntas_cuantitativas.md`: Preguntas cuantitativas exactas, matriz de escenarios comparativos (Base vs. *Nudge* vs. Sensibilidad) y lista de figuras/tablas planificadas para Fase 3.

---

## 7. Prohibiciones en esta Guía

- No escribir código Python en `src/` hasta superar el **Gate 2 → 3**.
- No tocar ni referenciar archivos de `Cadenas_Markov/`.
- No redactar secciones del informe `.tex`.
