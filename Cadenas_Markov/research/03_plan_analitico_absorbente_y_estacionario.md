# Plan Analítico Absorbente y Estacionario, Preguntas Cuantitativas y Diseño Experimental

**Módulo:** `Cadenas_Markov/` — Banca Minorista, Dinámica de Ahorro y Riesgo/Liquidez  
**Fase:** Fase 2 (Diseño Analítico y Computacional previo a Código — Cumplimiento de *Gate 2 → 3*)  
**Insumos sincronizados:** `data/tabla_calibracion_transiciones_banca.csv`, `research/01_fuentes_bancarias_y_calibracion.md` y `research/02_espacio_estados_y_matriz_P.md`

---

## 1. Preguntas Cuantitativas Bancarias Centrales (Sección IV.B y VII del PDF)

Antes de implementar el código en `Cadenas_Markov/src/`, se formulan cuatro preguntas cuantitativas directas y relevantes para la gerencia de captaciones y tesorería minorista:

1. **PQ-MC1 (Éxito de Capitalización vs. Deserción Individual — Régimen A):**  
   *¿Cuál es la probabilidad exacta de que un ahorrista nuevo que abre una cuenta transaccional ($E_2$) o de ahorro activo ($E_1$) alcance la conversión a un Depósito a Plazo Fijo ($A_1$) antes de abandonar la institución ($A_2$), y en cuántos puntos porcentuales incrementa esta tasa la incorporación de Ahorro Programado con débito automático?*
2. **PQ-MC2 (Duración del Ciclo de Vida, Permanencia Productiva y Tiempos Condicionales — Régimen A):**  
   *¿Cuántos meses permanece activa una cuenta antes de absorberse ($\mathbf{t} = N\mathbf{1}$), cuántos de esos meses corresponden efectivamente a acumulación patrimonial en $E_1$ frente a inactividad en $E_3$ ($N_{ij}$), y cuánto tarda en madurar un cliente exitoso ($\mathbb{E}[\tau \mid X_\tau = A_1]$) frente a uno que deserta ($\mathbb{E}[\tau \mid X_\tau = A_2]$)?*
3. **PQ-MC3 (Dinámica Transitoria de Cohortes y Equilibrio Estacionario de Cartera — Régimen B):**  
   *¿Cómo evolucionan a $n \in \{1, 3, 6, 12, 24, 36\}$ meses tres cohortes de captación distintas ($\boldsymbol{\pi}^{(n)} = \boldsymbol{\pi}^{(0)} P_{\text{erg}}^n$), a qué velocidad convergen hacia la distribución estacionaria única $\boldsymbol{\pi}^*$ y cuánto crece la base de fondeo estable ($E_1 + A_1$) del banco en estado estacionario bajo Ahorro Programado?*
4. **PQ-MC4 (Resiliencia ante Choques Macroeconómicos de Liquidez — Análisis de Sensibilidad):**  
   *Frente a un deterioro económico que incremente la propensión mensual de retiro de emergencia hacia $E_4$ ($\Delta p_{i,E_4} > 0$), ¿qué tan sensible es la tasa de conversión a DPF ($B_{i,A_1}$) y la cuota estacionaria de fondeo estable ($\pi_{E_1}^* + \pi_{A_1}^*$), y en qué medida el débito automático amortigua la fuga hacia cuentas dormantes y cierres?*

---

## 2. Formulación Matemática y Valores Exactos de Referencia de los 4 Análisis Obligatorios

Todos los resultados numéricos siguientes han sido calculados de forma exacta a partir de `data/tabla_calibracion_transiciones_banca.csv` y servirán como **benchmarks analíticos exactos** frente a la simulación Monte Carlo en Fase 3 (*Gate 3 → 4*).

### 2.1 Análisis 1: Probabilidades de Transición en $n$ Pasos ($P^{(n)} = P^n$)

