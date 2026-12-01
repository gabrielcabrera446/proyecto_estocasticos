# Guía de Investigación — Módulo `Cadenas_Markov/` (Banca y Ahorro)

**Rol asignado:** Agente MC (`Cadenas_Markov/`)  
**Temática:** Banca Minorista, Dinámica de Ahorro y Riesgo/Liquidez  
**Fase destino:** Despliegue de Investigación (Fase 2) — *Sin generar código ni archivos `.tex` todavía.*

---

## 1. Objetivo del Despliegue de Investigación

Diseñar, justificar empíricamente y formalizar una aplicación práctica basada en **Cadenas de Markov en Tiempo Discreto (DTMC)** dentro del sector de **Banca y Ahorro**, cumpliendo estrictamente todos los elementos analíticos exigidos en la Sección IV.B y los criterios anti-trivialidad de la Sección VII del enunciado oficial.

> **Regla de aislamiento:** Todos los apuntes, fuentes bancarias, calibraciones y formulaciones matemáticas deben guardarse exclusivamente dentro de `Cadenas_Markov/research/` y `Cadenas_Markov/data/`.

---

## 2. Checklist de Requisitos Obligatorios (Sección IV.B del PDF)

Antes de cerrar la investigación (Gate 2 → 3 en `AGENTS.md`), el modelo debe incluir explícitamente:

1. **Definición explícita de los estados del sistema:** Conjunto finito $S = \{s_1, s_2, \dots, s_k\}$, significado operativo bancario de cada estado y unidad discreta de tiempo (p. ej., ciclos mensuales $t = 0, 1, 2, \dots$).
2. **Construcción de la matriz de transición $P$:** Matriz cuadrada $k \times k$ verificando $p_{ij} \ge 0$ y $\sum_{j=1}^k p_{ij} = 1$ para toda fila $i$.
3. **Justificación razonable y documentada de las probabilidades:** Toda probabilidad de transición debe respaldarse con estadísticas públicas, reportes regulatorios, encuestas financieras o literatura bancaria (prohibido inventar matrices arbitrarias).
4. **Los 4 análisis obligatorios del sistema:**
   - **Probabilidades de transición en $n$ pasos:** Análisis de $P^{(n)} = P^n$ para horizontes relevantes (p. ej., 3, 6, 12 y 24 meses).
   - **Evolución de una distribución inicial:** Trayectoria $\pi^{(n)} = \pi^{(0)} P^n$ comparando distintos perfiles de entrada de clientes.
   - **Distribución estacionaria o límite:** Existencia, unicidad e interpretación práctica de largo plazo ($\pi = \pi P$).
   - **Estados absorbentes:** Identificación, matriz fundamental, tiempos medios de absorción y probabilidades de absorción por estado inicial.
5. **Interpretación práctica bancaria:** Conclusiones accionables sobre retención, capitalización, morosidad o rentabilidad de cartera.

---

## 3. Guía Metodológica Clave: Cómo Articular Estados Absorbentes y Distribución Estacionaria con Rigor

Un error frecuente en proyectos de Cadenas de Markov es mezclar sin aclaración matemática **estados absorbentes** con una **distribución estacionaria no trivial** (en una cadena absorbente pura, $\lim_{n\to\infty} P^n$ colapsa toda la masa probabilística sobre los estados absorbentes y depende de $\pi^{(0)}$).

Para resolver esto de manera impecable y brillante en la defensa oral, el Agente MC debe diseñar en Fase 2 un modelo con **dos regímenes acoplados y explícitos sobre el mismo espacio de estados**:

1. **Régimen A — Ciclo de Vida Individual / Cohorte Cerrada (Cadena Absorbente):**
   - Modela a un cliente o cuenta específica desde su apertura hasta que alcanza un estado terminal (p. ej., *Meta de Capitalización / Plazo Fijo* o *Cierre / Default*).
   - Reordenamiento canónico:
     $$P_{\text{abs}} = \begin{pmatrix} Q & R \\ \mathbf{0} & I_r \end{pmatrix}$$
   - Métricas obligatorias a formular:
     - **Matriz fundamental:** $N = (I - Q)^{-1}$ (número esperado de meses en cada estado transitorio $j$ partiendo de $i$).
     - **Tiempo esperado hasta absorción:** $\mathbf{t} = N \mathbf{1}$ (duración esperada del ciclo de vida del cliente).
     - **Probabilidades de absorción:** $B = N R$ (probabilidad de culminar en éxito financiero vs. deserción/pérdida según el estado inicial).

2. **Régimen B — Cartera Bancaria con Reposición/Reactivación (Cadena Ergódica):**
   - Modela al banco en operación continua: cuando una cuenta se cierra o gradúa a otro producto, la capacidad/cuota de cliente en la cartera se repone mediante **captación de nuevos clientes** o **reactivación comercial** (tasas de reemplazo desde los estados terminales hacia los estados iniciales/transitorios).
   - Verificando **irreducibilidad y aperiodicidad**, esta versión ergódica $P_{\text{erg}}$ posee una **única distribución estacionaria $\pi^*$** ($\pi^* P_{\text{erg}} = \pi^*$, $\sum_i \pi_i^* = 1$) que describe la composición porcentual de equilibrio de la cartera bancaria a largo plazo.
   - Permite comparar escenarios estratégicos (p. ej., **Banca Tradicional vs. Ahorro Programado / Débito Automático**), midiendo tanto el cambio en $B = NR$ (Régimen A) como el desplazamiento de la cartera estacionaria $\pi^*$ (Régimen B).

---

## 4. Líneas Candidatas de Investigación (Evaluar y Elegir Una en Fase 2)

El Agente MC evaluará la disponibilidad de datos reales para elegir **una línea principal** en Fase 2:

### Línea A (Recomendada por conexión directa con ahorro y datos locales): *Dinámica del Ahorrista Minorista y Efecto del Ahorro Programado*
- **Estados transitorios propuestos (ejemplo base a refinar):**
  1. $E_1$: *Ahorro Activo/Recurrente* (abono neto mensual positivo y consistente).
  2. $E_2$: *Ahorro Esporádico / Cuenta Transaccional* (saldo positivo bajo, sin aporte regular).
  3. $E_3$: *Saldo Estancado / Dormante* (sin movimientos de ahorro, riesgo de inactividad).
  4. $E_4$: *Desahorro por Choque de Liquidez* (retiro significativo del colchón acumulado).
- **Estados absorbentes (Régimen A):**
  - $A_1$: *Meta de Capitalización / Conversión a Depósito a Plazo Fijo (DPF)* (éxito de retención y maduración del ahorro).
  - $A_2$: *Cierre de Cuenta / Abandono Definitivo* (deserción o inactividad terminal).
- **Atractivo:** Permite contrastar dos matrices $P$ con respaldo empírico: **Cuenta Tradicional** vs. **Cuenta con Ahorro Programado / Redondeo Automático** (evaluando reducción de deserción y aceleración hacia DPF).

### Línea B: *Colchón de Ahorro Preventivo y Migración de Riesgo Crediticio*
- **Fenómeno:** Cómo el nivel de liquidez/ahorro de un cliente minorista modula la transición mensual entre *Al Día con Colchón de Ahorro*, *Al Día sin Colchón*, *Mora Temprana (1–30 días)*, *Mora Media (31–60 días)* y absorbentes *Cancelación/Saneamiento* vs. *Cartera Castigada (>90 días / Default)*.
- **Atractivo:** Conecta directamente con matrices de migración de cartera reales publicadas por reguladores bancarios y literatura clásica de riesgo de crédito.

### Línea C: *Escalera de Inclusión y Graduación Financiera en Cooperativas / Microfinanzas*
- **Fenómeno:** Evolución de socios nuevos desde *Cuenta Básica de Apertura* → *Ahorro Sistemático* → *Acceso a Microcrédito + Ahorro* frente a *Atraso* y estados absorbentes de *Socio Consolidado* vs. *Retiro del Sistema*.

---

## 5. Fuentes Empíricas Sugeridas para Calibrar y Justificar $P$

En la Fase 2, el agente debe buscar cifras concretas y trazables (documentadas en `Cadenas_Markov/data/` y citadas en formato IEEE):

1. **Contexto Ecuador / Regional (prioritario por pertenencia USFQ):**
   - **Superintendencia de Bancos del Ecuador (SB):** Boletines estadísticos de captaciones a la vista vs. depósitos a plazo, tasas de inmovilización/abandono y estadísticas de morosidad por segmento.
   - **Superintendencia de Economía Popular y Solidaria (SEPS):** Indicadores de ahorro y cartera en cooperativas de ahorro y crédito.
   - **Banco Central del Ecuador (BCE) / CAF / ENIGHUR:** Encuestas de capacidades financieras (porcentaje de población con ahorro formal activo vs. retiro ante emergencias).
2. **Benchmarks Internacionales:**
   - **Banco Mundial — Global Findex Database:** Indicadores de tenencia de cuenta, cuentas inactivas (*dormant accounts*), ahorro formal y resiliencia ante emergencias.
   - **Literatura académica de Markov en banca y microahorro:**
     - Cyert, R. M., Davidson, H. J., & Thompson, G. L. (1962) — *Estimation of the Allowance for Doubtful Accounts by Markov Chains* (clásico fundacional en banca/cuentas).
     - Jarrow, R. A., Lando, D., & Turnbull, S. M. (1997) — Matrices de transición de estados financieros/crediticios en tiempo discreto.
     - Karlan, D., Ratan, A. L., & Zinman, J. (2014) — *Savings by and for the Poor: A Research Review* y estudios sobre *commitment savings* (ahorro programado) para calibrar el cambio en probabilidades de retención y cumplimiento de metas.

> **Regla de calibración:** Si una transición exacta no aparece publicada de forma directa como tasa mensual, documentar explícitamente el cálculo de conversión (p. ej., paso de tasa anual a probabilidad mensual $p_{\text{mes}} = 1 - (1 - p_{\text{anual}})^{1/12}$) y someterla a análisis de sensibilidad.

---

## 6. Entregables Esperados de la Fase 2 (`Cadenas_Markov/research/`)

Al ejecutarse el siguiente despliegue, el Agente MC deberá producir **únicamente** documentación técnica en `Cadenas_Markov/research/` (y tablas de referencia en `data/`):

1. `01_fuentes_bancarias_y_calibracion.md`: Selección de la línea ganadora, fuentes empíricas verificadas (con URLs/citas IEEE) y tabla de calibración de probabilidades paso a paso.
2. `02_espacio_estados_y_matriz_P.md`: Definición formal de estados, unidad temporal, matriz absorbente $P_{\text{abs}}$, matriz ergódica con reposición $P_{\text{erg}}$, matriz de escenario alternativo (p. ej., ahorro programado), supuestos de propiedad markoviana y limitaciones.
3. `03_plan_analitico_absorbente_y_estacionario.md`: Preguntas cuantitativas exactas, formulación de los 4 análisis ($P^n$, $\pi^{(n)}$, $\pi^*$, $N$ y $B$) y lista de figuras/tablas planificadas para Fase 3.

---

## 7. Prohibiciones en esta Guía

- No escribir código Python en `src/` hasta superar el **Gate 2 → 3**.
- No tocar ni referenciar archivos de `Random_Walks/`.
- No redactar secciones del informe `.tex`.
