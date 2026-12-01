# 03 — Preguntas Cuantitativas, Matriz de Escenarios y Protocolo Experimental (Fase 3)

**Módulo:** `Random_Walks/` (Aislado — Compuerta Gate 2 → 3)  
**Documentos sincronizados:** [`02_modelo_matematico_rw.md`](./02_modelo_matematico_rw.md) y [`benchmarks_empiricos_rw.csv`](../data/benchmarks_empiricos_rw.csv)  
**Propósito:** Definir antes de escribir una sola línea de código en `Random_Walks/src/` las preguntas de investigación, la parametrización exacta de los escenarios, los valores teóricos de referencia verificados numéricamente y el contrato de simulación Monte Carlo y visualización IEEE.

---

## 1. Preguntas Cuantitativas Centrales de Investigación

Para satisfacer la Sección IV.A y el criterio anti-trivialidad (Sección VII) del Proyecto Integrador USFQ, la simulación y el análisis exacto responderán cuatro preguntas cuantitativas concretas:

1. **PQ1 — Descomposición exacta de compra impulsiva vs. abandono de carrito en horizonte finito ($T = 60$):**  
   *¿Cuál es la probabilidad exacta de que un consumidor ejecute una compra impulsiva $P_{+B}(T) = \mathbb{P}(\tau \le T, X_\tau = +B)$ frente a ejercer autocontrol activo $P_{-A}(T) = \mathbb{P}(\tau \le T, X_\tau = -A)$ o enfriar la sesión sin compra $P_{\text{inc}}(T) = \mathbb{P}(\tau > T)$ durante una sesión estándar de $T = 60$ micro-interacciones ($3.0\text{ min}$), y en cuánto difiere dicha tasa respecto de la predicción ingenua en horizonte infinito ($T \to \infty$)?*

2. **PQ2 — Asimetría de tiempos condicionales de decisión y velocidad de claudicación ($\mathbb{E}[\tau \mid X_\tau = +B]$ vs. $\mathbb{E}[\tau \mid X_\tau = -A]$):**  
   *¿Cuántos pasos discretos (y segundos efectivos) tarda en promedio un consumidor en claudicar ante la compra impulsiva en comparación con el tiempo requerido para abandonar conscientemente el carrito, tanto condicionado a decidir dentro de la sesión ($\tau \le T$) como en régimen no truncado, y cómo se rompe la simetría temporal de Stern-Samuels bajo anclaje promocional ($X_0 = +3$) o bajo un umbral de fricción asimétrico ($B = 12 \neq A = 10$)?*

3. **PQ3 — Eficacia cuantitativa y atribución causal de un *nudge* de fricción deliberativa frente a patrones oscuros de presión comercial:**  
   *¿En cuántos puntos porcentuales (y porcentaje relativo) disminuye la tasa de compra impulsiva $P_{+B}(T)$ al introducir un nudge combinado de confirmación en dos pasos ($+B: 10 \to 12$), alerta de presupuesto ($p: 0.43 \to 0.40$, $q: 0.37 \to 0.38$) y pausa reflexiva ($r: 0.20 \to 0.22$) respecto del escenario base y del escenario de urgencia + anclaje, y qué proporción de esa reducción proviene de la atenuación de deriva frente a la expansión de barrera?*

4. **PQ4 — Divergencia no lineal de la trayectoria promedio detenida $\mathbb{E}[X_{t \wedge \tau}]$ y sensibilidad paramétrica:**  
   *¿Cómo evoluciona el impulso medio detenido $\mathbb{E}[X_{t \wedge \tau}]$ paso a paso frente a la deriva lineal sin barreras $X_0 + (p - q)t$, y cuáles son las elasticidades/sensibilidades marginales de $P_{+B}(T)$ ante variaciones sistemáticas en la propensión al impulso $p$, el anclaje inicial $X_0$, el umbral de pago $+B$ y la duración máxima de sesión $T$?*

---

## 2. Matriz de Escenarios Comparativos Sincronizados

Todos los valores numéricos coinciden al 100% con los rangos empíricos calibrados en [`Random_Walks/data/benchmarks_empiricos_rw.csv`](../data/benchmarks_empiricos_rw.csv) ($\Delta t = 3.0\text{ s/paso}$):