Por las ecuaciones de Chapman-Kolmogorov, $P^{(m+n)} = P^{(m)} P^{(n)} = P^n$, donde el elemento $(P^n)_{ij} = \mathbb{P}(X_n = j \mid X_0 = i)$.
- En el **Régimen A ($P_{\text{abs}}^n$)**:
  $$P_{\text{abs}}^n = \begin{pmatrix} Q^n & (I_4 + Q + \dots + Q^{n-1})R \\ \mathbf{0} & I_2 \end{pmatrix} = \begin{pmatrix} Q^n & (I_4 - Q^n) N R \\ \mathbf{0} & I_2 \end{pmatrix}$$
  lo cual cuantifica la curva acumulada de graduación a DPF y deserción al cabo de $n$ meses.
- En el **Régimen B ($P_{\text{erg}}^n$)**: las filas convergen geométricamente a $\boldsymbol{\pi}^*$ a razón $O(|\lambda_2|^n)$.

**Tabla de Referencia Exacta — Absorción Acumulada en $n$ Meses (Régimen A):**

| Horizonte $n$ [meses] | Tradicional: $E_1 \to A_1$ | Tradicional: $E_1 \to A_2$ | Tradicional: $E_2 \to A_1$ | Tradicional: $E_2 \to A_2$ | Programado: $E_1 \to A_1$ | Programado: $E_1 \to A_2$ | Programado: $E_2 \to A_1$ | Programado: $E_2 \to A_2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | `0.0450` | `0.0050` | `0.0120` | `0.0180` | `0.0650` | `0.0050` | `0.0230` | `0.0120` |
| **3** | `0.0978` | `0.0441` | `0.0354` | `0.0820` | `0.1584` | `0.0263` | `0.0771` | `0.0498` |
| **6** | `0.1407` | `0.1274` | `0.0668` | `0.1830` | `0.2551` | `0.0659` | `0.1597` | `0.1034` |
| **12** | `0.1908` | `0.2845` | `0.1147` | `0.3493` | `0.3858` | `0.1374` | `0.2950` | `0.1856` |
| **24** | `0.2478` | `0.4852` | `0.1727` | `0.5547` | `0.5369` | `0.2268` | `0.4591` | `0.2834` |
| **36** | `0.2767` | `0.5875` | `0.2022` | `0.6592` | `0.6116` | `0.2713` | `0.5406` | `0.3318` |
| **$\infty$ ($B=NR$)** | **`0.3065`** | **`0.6935`** | **`0.2327`** | **`0.7673`** | **`0.6850`** | **`0.3150`** | **`0.6205`** | **`0.3795`** |

---

### 2.2 Análisis 2: Evolución de Distribuciones Iniciales ($\boldsymbol{\pi}^{(n)} = \boldsymbol{\pi}^{(0)} P_{\text{erg}}^n$)

Se evaluarán tres perfiles realistas de entrada de cartera $\boldsymbol{\pi}^{(0)}$ sobre $[E_1, E_2, E_3, E_4, A_1, A_2]$:
1. **Cohorte Transaccional Pura ($\boldsymbol{\pi}_{\text{trans}}^{(0)} = \mathbf{e}_2 = [0, 1, 0, 0, 0, 0]$):** Apertura masiva de cuentas básicas de ahorro/nómina sin compromiso inicial.
2. **Cohorte Campaña de Ahorro Activo ($\boldsymbol{\pi}_{\text{act}}^{(0)} = \mathbf{e}_1 = [1, 0, 0, 0, 0, 0]$):** Clientes captados con primer depósito de ahorro meta.
3. **Cartera Operativa Mixta ($\boldsymbol{\pi}_{\text{mix}}^{(0)} = [0.15, 0.50, 0.25, 0.10, 0.00, 0.00]$):** Cartera minorista preexistente a la vista antes de desplegar la campaña de conversión a DPF.

**Evolución Exacta de la Cartera Mixta $\boldsymbol{\pi}_{\text{mix}}^{(n)}$ en el Régimen B:**

| Mes $n$ | Escenario | $\pi_{E_1}^{(n)}$ | $\pi_{E_2}^{(n)}$ | $\pi_{E_3}^{(n)}$ | $\pi_{E_4}^{(n)}$ | $\pi_{A_1}^{(n)}$ (DPF) | $\pi_{A_2}^{(n)}$ (Rotación) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | Inicial común | `0.1500` | `0.5000` | `0.2500` | `0.1000` | `0.0000` | `0.0000` |
| **3** | Tradicional | `0.1404` | `0.3793` | `0.2778` | `0.1177` | `0.0331` | `0.0517` |
| **3** | Ahorro Programado | `0.3014` | `0.3398` | `0.1685` | `0.0899` | `0.0704` | `0.0300` |
| **12** | Tradicional | `0.1359` | `0.3584` | `0.2692` | `0.1102` | `0.0750` | `0.0513` |
| **12** | Ahorro Programado | `0.3214` | `0.2656` | `0.1116` | `0.0744` | `0.2052` | `0.0219` |
| **24** | Tradicional | `0.1354` | `0.3536` | `0.2634` | `0.1086` | `0.0888` | `0.0503` |
| **24** | Ahorro Programado | `0.3081` | `0.2476` | `0.1012` | `0.0696` | `0.2532` | `0.0202` |
| **$\infty$** | **Tradicional ($\boldsymbol{\pi}_{\text{trad}}^*$)** | **`0.1352`** | **`0.3524`** | **`0.2620`** | **`0.1082`** | **`0.0921`** | **`0.0501`** |
| **$\infty$** | **Programado ($\boldsymbol{\pi}_{\text{prog}}^*$)** | **`0.3048`** | **`0.2435`** | **`0.0989`** | **`0.0685`** | **`0.2645`** | **`0.0198`** |

---

### 2.3 Análisis 3: Distribución Estacionaria Única ($\boldsymbol{\pi}^* P_{\text{erg}} = \boldsymbol{\pi}^*$), Tiempos de Retorno y Mezcla

El vector estacionario único $\boldsymbol{\pi}^*$ se resuelve de forma exacta mediante el sistema lineal aumentado $(P_{\text{erg}}^\top - I_6)$ sustituyendo la última ecuación por la condición de normalización $\sum_{i=1}^6 \pi_i^* = 1$ (o mediante factorización QR / mínimos cuadrados):

1. **Tiempos medios de recurrencia (Kac):** $m_{ii} = \mathbb{E}[T_i^+ \mid X_0 = i] = 1 / \pi_i^*$.
   - *Tradicional:* $m_{E_1,E_1} = 7.39$ meses; $m_{A_1,A_1} = 10.86$ meses; $m_{E_3,E_3} = 3.82$ meses (alta recurrencia en dormancia).
   - *Ahorro Programado:* $m_{E_1,E_1} = 3.28$ meses; $m_{A_1,A_1} = 3.78$ meses; $m_{E_3,E_3} = 10.11$ meses; $m_{A_2,A_2} = 50.38$ meses (baja rotación por cierre).
2. **Velocidad espectral de convergencia y distancia en variación total:**
   $$\|\boldsymbol{\pi}^{(n)} - \boldsymbol{\pi}^*\|_{\text{TV}} = \frac{1}{2}\sum_{j=1}^6 |\pi_j^{(n)} - \pi_j^*| \le C |\lambda_2|^n$$
   - *Tradicional:* $|\lambda_2| = 0.873100$, brecha espectral $\gamma = 1 - |\lambda_2| = 0.126900$, tiempo característico de relajación $\tau_{\text{rel}} = -1/\ln|\lambda_2| \approx 7.37$ meses (a los 24 meses el error TV cae por debajo de $0.005$).
   - *Ahorro Programado:* $|\lambda_2| = 0.870298$, brecha espectral $\gamma = 0.129702$, $\tau_{\text{rel}} \approx 7.20$ meses.
3. **Impacto estructural sobre tesorería bancaria:** El bloque de **fondeo patrimonial estable ($E_1 + A_1$)** se expande de **22.74%** en banca tradicional a **56.92%** bajo ahorro programado (**+34.18 pp**, multiplicador de **2.50x**), mientras la fracción improductiva o en rotación de baja ($E_3 + A_2$) desciende de **31.20%** a **11.88%** (**-19.32 pp**).

---

### 2.4 Análisis 4: Análisis Absorbente Completo en el Régimen A ($N$, $\mathbf{t}$, $\mathbf{t}_{\text{var}}$, $B$ y Tiempos Condicionales)

A partir de $Q \in \mathbb{R}^{4 \times 4}$ y $R \in \mathbb{R}^{4 \times 2}$ se calculan las cinco métricas canónicas:

1. **Matriz Fundamental:** $N = (I_4 - Q)^{-1}$, donde $N_{ij}$ es el número esperado de meses que una cuenta abierta en $i$ pasa en el estado transitorio $j$ antes de absorberse:
   $$N_{\text{trad}} = \begin{pmatrix}
   4.7198 & 6.6143 & 5.1141 & 2.2754 \\
   2.5426 & 8.5074 & 5.6849 & 2.3911 \\
   2.0134 & 5.7015 & 7.5919 & 1.9861 \\
   2.2559 & 6.3688 & 5.5796 & 3.4709
   \end{pmatrix}, \qquad
   N_{\text{prog}} = \begin{pmatrix}
   8.4407 & 4.9591 & 2.1114 & 1.5129 \\
   6.4751 & 7.5025 & 2.6259 & 1.7457 \\
   5.5839 & 5.4594 & 4.8588 & 1.5727 \\
   6.1502 & 5.7708 & 2.7240 & 2.9299
   \end{pmatrix}$$
   *Hallazgo clave:* Partiendo de una cuenta transaccional típica ($E_2$), el tiempo efectivo ahorrando de forma activa ($N_{21}$) aumenta de **2.54 meses** a **6.48 meses** (+155%), mientras el tiempo estancado en dormancia ($N_{23}$) cae de **5.68 meses** a **2.63 meses** (-54%).
2. **Tiempo esperado hasta absorción y varianza (Teorema 3.3.5 de Kemeny & Snell):**
   $$\mathbf{t} = N \mathbf{1}_4, \qquad \mathbf{t}_{\text{var}} = (2N - I_4)\mathbf{t} - (\mathbf{t} \odot \mathbf{t}), \qquad \operatorname{SD}(\tau) = \sqrt{\mathbf{t}_{\text{var}}}$$
3. **Probabilidades de absorción:** $B = N R \in \mathbb{R}^{4 \times 2}$, donde $B_{i,A_1} + B_{i,A_2} = 1$.
4. **Tiempos esperados condicionales según el destino de absorción (Transformada $h$ de Doob):**  
   Para cada absorbente $a \in \{A_1, A_2\}$, definiendo $D_a = \operatorname{diag}(B_{1,a}, B_{2,a}, B_{3,a}, B_{4,a})$, la submatriz condicionada al evento $\{X_\tau = a\}$ es $Q^{(a)} = D_a^{-1} Q D_a$, cuya matriz fundamental condicionada $N^{(a)} = (I_4 - Q^{(a)})^{-1} = D_a^{-1} N D_a$ entrega el tiempo esperado condicional $\mathbf{t}^{(a)} = N^{(a)} \mathbf{1}_4$:

| Estado Inicial | Escenario | $B_{i,A_1}$ (Éxito DPF) | $B_{i,A_2}$ (Abandono) | $\mathbb{E}[\tau \mid X_0=i]$ [meses] | $\operatorname{SD}(\tau \mid X_0=i)$ [meses] | $\mathbb{E}[\tau \mid A_1]$ [meses] | $\mathbb{E}[\tau \mid A_2]$ [meses] |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$E_1$** | Tradicional | `0.3065` | `0.6935` | `18.7235` | `17.8260` | `14.1675` | `20.7374` |
| **$E_1$** | Ahorro Programado | **`0.6850`** | `0.3150` | `17.0242` | `17.0150` | `15.8181` | `19.6474` |
| **$E_2$** | Tradicional | `0.2327` | `0.7673` | `19.1259` | `17.8003` | `18.2258` | `19.3988` |
| **$E_2$** | Ahorro Programado | **`0.6205`** | `0.3795` | `18.3492` | `17.1432` | `18.4879` | `18.1224` |
| **$E_3$** | Tradicional | `0.1782` | `0.8218` | `17.2930` | `17.6049` | `20.6859` | `16.5574` |
| **$E_3$** | Ahorro Programado | **`0.5304`** | `0.4696` | `17.4748` | `17.1092` | `20.1371` | `14.4679` |
| **$E_4$** | Tradicional | `0.1960` | `0.8040` | `17.6752` | `17.7110` | `19.6277` | `17.1991` |
| **$E_4$** | Ahorro Programado | **`0.5662`** | `0.4338` | `17.5749` | `17.1149` | `19.2473` | `15.3921` |