| Código | Escenario Conductual | $A$ ($-A$) | $B$ ($+B$) | $X_0$ | $p$ ($+1$) | $q$ ($-1$) | $r$ ($0$) | $\mu = p - q$ | $\sigma_\xi^2$ | $T$ (pasos) | Interpretación Económico-Conductual |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **E1** | **Base (E-Commerce Estándar)** | $10$ | $10$ | $0$ | $0.43$ | $0.37$ | $0.20$ | $+0.06$ | $0.7964$ | $60$ | Carrito estándar sin anclaje previo; sesgo del presente moderado por pago digital fluido (benchmark global ~70.9% no-compra). |
| **E2** | **Alta Presión Comercial (Anclaje + Urgencia)** | $10$ | $10$ | $+3$ | $0.46$ | $0.34$ | $0.20$ | $+0.12$ | $0.7856$ | $60$ | Precio tachado/notificación previa desplaza $X_0 = +3$ ($30\%$ de $+B$) y avisos de escasez/reloj duplican la deriva neta ($\mu = +0.12$). |
| **E3** | **Intervención *Nudge* (Fricción Deliberativa)** | $10$ | $12$ | $0$ | $0.40$ | $0.38$ | $0.22$ | $+0.02$ | $0.7796$ | $60$ | Confirmación de compra en 2 pasos ($+B=12$), alerta de presupuesto en vivo ($\mu=+0.02$) y micro-pausa de enfriamiento ($r=0.22$). |
| **E3a** | *Ablación A: Solo Alerta + Pausa (Deriva)* | $10$ | $10$ | $0$ | $0.40$ | $0.38$ | $0.22$ | $+0.02$ | $0.7796$ | $60$ | Aísla el efecto conductual de reducir la deriva y aumentar la pausa manteniendo el checkout de un clic ($+B=10$). |
| **E3b** | *Ablación B: Solo Checkout en 2 Pasos (Umbral)* | $10$ | $12$ | $0$ | $0.43$ | $0.37$ | $0.20$ | $+0.06$ | $0.7964$ | $60$ | Aísla el efecto arquitectónico de ampliar el umbral superior $+B: 10 \to 12$ sin modificar las probabilidades $(p,q,r)$ base. |
| **E4** | **Sensibilidad Paramétrica Multifactorial** | $10$ | $\{8..16\}$ | $\{-3..+5\}$ | $[0.34, 0.52]$ | $0.80 - p$ | $\{0.00..0.30\}$ | $[-0.12, +0.24]$ | Var. | $\{30..180\}$ | Barrido en malla fina (manteniendo $p+q+r=1$) para identificar puntos de inflexión, regímenes de dominancia y robustez del *nudge*. |

### Especificación Exacta de las Mallas del Escenario E4 (Fase 3)
- **E4.1 (Malla $p \times B$):** $p \in \{0.34, 0.36, 0.38, 0.40, 0.42, 0.43, 0.44, 0.46, 0.48, 0.50, 0.52\}$ con $r = 0.20$ fijo ($q = 0.80 - p$), cruzado con $B \in \{8, 10, 12, 14, 16\}$ ($A = 10, X_0 = 0, T = 60$).
- **E4.2 (Malla de Anclaje $X_0$):** $X_0 \in \{-3, -2, -1, 0, +1, +2, +3, +4, +5\}$ comparando la curva de vulnerabilidad bajo **E1** ($B=10, \mu=+0.06$) frente a **E3** ($B=12, \mu=+0.02$).
- **E4.3 (Malla de Horizonte $T$ e Inercia $r$):** $T \in \{30, 45, 60, 90, 120, 180\}$ pasos ($1.5\text{ a }9.0\text{ min}$) y $r \in \{0.00, 0.10, 0.20, 0.30\}$ preservando constante $p^* = p/(p+q) = 0.5375$ para verificar empíricamente la invarianza asintótica frente al frenado en tiempo finito.

---

## 3. Tabla de Resultados Analíticos Exactos Verificados (Referencia Gate 2 → 3)

Los siguientes valores han sido calculados de forma exacta mediante las ecuaciones cerradas y potencias de la matriz tridiagonal de Toeplitz $Q_{\text{RW}}^{60}$ derivadas en [`02_modelo_matematico_rw.md`](./02_modelo_matematico_rw.md), y contrastados contra un chequeo preliminar Monte Carlo ($N = 20{,}000$, semilla `2026`):