---

## 3. Diseño de Escenarios Comparativos y Análisis de Sensibilidad / Perturbación

En la Fase 3 (`Cadenas_Markov/src/`) se ejecutarán cuatro experimentos estructurados:

| Código | Escenario | Matriz Empleada | Objetivo Analítico |
| :---: | :--- | :--- | :--- |
| **M1** | **Base — Cuenta de Ahorro Tradicional** | $P_{\text{abs}}^{\text{trad}}$ y $P_{\text{erg}}^{\text{trad}}$ | Caracterizar la alta filtración hacia dormancia ($E_3$) y abandono ($A_2$) bajo ahorro puramente discrecional. |
| **M2** | **Intervención — Ahorro Programado / Débito Automático** | $P_{\text{abs}}^{\text{prog}}$ y $P_{\text{erg}}^{\text{prog}}$ | Cuantificar la ganancia causal en conversión a DPF ($B_{i,A_1}$) y en fondeo estable estacionario ($\pi_{E_1}^* + \pi_{A_1}^*$). |
| **M3** | **Estrés Macroeconómico de Liquidez** | Perturbación $p_{i,E_4}(\delta) = p_{i,E_4} + \delta$ con $\delta \in [0, +0.08]$ compensada en la retención diagonal $p_{ii}$ ($i \in \{E_1,E_2,E_3\}$) | Evaluar la resiliencia de ambos productos frente a un aumento de choques de gasto en hogares (curvas de deterioro de $B_{E_2,A_1}(\delta)$ y $\pi_{E_1+A_1}^*(\delta)$). |
| **M4** | **Sensibilidad a la Intensidad de Adherencia ($\lambda \in [0,1]$)** | Interpolación convexa $P(\lambda) = (1-\lambda)P^{\text{trad}} + \lambda P^{\text{prog}}$ | Determinar a partir de qué grado parcial de adopción efectiva del ahorro programado ($\lambda^*$) la probabilidad de capitalización en DPF supera el 50% ($B_{E_2, A_1}(\lambda) > 0.50$). |

Adicionalmente, usando la matriz fundamental ergódica de Kemeny-Snell / Meyer $Z = (I_6 - P_{\text{erg}} + \mathbf{1}_6 \boldsymbol{\pi}^*)^{-1}$, se verificará la derivada exacta de sensibilidad de primer orden $\frac{\partial \boldsymbol{\pi}^*}{\partial \lambda} = \boldsymbol{\pi}^* (P_{\text{erg}}^{\text{prog}} - P_{\text{erg}}^{\text{trad}}) Z$.

---

## 4. Protocolo de Implementación y Validación Computacional para Fase 3 (*Gate 3 → 4*)

1. **Arquitectura modular en `Cadenas_Markov/src/` (`AGENTS.md` §4.1):**
   - `model.py`: definición de estados, carga/validación de `data/tabla_calibracion_transiciones_banca.csv`, verificación numérica de no negatividad, $\sum_j p_{ij} = 1$ (tolerancia $10^{-12}$), $\rho(Q) < 1$ y positividad de $P_{\text{erg}}^{n_0}$.
   - `analytics.py`: cálculo matricial exacto de $P^n$, $\boldsymbol{\pi}^{(n)}$, $\boldsymbol{\pi}^*$, $Z$, brecha espectral $1-|\lambda_2|$, $N=(I-Q)^{-1}$, $\mathbf{t}$, $\mathbf{t}_{\text{var}}$, $B=NR$, tiempos condicionales Doob-$h$ y barridos de sensibilidad $(\delta, \lambda)$.
   - `simulation.py`: motor Monte Carlo vectorizado con semilla explícita `np.random.default_rng(2026)` simulando **$M = 50{,}000$ trayectorias de cuentas** por estado inicial y cohorte (superando holgadamente el estándar de validación).
   - `plotting.py` y `main.py`: generación reproducible en un solo comando (`python3 Cadenas_Markov/src/main.py`) de todas las tablas CSV/JSON y figuras IEEE.