| Métrica Matemática / Conductual | Símbolo | E1: Base | E2: Urgencia + Anclaje | E3: *Nudge* Fricción | E3a: Solo Deriva | E3b: Solo Umbral |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Probabilidad efectiva condicional ($\xi_t \neq 0$) | $p^* = p/(p+q)$ | `0.5375` | `0.5750` | `0.5128` | `0.5128` | `0.5375` |
| Razón de momios autocontrol / impulso | $\rho = q/p$ | `0.8605` | `0.7391` | `0.9500` | `0.9500` | `0.8605` |
| Autovalor dominante de $Q_{\text{RW}}$ | $\lambda_1$ | `0.9879` | `0.9812` | `0.9918` | `0.9901` | `0.9896` |
| **Prob. compra impulsiva en horizonte $T=60$** | $P_{+B}(60)$ | **`0.2910`** (`0.291049`) | **`0.6805`** (`0.680467`) | **`0.1075`** (`0.107514`) | `0.1854` | `0.1873` |
| **Prob. autocontrol activo en horizonte $T=60$** | $P_{-A}(60)$ | **`0.0648`** (`0.064759`) | **`0.0057`** (`0.005694`) | **`0.1110`** (`0.111009`) | `0.1110` | `0.0648` |
| **Prob. sesión inconclusa / enfriada ($\tau > 60$)** | $P_{\text{inc}}(60)$ | **`0.6442`** (`0.644192`) | **`0.3138`** (`0.313839`) | **`0.7815`** (`0.781476`) | `0.7036` | `0.7479` |
| **Verificación de conservación en $T=60$** | $\sum P_i(60)$ | **`1.0000`** (`1.000000`) | **`1.0000`** (`1.000000`) | **`1.0000`** (`1.000000`) | **`1.0000`** | **`1.0000`** |
| Tasa total de no-compra / abandono de carrito | $1 - P_{+B}(60)$ | **`0.7090`** | **`0.3195`** | **`0.8925`** | `0.8146` | `0.8127` |
| Chequeo preliminar Monte Carlo $P_{+B}(60)$ ($N=20\text{k}$) | $\widehat{P}_{+B}^{\text{MC}}(60)$ | `0.2948` | `0.6836` | `0.1099` | `0.1883` | `0.1924` |
| Prob. asintótica de compra ($T \to \infty$) | $u_{X_0}$ | `0.8180` | `0.9827` | `0.5932` | `0.6255` | `0.8071` |
| Prob. asintótica de autocontrol ($T \to \infty$) | $v_{X_0}$ | `0.1820` | `0.0173` | `0.4068` | `0.3745` | `0.1929` |
| Tiempo esperado incondicional ($T \to \infty$) [pasos] | $\mathbb{E}[\tau \mid X_0]$ | `106.00` (`318.0 s`) | `55.45` (`166.3 s`) | `152.49` (`457.5 s`) | `125.49` | `129.26` |
| Desviación estándar de $\tau$ ($T \to \infty$) [pasos] | $\operatorname{SD}(\tau \mid X_0)$ | `83.11` | `48.32` | `122.85` | `101.67` | `97.90` |
| Tiempo condicional compra ($T \to \infty$) [pasos] | $\mathbb{E}[\tau \mid X_\tau = +B]$ | `106.00` | `54.78` | `160.06` | `125.49` | `132.51` |
| Tiempo condicional autocontrol ($T \to \infty$) [pasos] | $\mathbb{E}[\tau \mid X_\tau = -A]$ | `106.00` | `93.14` | `141.45` | `125.49` | `115.68` |
| Tiempo medio de compra dentro de sesión ($\tau \le 60$) | $\mathbb{E}[\tau \mid \tau \le 60, +B]$ | `38.95` (`116.8 s`) | `30.31` (`90.9 s`) | `43.06` (`129.2 s`) | `39.50` | `42.58` |
| Tiempo medio de autocontrol dentro de sesión ($\tau \le 60$) | $\mathbb{E}[\tau \mid \tau \le 60, -A]$ | `38.95` (`116.8 s`) | `43.32` (`130.0 s`) | `39.51` (`118.5 s`) | `39.50` | `38.95` |
| Duración media efectiva de sesión truncada [pasos] | $\mathbb{E}[\tau \wedge 60]$ | `52.51` (`157.5 s`) | `39.70` (`119.1 s`) | `55.90` (`167.7 s`) | `53.93` | `55.37` |
| Posición media detenida al cierre ($\mathbb{E}[X_{60 \wedge \tau}]$) | $\mathbb{E}[\widetilde{X}_{60}]$ | `+3.1506` | `+7.7645` | `+1.1181` | `+1.0785` | `+3.3224` |
| Deriva teórica libre sin barreras en $T=60$ | $X_0 + \mu T$ | `+3.6000` | `+10.2000` | `+1.2000` | `+1.2000` | `+3.6000` |

### Hallazgos Analíticos Clave para Guiar la Fase 3
1. **Relevancia crítica del horizonte finito $T = 60$:** En el Escenario Base (E1), un modelo ingenuo sin horizonte finito predeciría $81.80\%$ de compras impulsivas ($u_0 = 0.8180$), porque cualquier deriva positiva $\mu = +0.06 > 0$ termina dominando en tiempo infinito ($\mathbb{E}[\tau] = 106\text{ pasos}$). Al imponer el límite realista de sesión $T = 60\text{ pasos}$ ($3\text{ min}$), la conversión cae exactamente a **`29.10%`** y la no-compra total es **`70.90%`** (`6.48%` rechazo activo + `64.42%` enfriamiento de sesión), reproduciendo con precisión el benchmark empírico global del Baymard Institute (`70.22%`).
2. **Sinergia multiplicativa de los *dark patterns* (E2):** Combinar un anclaje inicial del $30\%$ ($X_0 = +3$) con urgencia promocional ($\mu = +0.12$) eleva la conversión impulsiva de `29.10%` a **`68.05%`** ($\times 2.34$, $+38.94\text{ pp}$), acorta el tiempo medio de compra intrasesión de `116.8 s` a **`90.9 s`** y prácticamente anula el autocontrol consciente (`0.57%`).
3. **Eficacia y descomposición del *nudge* deliberativo (E3 vs. E3a/E3b):** El *nudge* completo (E3) reduce la compra impulsiva de `29.10%` a **`10.75%`** (**$-18.35\text{ pp}$**, equivalente a una **reducción relativa del $63.06\%$**), logrando además que en $T=60$ el abandono consciente (`11.10%`) supere en probabilidad a la compra impulsiva (`10.75%`). Las ablaciones E3a (`18.54%`, $-10.57\text{ pp}$) y E3b (`18.73%`, $-10.37\text{ pp}$) demuestran que tanto el canal cognitivo (reducir deriva/aumentar pausa) como el canal arquitectónico (ampliar $+B$ a $+12$) aportan aproximadamente la mitad del efecto protector de manera complementaria.

---

## 4. Protocolo de Simulación Monte Carlo y Validación Computacional (Fase 3)

Para superar holgadamente la compuerta **Gate 3 → 4** de [`AGENTS.md`](../../AGENTS.md), la implementación en `Random_Walks/src/` cumplirá el siguiente contrato técnico:

### 4.1 Tamaño Muestral, Generador Aleatorio y Semilla Fija
- **Motor pseudoaleatorio obligatorio:** `rng = np.random.default_rng(2026)` basado en el generador **PCG64** (periodo $2^{128}$, validado en TestU01 BigCrush).
- **Tamaño muestral por escenario:** Se fija **`N_sim = 50,000` trayectorias independientes** para los escenarios principales E1, E2, E3, E3a y E3b (5 veces el mínimo reglamentario de `10,000` trayectorias exigido en la Sección IV.A), y **`N_grid = 10,000` trayectorias** por cada punto de la malla multifactorial E4. Con $N_{\text{sim}} = 50{,}000$, el error estándar binomial máximo es $\le \sqrt{0.25 / 50000} = 0.00224$ ($0.22\text{ pp}$).