2. **Criterios de aceptación analítico vs. Monte Carlo:**
   - Error absoluto máximo en probabilidades de absorción: $\|\hat{B}_{\text{MC}} - B_{\text{exact}}\|_\infty < 0.006$ (dentro de $2.5\sigma$ para $M = 50{,}000$).
   - Error relativo en tiempos medios de absorción: $|\hat{t}_{i,\text{MC}} - t_i| / t_i < 1.5\%$.
   - Distancia de variación total entre la distribución empírica ergódica en $n=120$ meses y $\boldsymbol{\pi}^*$: $\|\hat{\boldsymbol{\pi}}_{\text{MC}}^{(120)} - \boldsymbol{\pi}^*\|_{\text{TV}} < 0.008$.

---

## 5. Catálogo de Figuras y Tablas Planificadas para Formato IEEE (`Cadenas_Markov/results/`)

Siguiendo el contrato gráfico IEEE doble columna (`AGENTS.md` §4.2: `3.45 in` para 1 columna o `7.16 in` para 2 columnas, tipografía `8–10 pt`, exportación simultánea `.pdf` vectorial y `.png` a `300 DPI`):

| ID | Archivo Destino | Formato / Ancho IEEE | Contenido Visual y Analítico |
| :---: | :--- | :---: | :--- |
| **Fig. MC-1** | `fig_mc1_absorcion_y_tiempos` | 2 columnas (`7.16 in × 2.75 in`) | **Panel A:** Curvas acumuladas en $n$ pasos de conversión a DPF vs. abandono desde $E_1$ y $E_2$ (Tradicional vs. Programado, exacto + puntos Monte Carlo). **Panel B:** Descomposición apilada de meses esperados $N_{ij}$ en cada estado transitorio antes de absorción. |
| **Fig. MC-2** | `fig_mc2_evolucion_cohortes_ergodica` | 1 columna (`3.45 in × 2.65 in`) | Evolución temporal $\boldsymbol{\pi}_{\text{mix}}^{(n)}$ ($n=0\dots 36$ meses) hacia el equilibrio estacionario $\boldsymbol{\pi}^*$ contrastando ambos productos y la caída exponencial de $\|\boldsymbol{\pi}^{(n)} - \boldsymbol{\pi}^*\|_{\text{TV}}$. |
| **Fig. MC-3** | `fig_mc3_composicion_estacionaria` | 1 columna (`3.45 in × 2.55 in`) | Comparación directa de la distribución estacionaria de cartera $\boldsymbol{\pi}_{\text{trad}}^*$ vs. $\boldsymbol{\pi}_{\text{prog}}^*$ resaltando el salto del bloque patrimonial estable ($E_1 + A_1$: `22.7%` $\to$ `56.9%`). |
| **Fig. MC-4** | `fig_mc4_sensibilidad_choques_y_adopcion` | 2 columnas (`7.16 in × 2.70 in`) | **Panel A:** Deterioro de $B_{E_2,A_1}(\delta)$ ante estrés de liquidez $\delta \in [0, 0.08]$. **Panel B:** Curva no lineal de ganancia en conversión y cartera estable según intensidad de adopción $\lambda \in [0,1]$, marcando el umbral crítico $\lambda^*$. |
| **Tab. MC-1** | `tabla_mc1_metricas_absorbentes.csv` (`.json`) | Tabla de datos | Matriz fundamental $N$, $\mathbf{t}$, $\operatorname{SD}(\tau)$, $B=NR$, tiempos condicionales y errores de validación Monte Carlo. |
| **Tab. MC-2** | `tabla_mc2_evolucion_y_estacionaria.csv` (`.json`) | Tabla de datos | Vectores $\boldsymbol{\pi}^{(n)}$ ($n \in \{1,3,6,12,24,36\}$), $\boldsymbol{\pi}^*$, tiempos de retorno $1/\pi_i^*$, $|\lambda_2|$ y contraste empírico Monte Carlo. |
| **Tab. MC-3** | `tabla_mc3_sensibilidad_estres_adopcion.csv` | Tabla de datos | Resultados numéricos completos de los barridos paramétricos M3 ($\delta$) y M4 ($\lambda$). |