### 4.2 Acoplamiento Monótono por Números Aleatorios Comunes (*Common Random Numbers*, CRN)
Para comparar E1, E2 y E3 reduciendo la varianza muestral de las diferencias $\widehat{\Delta}_{1,3} = \widehat{P}_{+B}^{\text{E1}}(T) - \widehat{P}_{+B}^{\text{E3}}(T)$:
1. Se genera una única matriz maestra de uniformes $U \in [0, 1)^{N_{\text{sim}} \times T}$ con `seed = 2026`.
2. Para cualquier escenario con parámetros $(p, q, r)$, el incremento $\xi_{i, t}$ de la ruta $i$ en el paso $t$ se obtiene por **inversión monótona en el mismo orden**:
   $$
   \xi_{i, t}(U_{i, t}; p, r) = \begin{cases} +1, & \text{si } U_{i, t} < p, \\ 0, & \text{si } p \le U_{i, t} < p + r, \\ -1, & \text{si } U_{i, t} \ge p + r. \end{cases}
   $$
   Nótese que colocar el intervalo de pausa $[p, p+r)$ en el centro garantiza **monotonía estocástica punto a punto**: si $p_1 \ge p_2$ y $q_1 \le q_2$ (equivalentemente $p_1 + r_1 \ge p_2 + r_2$), entonces $\xi_{i,t}(U_{i,t}; p_1, r_1) \ge \xi_{i,t}(U_{i,t}; p_2, r_2)$ para todo $(i, t)$ casi seguramente, maximizando la covarianza positiva $\operatorname{Cov}(\widehat{Y}_{\text{E1}}, \widehat{Y}_{\text{E3}}) > 0$.

### 4.3 Intervalos de Confianza y Criterios Automáticos de Aceptación (`assert`)
1. **Intervalos de Wilson al 95%:** Para cada proporción estimada $\hat{p} = k / N_{\text{sim}}$ con $z = 1.95996$, se reportará el intervalo score de Wilson:
   $$
   \text{IC}_{95\%}^{\text{Wilson}} = \frac{\hat{p} + \frac{z^2}{2N_{\text{sim}}} \pm z \sqrt{\frac{\hat{p}(1-\hat{p})}{N_{\text{sim}}} + \frac{z^2}{4N_{\text{sim}}^2}}}{1 + \frac{z^2}{N_{\text{sim}}}}.
   $$
2. **Chequeos numéricos obligatorios en ejecución (`Gate 3 → 4`):**
   - Conservación exacta analítica y empírica: $\left|P_{+B}(T) + P_{-A}(T) + P_{\text{inc}}(T) - 1\right| < 10^{-12}$ y $\left|\widehat{P}_{+B} + \widehat{P}_{-A} + \widehat{P}_{\text{inc}} - 1\right| < 10^{-15}$.
   - Consistencia analítico-matricial vs. espectral: $\max_{i,j} \left|(Q_{\text{RW}}^T)_{ij} - (Q_{\text{RW}}^T)_{ij}^{\text{Chebyshev}}\right| < 10^{-11}$.
   - Identidad de Wald truncada: $\left|\mathbb{E}[X_{T \wedge \tau}] - \big(X_0 + \mu \mathbb{E}[\tau \wedge T]\big)\right| < 10^{-11}$.
   - Convergencia Monte Carlo vs. exacto ($N_{\text{sim}} = 50{,}000$): $\left|\widehat{P}_{+B}(T) - P_{+B}(T)\right| < 3.5 \sqrt{P_{+B}(T)(1 - P_{+B}(T))/N_{\text{sim}}} \approx 0.0075$ en todos los escenarios.

### 4.4 Arquitectura Modular Prevista para `Random_Walks/src/` (Solo en Fase 3)
- `config.py`: Dataclasses inmutables de escenarios E1–E4 sincronizadas con `benchmarks_empiricos_rw.csv`, semilla `SEED = 2026` y rutas relativas a `results/`.
- `analytics.py`: Fórmulas cerradas ($T \to \infty$), construcción de $Q_{\text{RW}}$, potencias exactas en $T$, descomposición espectral de Chebyshev, tiempos condicionales vía transformada $h$ de Doob e identidad de Wald.
- `simulation.py`: Motor vectorizado en NumPy con `default_rng(2026)`, acoplamiento CRN, intervalos de Wilson y cuantiles empíricos de $\tau$.
- `plotting.py`: Estilo gráfico IEEE (`8–10 pt`, paletas *colorblind/grayscale-safe* con marcadores y estilos de línea diferenciados).
- `main.py`: Orquestador único reproducible (`python3 Random_Walks/src/main.py`) que ejecuta validaciones y exporta tablas y figuras.

---

## 5. Catálogo Planificado de Figuras y Tablas IEEE (`Random_Walks/results/`)

Siguiendo estrictamente el contrato editorial de [`AGENTS.md`](../../AGENTS.md) (doble columna IEEE, tipografía `8–10 pt`, exportación dual `.pdf` vectorial + `.png` a `300 DPI`):

### 5.1 Figuras Planificadas (`Random_Walks/results/figures/`)

| ID | Archivo Destino (`.pdf` y `.png`) | Formato IEEE | Contenido Visual y Pregunta que Responde |
| :---: | :--- | :---: | :--- |
| **Fig. RW-1** | `fig_rw1_trayectorias_y_media` | 2 columnas (`7.16 in × 2.85 in`) | **Panel A:** Abanico de trayectorias muestrales detenidas $\widetilde{X}_t$ en E1 vs. E3 mostrando absorciones en $+B$, $-A$ y sesiones inconclusas en $T=60$. **Panel B:** Evolución temporal de $\mathbb{E}[X_{t \wedge \tau}]$ (exacta vs. Monte Carlo con banda IC 95%) contrastada con la deriva lineal libre $X_0 + \mu t$ para E1, E2 y E3 (**PQ4**). |
| **Fig. RW-2** | `fig_rw2_probabilidades_escenarios` | 1 columna (`3.45 in × 2.65 in`) | Gráfico de barras agrupadas/apiladas con marcadores teóricos exactos y barras de error Wilson 95% comparando $P_{+B}(60)$, $P_{-A}(60)$ y $P_{\text{inc}}(60)$ en E1, E2, E3, E3a y E3b, destacando la reducción de $-18.35\text{ pp}$ del *nudge* (**PQ1, PQ3**). |
| **Fig. RW-3** | `fig_rw3_distribucion_tiempos_absorcion` | 1 columna (`3.45 in × 2.65 in`) | Densidad puntual exacta $\mathbb{P}(\tau = t, X_\tau = +B)$ e histogramas empíricos condicionales de $\tau$ para compras impulsivas vs. autocontrol en E1, E2 y E3, señalando las medias condicionales $\mathbb{E}[\tau \mid \tau \le 60, \pm]$ (**PQ2**). |
| **Fig. RW-4** | `fig_rw4_sensibilidad_multiparametrica` | 2 columnas (`7.16 in × 2.80 in`) | **Panel A:** Mapa de contorno/curvas de nivel de $P_{+B}(60)$ en el plano $(p, B)$ (E4.1) ubicando E1 y E3. **Panel B:** Sensibilidad de $P_{+B}(60)$ respecto al anclaje inicial $X_0 \in \{-3, \dots, +5\}$ bajo E1 vs. E3 (E4.2) y convergencia respecto al horizonte $T \in [30, 180]$ (E4.3) (**PQ4**). |

### 5.2 Tablas Numéricas Estandarizadas (`Random_Walks/results/tables/`)

| ID | Archivo Destino | Contenido Exacto para Integración Directa en `Paper_IEEE/` |
| :---: | :--- | :--- |
| **Tab. RW-1** | `tabla_rw1_resumen_escenarios.csv` (y `.json`) | Parámetros $(A, B, X_0, p, q, r, T)$, métricas exactas $P_{+B}(60), P_{-A}(60), P_{\text{inc}}(60)$, estimadores Monte Carlo ($N=50{,}000$), intervalos de Wilson 95%, errores absolutos $|\widehat{P} - P|$ y diferencias pareadas CRN frente a E1. |
| **Tab. RW-2** | `tabla_rw2_tiempos_y_asintoticos.csv` | Comparación entre régimen finito ($T=60$) y asintótico ($T \to \infty$): $u_{X_0}$, $\mathbb{E}[\tau \mid X_0]$, $\operatorname{SD}(\tau)$, $\mathbb{E}[\tau \mid +B]$, $\mathbb{E}[\tau \mid -A]$, $\mathbb{E}[\tau \mid \tau \le 60, +B]$, $\mathbb{E}[\tau \mid \tau \le 60, -A]$ y $\mathbb{E}[X_{60 \wedge \tau}]$. |
| **Tab. RW-3** | `tabla_rw3_sensibilidad_e4.csv` | Matriz completa de resultados exactos y simulados sobre las mallas E4.1 ($p \times B$), E4.2 ($X_0$) y E4.3 ($T \times r$), incluyendo derivadas numéricas/elasticidades locales en torno a E1. |
