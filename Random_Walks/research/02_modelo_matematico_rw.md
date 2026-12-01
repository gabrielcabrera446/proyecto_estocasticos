# 02 — Formulación Matemática del Modelo de Caminata Aleatoria en Economía del Comportamiento

**Módulo:** `Random_Walks/` (Aislado — Fase 2: Investigación y Modelado Matemático)  
**Línea seleccionada:** **Línea A** — *Acumulación Secuencial de Impulso vs. Autocontrol en Decisiones de Consumo Digital*  
**Sincronización empírica:** Calibración 100% alineada con [`Random_Walks/data/benchmarks_empiricos_rw.csv`](../data/benchmarks_empiricos_rw.csv) y respaldada por el catálogo bibliográfico [`Random_Walks/data/catalogo_fuentes_estocasticas_rw2.csv`](../data/catalogo_fuentes_estocasticas_rw2.csv) (335 fuentes verificadas).

---

## 1. Planteamiento del Fenómeno y Justificación Matemática

Considérese un consumidor digital que inicia una sesión activa de evaluación de un artículo ya incorporado o preseleccionado en su carrito de comercio electrónico. Durante la sesión, el decisor procesa una secuencia discreta de micro-interacciones cognitivas y visuales $t = 1, 2, \dots, T$ (inspección de fotografías, precio tachado de referencia, reseñas de otros compradores, cargos de envío, alertas de escasez o pasos de pago), cada una de duración física media $\Delta t = 3.0\text{ s}$ [1], [2].

En lugar de modelar la decisión como un acto estático instantáneo, la literatura contemporánea de economía del comportamiento y neuroeconomía demuestra que la elección entre ejecutar una **compra impulsiva** y ejercer **autocontrol deliberativo** responde a un proceso secuencial de acumulación estocástica de evidencia relativa hasta cruzar un umbral psicológico de compromiso [1]–[5]. Una **Caminata Aleatoria Trinomial con Dos Barreras Absorbentes y Horizonte Finito** constituye el modelo discreto exacto, parsimonioso y completamente defendible para capturar cuatro mecanismos conductuales observables:

1. **Sesgo del presente y desacoplamiento del dolor de pago** (*present bias*): induce una asimetría en las probabilidades de transición por paso ($p > q$), generando una deriva neta positiva $\mu = p - q > 0$ hacia el consumo inmediato [6], [7].
2. **Efecto anclaje y exposición promocional previa** (*starting-point bias*): desplaza la condición inicial $X_0 \in \{-A+1, \dots, +B-1\}$ respecto del estado neutral $X_0 = 0$ antes de comenzar la deliberación [8], [9].
3. **Pausas deliberativas e inercia atencional** (*lazy steps*): incorpora pasos nulos con probabilidad $r = 1 - p - q > 0$, representando micro-intervalos de lectura neutral o enfriamiento cognitivo sin alteración neta del impulso [10], [11].
4. **Expiración de sesión en horizonte finito** ($T < \infty$): distingue rigurosamente entre el **abandono activo por autocontrol** (cruzar la barrera inferior $-A$) y el **abandono pasivo por enfriamiento o fatiga atencional** (permanecer sin decidir al agotarse el horizonte $\tau > T$), reproduciendo la estructura real del abandono de carrito en comercio electrónico (~70%) [12], [13].

---

## 2. Definición Formal del Proceso Estocástico

### 2.1 Espacio de Probabilidad, Espacio de Estados y Regla de Evolución

Sea $(\Omega, \mathcal{F}, (\mathcal{F}_t)_{t \ge 0}, \mathbb{P})$ un espacio de probabilidad filtrado. Definimos el espacio de estados discreto y finito del balance neto de impulso:

$$
S = \{-A, -A+1, \dots, -1, 0, +1, \dots, +B-1, +B\} \subset \mathbb{Z}, \qquad A, B \in \mathbb{N},
$$

compuesto por dos **barreras absorbentes** $\partial S = \{-A, +B\}$ y un conjunto interior de $M = A + B - 1$ **estados transitorios** de deliberación activa:

$$
S^\circ = \{-A+1, -A+2, \dots, +B-1\}, \qquad |S^\circ| = M = A + B - 1.
$$

Para facilitar las expresiones algebraicas cerradas, introducimos simultáneamente la coordenada trasladada $K_t = X_t + A \in \{0, 1, \dots, L\}$, donde $L = A + B$ denota la separación total entre barreras, $K_t = 0 \iff X_t = -A$ y $K_t = L \iff X_t = +B$.

Sea $\{\xi_t\}_{t \ge 1}$ una sucesión de variables aleatorias independientes e idénticamente distribuidas (i.i.d.) adaptadas a la filtración natural $\mathcal{F}_t = \sigma(\xi_1, \dots, \xi_t)$, con distribución trinomial en $\{-1, 0, +1\}$:

$$
\mathbb{P}(\xi_t = +1) = p, \qquad \mathbb{P}(\xi_t = -1) = q, \qquad \mathbb{P}(\xi_t = 0) = r,
$$

sujeta a las restricciones de positividad y normalización $p > 0$, $q > 0$, $r \ge 0$ y $p + q + r = 1$. Partiendo de una condición inicial determinista $X_0 \in S^\circ$ (con índice trasladado $k_0 = X_0 + A \in \{1, \dots, L-1\}$), la caminata libre evoluciona según:

$$
X_{t+1} = X_t + \xi_{t+1}, \qquad t = 0, 1, 2, \dots
$$

Definimos los tiempos de primer impacto (*first-passage times*) a cada barrera y el tiempo de parada de absorción $\tau$:

$$
\tau_{+B} = \inf\{t \ge 0 : X_t = +B\}, \qquad \tau_{-A} = \inf\{t \ge 0 : X_t = -A\}, \qquad \tau = \min(\tau_{+B}, \tau_{-A}).
$$

Dado que $\tau$ es un $\mathcal{F}_t$-tiempo de parada ($\{\tau \le t\} \in \mathcal{F}_t$), el proceso físico observado en la sesión es la **caminata aleatoria detenida** $\widetilde{X}_t = X_{t \wedge \tau}$, donde $t \wedge \tau = \min(t, \tau)$, cuya regla de evolución recursiva es:

$$
\widetilde{X}_{t+1} = \begin{cases} \widetilde{X}_t + \xi_{t+1}, & \text{si } \widetilde{X}_t \in S^\circ, \\ \widetilde{X}_t, & \text{si } \widetilde{X}_t \in \{-A, +B\}. \end{cases}
$$

### 2.2 Momentos Elementales y Reducción Exacta de la Caminata Perezosa (*Lazy Walk*)

En cada paso transitorio $t < \tau$, la deriva conductual instantánea $\mu$ y la varianza por paso $\sigma_\xi^2$ vienen dadas por:

$$
\mu = \mathbb{E}[\xi_t] = p - q, \qquad \mathbb{E}[\xi_t^2] = p + q = 1 - r, \qquad \sigma_\xi^2 = \operatorname{Var}(\xi_t) = (1 - r) - (p - q)^2.
$$

Una propiedad estructural clave para la defensa oral del modelo es la **descomposición espacial-temporal** de la caminata trinomial [10], [11], [14]. Condicionando cada transición a que ocurra un movimiento efectivo ($\xi_t \neq 0$, evento de probabilidad $1 - r = p + q > 0$), las probabilidades efectivas de avance y retroceso son:

$$
p^* = \mathbb{P}(\xi_t = +1 \mid \xi_t \neq 0) = \frac{p}{p + q}, \qquad q^* = \mathbb{P}(\xi_t = -1 \mid \xi_t \neq 0) = \frac{q}{p + q} = 1 - p^*.
$$

Obsérvese que la **razón de momios de aversión/autocontrol frente a impulso** permanece invariante frente a $r$:

$$
\rho = \frac{q^*}{p^*} = \frac{q}{p}, \qquad \text{mientras que} \qquad p^* - q^* = \frac{p - q}{1 - r}.
$$

En consecuencia:
1. **Invarianza asintótica de probabilidades de salida:** Cuando $T \to \infty$, las probabilidades de absorción en $+B$ o $-A$ dependen exclusivamente de $\rho = q/p$ (es decir, de $p^*$), siendo invariantes ante la probabilidad de pausa $r \in [0, 1)$ [10], [14].
2. **Dilatación temporal exacta:** El número de pasos entre dos saltos no nulos consecutivos sigue una distribución geométrica de media $1/(1-r)$. Por linealidad de la esperanza e identidad de Wald, todo tiempo esperado de absorción en horizonte infinito se dilata exactamente por el factor $1/(1-r)$ respecto de una caminata binaria simple con parámetro $p^*$ [11].
3. **Impacto real en horizonte finito $T$:** Cuando la sesión posee un límite finito $T = 60$, incrementar $r$ (pausa de enfriamiento) ralentiza el reloj efectivo del proceso, reduciendo simultáneamente $\mathbb{P}(\tau \le T, X_\tau = +B)$ y elevando la fracción de sesiones enfriadas $\mathbb{P}(\tau > T)$.

### 2.3 Clasificación de Resultados Conductuales en Horizonte Finito $T$

Al cierre máximo de la sesión $T \in \mathbb{N}$ (equivalente a $T \cdot \Delta t$ segundos), el espacio muestral $\Omega$ se particiona en tres eventos mutuamente excluyentes y exhaustivos:

1. **Compra impulsiva ejecutada ($E_{\text{compra}}$):** $\{\tau \le T, X_\tau = +B\}$, con probabilidad $P_{+B}(T) = \mathbb{P}(\tau \le T, X_\tau = +B \mid X_0)$.
2. **Autocontrol / abandono consciente ($E_{\text{autocontrol}}$):** $\{\tau \le T, X_\tau = -A\}$, con probabilidad $P_{-A}(T) = \mathbb{P}(\tau \le T, X_\tau = -A \mid X_0)$.
3. **Sesión inconclusa / expiración sin compra ($E_{\text{inconclusa}}$):** $\{\tau > T\}$, con probabilidad $P_{\text{inc}}(T) = \mathbb{P}(\tau > T \mid X_0)$.

Por aditividad finita, para todo $T \ge 1$ y todo $X_0 \in S^\circ$ se cumple exactamente la ley de conservación:

$$
P_{+B}(T) + P_{-A}(T) + P_{\text{inc}}(T) = 1, \qquad P_{\text{no-compra}}(T) = P_{-A}(T) + P_{\text{inc}}(T) = 1 - P_{+B}(T).
$$

---

## 3. Soluciones Analíticas Cerradas en Régimen Asintótico ($T \to \infty$)

Dado que $S^\circ$ es finito y $p, q > 0$, el lema de Borel-Cantelli garantiza que $\mathbb{P}(\tau < \infty \mid X_0) = 1$ y que $\tau$ posee momentos exponenciales finitos ($\mathbb{E}[e^{\theta \tau}] < \infty$ en un entorno de $\theta = 0$) [15], [16].

### 3.1 Probabilidades Exactas de Absorción ($u_{X_0}$ y $v_{X_0}$)

Sea $u_x = \mathbb{P}(X_\tau = +B \mid X_0 = x)$ para $x \in S$. Aplicando análisis de primer paso para $x \in S^\circ$:

$$
u_x = p\, u_{x+1} + q\, u_{x-1} + r\, u_x \implies p\, u_{x+1} - (p + q) u_x + q\, u_{x-1} = 0,
$$

con condiciones de frontera de Dirichlet $u_{-A} = 0$ y $u_{+B} = 1$. El polinomio característico $p\lambda^2 - (p+q)\lambda + q = (p\lambda - q)(\lambda - 1) = 0$ posee raíces $\lambda_1 = 1$ y $\lambda_2 = q/p = \rho$. Imponiendo las fronteras en la coordenada $k_0 = X_0 + A$ y $L = A + B$, se obtiene:

$$
u_{X_0} = \mathbb{P}(X_\tau = +B \mid X_0) = \begin{cases} \dfrac{1 - (q/p)^{X_0 + A}}{1 - (q/p)^{A + B}}, & \text{si } p \neq q, \\[10pt] \dfrac{X_0 + A}{A + B}, & \text{si } p = q, \end{cases}
$$

y complementariamente $v_{X_0} = \mathbb{P}(X_\tau = -A \mid X_0) = 1 - u_{X_0}$:

$$
v_{X_0} = \mathbb{P}(X_\tau = -A \mid X_0) = \begin{cases} \dfrac{(q/p)^{X_0 + A} - (q/p)^{A + B}}{1 - (q/p)^{A + B}}, & \text{si } p \neq q, \\[10pt] \dfrac{B - X_0}{A + B}, & \text{si } p = q. \end{cases}
$$

*Verificación alternativa por martingala de De Moivre:* Para $p \neq q$, el proceso $M_t^{(\text{exp})} = (q/p)^{X_{t \wedge \tau}}$ es una martingala acotada ($\mathbb{E}[(q/p)^{\xi_{t+1}}] = p(q/p) + q(p/q) + r = q + p + r = 1$). Por el Teorema de Parada Opcional de Doob [17], [18], $\mathbb{E}[M_\tau^{(\text{exp})}] = M_0^{(\text{exp})}$, esto es, $u_{X_0}(q/p)^B + (1 - u_{X_0})(q/p)^{-A} = (q/p)^{X_0}$, recuperando la fórmula exacta en una sola línea algebraica. Además, por regla de L'Hôpital cuando $\rho \to 1$ ($p \to q$), $(1 - \rho^{k_0})/(1 - \rho^L) \to k_0 / L$, garantizando continuidad analítica en $\mu = 0$.

### 3.2 Esperanza y Varianza Incondicional del Tiempo de Absorción $\tau$

Sea $m_x = \mathbb{E}[\tau \mid X_0 = x]$. El análisis de primer paso produce la ecuación en diferencias lineal no homogénea:

$$
m_x = 1 + p\, m_{x+1} + q\, m_{x-1} + r\, m_x \implies p\, m_{x+1} - (p + q) m_x + q\, m_{x-1} = -1, \qquad m_{-A} = m_{+B} = 0.
$$

De manera equivalente, aplicando la primera identidad de Wald (o el Teorema de Parada Opcional a las martingalas $M_t^{(1)} = X_t - (p-q)t$ cuando $p \neq q$, y $M_t^{(2)} = X_t^2 - (1-r)t$ cuando $p = q$) [16]–[18], se obtiene la solución cerrada:

$$
\mathbb{E}[\tau \mid X_0] = \begin{cases} \dfrac{1}{p - q}\left[(A + B)\, u_{X_0} - (X_0 + A)\right] = \dfrac{1}{p - q}\left[(A + B)\dfrac{1 - (q/p)^{X_0+A}}{1 - (q/p)^{A+B}} - (X_0 + A)\right], & \text{si } p \neq q, \\[12pt] \dfrac{(X_0 + A)(B - X_0)}{1 - r}, & \text{si } p = q. \end{cases}
$$

Nótese cómo en el caso $p \neq q$, dado que $u_{X_0}$ no depende de $r$ pero $p - q = (1 - r)(p^* - q^*)$, aparece explícitamente el factor de dilatación temporal $1/(1-r)$ inducido por los pasos de pausa.

Para la varianza $\operatorname{Var}(\tau \mid X_0)$, si denotamos por $N = (I - Q_{\text{RW}})^{-1}$ la matriz fundamental de Kemeny-Snell sobre los estados transitorios $S^\circ$ y $\mathbf{1} = (1, \dots, 1)^\top \in \mathbb{R}^M$, los vectores de esperanza $\mathbf{m} = (m_{-A+1}, \dots, m_{+B-1})^\top$ y varianza $\mathbf{v}_\tau$ satisfacen la expresión exacta libre de aproximaciones [19]:

$$
\mathbf{m} = N \mathbf{1}, \qquad \mathbf{v}_\tau = (2N - I)\mathbf{m} - \mathbf{m} \odot \mathbf{m},
$$

donde $\odot$ denota el producto componente a componente de Hadamard.

### 3.3 Tiempos Esperados Condicionales vía Transformada $h$ de Doob y Funciones Generadoras

En economía del comportamiento, el tiempo que tarda un consumidor en **ceder al impulso** ($\mathbb{E}[\tau \mid X_\tau = +B]$) difiere en general del tiempo que tarda en **abandonar conscientemente el carrito** ($\mathbb{E}[\tau \mid X_\tau = -A]$). Para deducirlos rigurosamente, aplicamos la **transformada $h$ de Doob** [20]–[22].

La probabilidad de absorción superior $u_x = \mathbb{P}(X_\tau = +B \mid X_0 = x)$ es estrictamente positiva y armónica para el operador de transición sobre $S^\circ$ ($u_x = \sum_{y \in S} P_{xy} u_y$). Condicionar el proceso al evento terminal $\{X_\tau = +B\}$ induce una nueva cadena de Markov homogénea sobre $S^\circ \cup \{+B\}$ cuyas probabilidades de transición transformadas son:

$$
P^{(+B)}_{x, y} = \frac{P_{x, y}\, u_y}{u_x}, \qquad x \in S^\circ,\; y \in S^\circ \cup \{+B\},
$$

excluyendo automáticamente el estado $-A$ pues $u_{-A} = 0$. En formulación matricial sobre $S^\circ$, definiendo $D_u = \operatorname{diag}(u_{-A+1}, \dots, u_{+B-1})$, la submatriz transitoria condicionada es $Q^{(+B)} = D_u^{-1} Q_{\text{RW}} D_u$, cuya matriz fundamental es $N^{(+B)} = (I - Q^{(+B)})^{-1} = D_u^{-1} N D_u$. Por tanto, el vector de tiempos medios condicionales de compra $\mathbf{m}^{(+B)} = N^{(+B)} \mathbf{1}$ cumple la identidad algebraica exacta:

$$
\mathbb{E}[\tau \mid X_\tau = +B, X_0 = x] = \frac{(N \mathbf{u})_x}{u_x}, \qquad \mathbb{E}[\tau \mid X_\tau = -A, X_0 = x] = \frac{(N \mathbf{v})_x}{v_x}.
$$

Resolviendo analíticamente la ecuación en diferencias de $(N\mathbf{u})_x$ —o equivalentemente derivando la función generadora conjunta $G_{x}^{(+B)}(s) = \mathbb{E}[s^\tau \mathbf{1}_{\{X_\tau = +B\}} \mid X_0 = x]$ en $s = 1^-$ (Stern [23]; Lengyel [10])— se obtienen las fórmulas cerradas exactas con $k_0 = X_0 + A$, $\bar{k}_0 = B - X_0 = L - k_0$, $\rho = q/p$ y $\rho^{-1} = p/q$:

$$
\mathbb{E}[\tau \mid X_\tau = +B, X_0] = \begin{cases} \dfrac{1}{p - q}\left[ L \left(\dfrac{1 + \rho^L}{1 - \rho^L}\right) - k_0 \left(\dfrac{1 + \rho^{k_0}}{1 - \rho^{k_0}}\right) \right], & \text{si } p \neq q, \\[12pt] \dfrac{L^2 - k_0^2}{3(1 - r)}, & \text{si } p = q, \end{cases}
$$

y por simetría espacial (intercambiando $p \leftrightarrow q$ y $k_0 \leftrightarrow \bar{k}_0 = L - k_0$):

$$
\mathbb{E}[\tau \mid X_\tau = -A, X_0] = \begin{cases} \dfrac{1}{q - p}\left[ L \left(\dfrac{1 + \rho^{-L}}{1 - \rho^{-L}}\right) - (L - k_0) \left(\dfrac{1 + \rho^{-(L - k_0)}}{1 - \rho^{-(L - k_0)}}\right) \right], & \text{si } p \neq q, \\[12pt] \dfrac{L^2 - (L - k_0)^2}{3(1 - r)}, & \text{si } p = q. \end{cases}
$$

> **Propiedad notable (Teorema de Simetría Condicional de Stern-Samuels [23], [24]):** Cuando las barreras son simétricas respecto del origen ($A = B$, $L = 2A$) y no hay anclaje inicial ($X_0 = 0 \implies k_0 = L - k_0 = A$), la identidad algebraica $(1 + \rho^{-n})/(1 - \rho^{-n}) = -(1 + \rho^n)/(1 - \rho^n)$ implica que **$\mathbb{E}[\tau \mid X_\tau = +B, X_0 = 0] = \mathbb{E}[\tau \mid X_\tau = -A, X_0 = 0]$ incluso si $p \neq q$** (p. ej., $105.9983$ pasos en E1). En cambio, en cuanto existe anclaje positivo ($X_0 > 0$, Escenario E2) o asimetría de umbral por fricción ($B > A$, Escenario E3), esta simetría se rompe: el anclaje acelera las compras impulsivas ($\mathbb{E}[\tau \mid +B] < \mathbb{E}[\tau \mid -A]$), mientras que el *nudge* de ampliación de barrera las desacelera ($\mathbb{E}[\tau \mid +B] > \mathbb{E}[\tau \mid -A]$).

---

## 4. Formulación Matricial y Espectral Exacta en Horizonte Finito $T$

En la práctica del comercio digital, $T = 60$ es comparable o menor que $\mathbb{E}[\tau \mid X_0]$ ($106.0$ pasos en E1; $152.5$ pasos en E3), por lo que las fórmulas asintóticas ($T \to \infty$) **sobreestimarían drásticamente** la conversión si se usaran sin truncamiento temporal. Ordenando los estados transitorios $S^\circ = \{-A+1, \dots, +B-1\}$ con índices matriciales $i \in \{1, \dots, M\}$ ($i = x + A$), la matriz de transición completa en forma canónica absorbente es:

$$
P_{\text{RW}} = \begin{pmatrix} Q_{\text{RW}} & R_{\text{RW}} \\ \mathbf{0}_{2 \times M} & I_2 \end{pmatrix},
$$

donde $Q_{\text{RW}} \in \mathbb{R}^{M \times M}$ es una **matriz subestocástica tridiagonal de Toeplitz** y $R_{\text{RW}} = [\mathbf{r}_{-A}, \mathbf{r}_{+B}] \in \mathbb{R}^{M \times 2}$ contiene los vectores de flujo de absorción en un paso:

$$
Q_{\text{RW}} = \begin{pmatrix} r & p & 0 & \cdots & 0 \\ q & r & p & \ddots & \vdots \\ 0 & q & r & \ddots & 0 \\ \vdots & \ddots & \ddots & \ddots & p \\ 0 & \cdots & 0 & q & r \end{pmatrix}_{M \times M}, \qquad \mathbf{r}_{-A} = \begin{pmatrix} q \\ 0 \\ \vdots \\ 0 \\ 0 \end{pmatrix}, \qquad \mathbf{r}_{+B} = \begin{pmatrix} 0 \\ 0 \\ \vdots \\ 0 \\ p \end{pmatrix}.
$$

### 4.1 Probabilidades y Momentos Exactos en Horizonte $T$

Sea $\mathbf{e}_{k_0}^\top \in \mathbb{R}^{1 \times M}$ el vector canónico correspondiente al estado inicial $k_0 = X_0 + A$. Dado que la $t$-ésima potencia de $P_{\text{RW}}$ satisface

$$
P_{\text{RW}}^t = \begin{pmatrix} Q_{\text{RW}}^t & \left(\sum_{s=0}^{t-1} Q_{\text{RW}}^s\right) R_{\text{RW}} \\ \mathbf{0} & I_2 \end{pmatrix} = \begin{pmatrix} Q_{\text{RW}}^t & (I - Q_{\text{RW}}^t) N R_{\text{RW}} \\ \mathbf{0} & I_2 \end{pmatrix},
$$

obtenemos expresiones exactas cerradas para cualquier horizonte finito $T \ge 1$ [4], [25]:

1. **Probabilidades acumuladas en horizonte $T$:**
   $$
   P_{+B}(T) = \mathbf{e}_{k_0}^\top (I - Q_{\text{RW}}^T) \mathbf{u}, \qquad P_{-A}(T) = \mathbf{e}_{k_0}^\top (I - Q_{\text{RW}}^T) \mathbf{v}, \qquad P_{\text{inc}}(T) = \mathbf{e}_{k_0}^\top Q_{\text{RW}}^T \mathbf{1},
   $$
   donde $\mathbf{u} = N \mathbf{r}_{+B}$ y $\mathbf{v} = N \mathbf{r}_{-A}$.
2. **Masa puntual de primer paso en el instante $t \in \{1, \dots, T\}$:**
   $$
   \mathbb{P}(\tau = t, X_\tau = +B \mid X_0) = \mathbf{e}_{k_0}^\top Q_{\text{RW}}^{t-1} \mathbf{r}_{+B}, \qquad \mathbb{P}(\tau = t, X_\tau = -A \mid X_0) = \mathbf{e}_{k_0}^\top Q_{\text{RW}}^{t-1} \mathbf{r}_{-A}.
   $$
3. **Duración media truncada de sesión y posición esperada detenida:**  
   Usando $\tau \wedge T = \sum_{t=0}^{T-1} \mathbf{1}_{\{\tau > t\}}$ y la identidad de parada opcional acotada para $M_t^{(1)} = X_t - \mu t$:
   $$
   \mathbb{E}[\tau \wedge T \mid X_0] = \mathbf{e}_{k_0}^\top (I - Q_{\text{RW}}^T) N \mathbf{1}, \qquad \mathbb{E}[X_{t \wedge \tau} \mid X_0] = X_0 + (p - q)\, \mathbb{E}[\tau \wedge t \mid X_0]
   $$
   para todo $t \in \{0, 1, \dots, T\}$, la cual coincide elemento a elemento con la evaluación directa $\mathbb{E}[X_{t \wedge \tau}] = B\, P_{+B}(t) - A\, P_{-A}(t) + \mathbf{e}_{k_0}^\top Q_{\text{RW}}^t \mathbf{s}_{X}$, siendo $\mathbf{s}_X = (-A+1, \dots, +B-1)^\top$. Nótese que para $t > 0$ la trayectoria media detenida se aparta de la recta libre $X_0 + \mu t$ precisamente porque $\mathbb{E}[\tau \wedge t] < t$ tan pronto las rutas rápidas comienzan a absorberse.
4. **Tiempos medios condicionales de decisión dentro de la sesión activa ($\tau \le T$):**  
   Empleando la identidad algebraica matricial $\sum_{t=1}^T t\, Q_{\text{RW}}^{t-1} = \big(I - (T+1)Q_{\text{RW}}^T + T Q_{\text{RW}}^{T+1}\big) N^2$:
   $$
   \mathbb{E}[\tau \mid \tau \le T, X_\tau = +B] = \frac{\mathbf{e}_{k_0}^\top \big(I - (T+1)Q_{\text{RW}}^T + T Q_{\text{RW}}^{T+1}\big) N^2 \mathbf{r}_{+B}}{P_{+B}(T)},
   $$
   con expresión análoga sustituyendo $\mathbf{r}_{+B}$ y $P_{+B}(T)$ por $\mathbf{r}_{-A}$ y $P_{-A}(T)$ para el abandono consciente.

### 4.2 Descomposición Espectral Exacta de $Q_{\text{RW}}^T$ (Polinomios de Chebyshev)

Aunque $Q_{\text{RW}}$ es no simétrica cuando $p \neq q$, es diagonalmente semejante a una matriz tridiagonal simétrica real mediante la matriz de escala $D = \operatorname{diag}\!\big((p/q)^{1/2}, (p/q)^{2/2}, \dots, (p/q)^{M/2}\big)$ [26]–[29]:

$$
S_{\text{sym}} = D Q_{\text{RW}} D^{-1} = \begin{pmatrix} r & \sqrt{pq} & 0 & \cdots & 0 \\ \sqrt{pq} & r & \sqrt{pq} & \ddots & \vdots \\ 0 & \ddots & \ddots & \ddots & \sqrt{pq} \\ 0 & \cdots & 0 & \sqrt{pq} & r \end{pmatrix}_{M \times M}.
$$

Los polinomios característicos de $S_{\text{sym}}$ están dados por polinomios de Chebyshev de segunda especie $U_M\!\big(\frac{\lambda - r}{2\sqrt{pq}}\big)$, cuyos $M$ autovalores reales y distintos son ($L = A + B = M + 1$):

$$
\lambda_m = r + 2\sqrt{pq}\cos\!\left(\frac{m\pi}{A + B}\right), \qquad m = 1, 2, \dots, A + B - 1.
$$

Dado que $\cos(\pi / L) < 1$ y $r + 2\sqrt{pq} = 1 - (\sqrt{p} - \sqrt{q})^2 \le 1$, el radio espectral cumple estrictamente $\lambda_1 = r + 2\sqrt{pq}\cos(\pi/L) < 1$ (p. ej., $\lambda_1 = 0.987925$ en E1, $\lambda_1 = 0.981211$ en E2 y $\lambda_1 = 0.991807$ en E3). Diagonalizando $S_{\text{sym}}$ con autovectores ortonormales $v_{j,m} = \sqrt{2/L}\sin(j m \pi / L)$, cada entrada $(i, j) \in \{1, \dots, M\}^2$ de $Q_{\text{RW}}^T$ admite la fórmula trigonométrica cerrada exacta [15], [28], [29]:

$$
\left(Q_{\text{RW}}^T\right)_{i, j} = \left(\frac{p}{q}\right)^{\frac{j - i}{2}} \frac{2}{A + B} \sum_{m=1}^{A + B - 1} \sin\!\left(\frac{i m \pi}{A + B}\right) \sin\!\left(\frac{j m \pi}{A + B}\right) \left[r + 2\sqrt{pq}\cos\!\left(\frac{m\pi}{A + B}\right)\right]^T.
$$

Esta expansión demuestra además que, para sesiones largas, la probabilidad de indecisión decae geométricamente como $P_{\text{inc}}(T) \sim C_{k_0} \lambda_1^T$, mientras que la distribución espacial condicional de consumidores indecisos converge a la distribución cuasi-estacionaria de Darroch-Seneta proporcional a $(p/q)^{j/2}\sin(j\pi / L)$ [30].

### 4.3 Cotas de Concentración de Martingalas sobre Trayectorias

Sea $M_t^{(1)} = X_{t \wedge \tau} - X_0 - \mu (t \wedge \tau)$. Dado que sus diferencias $\Delta M_k^{(1)} = (\xi_k - \mu)\mathbf{1}_{\{\tau \ge k\}}$ están acotadas casi seguramente por $c = 1 + |\mu|$ (o en un intervalo de longitud $1 - (-1) = 2$, parámetro subgaussiano $\le 1$) y poseen varianza condicional predecible acotada por $W_t = \sum_{k=1}^t \operatorname{Var}(\Delta M_k^{(1)} \mid \mathcal{F}_{k-1}) \le \sigma_\xi^2 t$, las desigualdades de **Azuma-Hoeffding** [31], [32] y de **Freedman** [33] garantizan para todo $z > 0$:

$$
\mathbb{P}\!\left(\left|X_{t \wedge \tau} - X_0 - \mu(t \wedge \tau)\right| \ge z\right) \le 2 \exp\!\left(-\frac{z^2}{2t}\right), \qquad \mathbb{P}\!\left(M_t^{(1)} \ge z\right) \le \exp\!\left(-\frac{z^2}{2(\sigma_\xi^2 t + c_{\max} z / 3)}\right),
$$

con $c_{\max} = 1 - \mu \le 2$. La cota de Freedman es estrictamente más fina cuando la probabilidad de pausa $r$ aumenta (menor $\sigma_\xi^2 = 1 - r - \mu^2$), explicando rigurosamente por qué las pausas deliberativas acotan las excursiones extremas hacia $+B$.

---

## 5. Puente con el Modelo de Difusión con Deriva (DDM) y Formalización de *Nudges*

### 5.1 Límite de Escala hacia el DDM Continuo

Reescalando la malla espacial y temporal con paso espacial $\Delta x > 0$ y paso temporal $\Delta t > 0$ tales que la deriva por unidad de tiempo $v$ y el coeficiente de difusión $s^2$ permanezcan constantes cuando $\Delta t \to 0^+$ y $\Delta x = \tilde{\sigma}\sqrt{\Delta t}$:

$$
v = \lim_{\Delta t \to 0^+} \frac{(p - q)\Delta x}{\Delta t}, \qquad s^2 = \lim_{\Delta t \to 0^+} \frac{\sigma_\xi^2 (\Delta x)^2}{\Delta t} = (1 - r)\tilde{\sigma}^2,
$$

el principio de invarianza funcional de Donsker implica que el proceso interpolado $Y^{(n)}(u) = \Delta x \, X_{\lfloor u / \Delta t \rfloor}$ converge débilmente en el espacio de Skorokhod $D([0, T_{\text{fís}}])$ a la ecuación diferencial estocástica del **Drift-Diffusion Model (DDM)** de Ratcliff y Krajbich-Rangel [1], [3], [34], [35]:

$$
dY(u) = v\, du + s\, dW(u), \qquad Y(0) = y_0 = X_0 \Delta x \in (-a_{\text{inf}}, +b_{\text{sup}}),
$$

con barreras absorbentes en $-a_{\text{inf}} = -A\Delta x$ y $+b_{\text{sup}} = +B\Delta x$. Con los parámetros físicos del estudio ($\Delta t = 3.0\text{ s}$, $\Delta x = 1$), la correspondencia estructural es inmediata:

- **Velocidad de deriva DDM ($v$):** $v = (p - q)/\Delta t$ (en E1: $+0.020\text{ unid./s}$; en E2: $+0.040\text{ unid./s}$; en E3: $+0.0067\text{ unid./s}$).
- **Sesgo relativo de punto inicial ($z_{\text{rel}} \in (0,1)$):** $z_{\text{rel}} = (X_0 + A)/(A + B)$ (en E1: $0.500$; en E2: $13/20 = 0.650$; en E3: $10/22 = 0.4545$).
- **Separación de cautela ($a_{\text{DDM}}$):** $a_{\text{DDM}} = A + B$ (en E1 y E2: $20$ unidades; en E3: $22$ unidades).

### 5.2 Mapeo Matemático de Intervenciones de Arquitectura de Decisiones (*Nudges* vs. *Dark Patterns*)

Toda intervención en la interfaz digital actúa como un operador sobre el vector de parámetros estructurales $\boldsymbol{\theta} = (p, q, r, X_0, A, B, T)$:

| Mecanismo en Interfaz Digital | Tipo de Intervención | Parámetro Afectado | Dirección Matemática | Efecto Analítico sobre $P_{+B}(T)$ y $\mathbb{E}[\tau]$ |
| :--- | :--- | :---: | :--- | :--- |
| Precios tachados ("Antes \$120, Hoy \$49") y *push* previo | *Dark pattern* de anclaje | $X_0$ | $0 \to +3$ ($z_{\text{rel}}: 0.50 \to 0.65$) | Aumenta $P_{+B}(T)$ convexamente y reduce $\mathbb{E}[\tau \mid +B]$ |
| Temporizador de cuenta regresiva / stock escaso | *Dark pattern* de urgencia | $(p, q)$ | $p: 0.43 \to 0.46$, $q: 0.37 \to 0.34$ | Duplica $\mu$ ($+0.06 \to +0.12$), contrae $\rho = q/p$ y acelera absorción en $+B$ |
| Alerta en vivo de presupuesto mensual y costo total con envío | *Nudge* informativo (saliencia de costo) | $(p, q)$ | $p: 0.43 \to 0.40$, $q: 0.37 \to 0.38$ | Reduce $\mu$ a un tercio ($+0.02$), acercando $\rho = 0.95$ al régimen neutral |
| Micro-pausa reflexiva antes de habilitar botón de pago | *Nudge* de enfriamiento temporal | $r$ | $r: 0.20 \to 0.22$ | Dilata $\mathbb{E}[\tau]$ por $1/(1-r)$ y eleva sesiones enfriadas $P_{\text{inc}}(T)$ |
| Confirmación deliberativa en dos pasos (*two-step checkout*) | *Nudge* de fricción positiva | $+B$ | $B: 10 \to 12$ ($+20\%$) | Incrementa la distancia $B - X_0$, reduciendo drásticamente cruces tempranos |

---

## 6. Supuestos Explícitos y Limitaciones Críticas del Modelo

### 6.1 Supuestos Matemáticos Explícitos
1. **Propiedad de Markov de primer orden:** Dado el nivel actual de impulso $X_t$, la evolución futura es condicionalmente independiente de la trayectoria pasada ($\mathbb{P}(X_{t+1} = j \mid \mathcal{F}_t) = \mathbb{P}(X_{t+1} = j \mid X_t)$), porque $X_t$ actúa como estadístico suficiente del estado afectivo-deliberativo acumulado.
2. **Homogeneidad temporal e independencia de incrementos:** Las probabilidades $(p, q, r)$ permanecen constantes a lo largo de los $T = 60$ pasos dentro de un escenario dado, y los estímulos secuenciales inducen perturbaciones independientes en $\{-1, 0, +1\}$.
3. **Saltos unitarios libres de exceso sobre frontera (*no overshoot*):** Al restringir $\xi_t \in \{-1, 0, +1\}$ y $X_0 \in \mathbb{Z}$, el proceso alcanza exactamente $-A$ o $+B$ sin sobrepasarlos, lo que hace exactas (sin error de aproximación de Wald) todas las fórmulas cerradas de la Sección 3.
4. **Absorción irreversible intrasesión:** Una vez ejecutado el pago ($+B$) o cerrado deliberadamente el carrito ($-A$), la sesión concluye.

### 6.2 Limitaciones Críticas y Alcance Interpretativo
1. **Umbrales fijos frente a fronteras colapsantes (*collapsing bounds*):** Cuando existe un reloj regresivo explícito que expira en segundos, la programación dinámica normativa predice que los umbrales pueden contraerse con el tiempo ($\pm B(t)$ decreciente) [36], [37]. No obstante, revisiones comparativas extensas demuestran que en horizontes de varios minutos sin penalización estricta por segundo, el modelo de barreras constantes ofrece mejor parsimonia e identificabilidad empírica [38], [39], permitiendo capturar la urgencia promocional mediante el aumento de $\mu$ y $X_0$.
2. **Ausencia de heterogeneidad poblacional aleatoria en $(p, X_0)$:** En este diseño los perfiles de consumidor y entorno se contrastan mediante escenarios deterministas bien diferenciados (E1–E3) y mallas paramétricas (E4), en lugar de mezclar distribuciones *a priori* sobre $p$ o $X_0$ como en el *full-DDM* jerárquico [3].
3. **Decisión sobre carrito agregado único:** El modelo describe la resolución binaria/ternaria sobre un checkout dado, sin modelar sustituciones simultáneas entre múltiples productos competidores (*multialternative DDM*) [2].

---

## 7. Referencias Matemáticas y Computacionales (Formato IEEE)

[1] I. Krajbich, C. Armel, and A. Rangel, "Visual fixations and the computation and comparison of value in simple choice," *Nature Neuroscience*, vol. 13, no. 10, pp. 1292–1298, 2010.  
[2] I. Krajbich and A. Rangel, "Multialternative drift-diffusion model predicts the relationship between visual fixations and choice in value-based decisions," *Proceedings of the National Academy of Sciences*, vol. 108, no. 33, pp. 13852–13857, 2011.  
[3] R. Ratcliff and G. McKoon, "The diffusion decision model: Theory and data for two-choice decision tasks," *Neural Computation*, vol. 20, no. 4, pp. 873–922, 2008.  
[4] A. Diederich and J. R. Busemeyer, "Simple matrix methods for analyzing diffusion models of choice probability, choice response time, and simple response time," *Journal of Mathematical Psychology*, vol. 47, no. 3, pp. 304–322, 2003.  
[5] E. Fehr and A. Rangel, "Neuroeconomic foundations of economic choice—Recent advances," *Journal of Economic Perspectives*, vol. 25, no. 4, pp. 3–30, 2011.  
[6] D. Laibson, "Golden eggs and hyperbolic discounting," *The Quarterly Journal of Economics*, vol. 112, no. 2, pp. 443–478, 1997.  
[7] D. Prelec and G. Loewenstein, "The red and the black: Mental accounting of savings and debt," *Marketing Science*, vol. 17, no. 1, pp. 4–28, 1998.  
[8] A. Tversky and D. Kahneman, "Judgment under uncertainty: Heuristics and biases," *Science*, vol. 185, no. 4157, pp. 1124–1131, 1974.  
[9] W. J. Zhao, L. Walasek, and S. Bhatia, "Psychological mechanisms of loss aversion: A drift-diffusion decomposition," *Cognitive Psychology*, vol. 123, art. 101331, 2020.  
[10] T. Lengyel, "The conditional gambler's ruin problem with ties allowed," *Applied Mathematics Letters*, vol. 22, no. 3, pp. 351–355, 2009.  
[11] A. Gut, "The gambler's ruin problem with delays," *Statistics & Probability Letters*, vol. 83, no. 11, pp. 2549–2552, 2013.  
[12] I. Krajbich, D. Lu, C. Camerer, and A. Rangel, "The attentional drift-diffusion model extends to simple purchasing decisions," *Frontiers in Psychology*, vol. 3, art. 193, 2012.  
[13] C. Moser, S. Y. Schoenebeck, and P. Resnick, "Impulse buying: Design practices and consumer needs," in *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*, Glasgow, UK, 2019, pp. 1–15.  
[14] M. A. El-Shehawey, "Absorption probabilities for a random walk between two different absorbing barriers," *Journal of Physics A: Mathematical and General*, vol. 33, no. 49, pp. 9005–9013, 2000.  
[15] W. Feller, *An Introduction to Probability Theory and Its Applications*, vol. 1, 3rd ed. New York, NY, USA: John Wiley & Sons, 1968.  
[16] A. Gut, *Stopped Random Walks: Limit Theorems and Applications*, 2nd ed. New York, NY, USA: Springer, 2009.  
[17] J. L. Doob, *Stochastic Processes*. New York, NY, USA: John Wiley & Sons, 1953.  
[18] D. Williams, *Probability with Martingales*. Cambridge, UK: Cambridge University Press, 1991.  
[19] J. G. Kemeny and J. L. Snell, *Finite Markov Chains*. Princeton, NJ, USA: D. Van Nostrand, 1960.  
[20] J. L. Doob, "Conditional Brownian motion and the boundary limits of harmonic functions," *Bulletin de la Société Mathématique de France*, vol. 85, pp. 431–458, 1957.  
[21] W. A. Beyer and M. S. Waterman, "Symmetries for conditioned ruin problems," *Mathematics Magazine*, vol. 52, no. 1, pp. 21–25, 1979.  
[22] S. Redner, *A Guide to First-Passage Processes*. Cambridge, UK: Cambridge University Press, 2001.  
[23] F. Stern, "Conditional expectation of the duration in the classical ruin problem," *Mathematics Magazine*, vol. 48, no. 4, pp. 200–203, 1975.  
[24] S. M. Samuels, "The classical ruin problem with equal initial fortunes," *Mathematics Magazine*, vol. 48, no. 5, pp. 286–288, 1975.  
[25] G. Latouche and V. Ramaswami, *Introduction to Matrix Analytic Methods in Stochastic Modeling*. Philadelphia, PA, USA: SIAM, 1999.  
[26] D. R. Cox and H. D. Miller, *The Theory of Stochastic Processes*. London, UK: Chapman & Hall, 1965.  
[27] D. Kulkarni, D. Schmidt, and S.-K. Tsui, "Eigenvalues of tridiagonal pseudo-Toeplitz matrices," *Linear Algebra and its Applications*, vol. 297, no. 1–3, pp. 63–80, 1999.  
[28] W.-C. Yueh, "Eigenvalues of several tridiagonal matrices," *Applied Mathematics E-Notes*, vol. 5, pp. 66–74, 2005.  
[29] S. Noschese, L. Pasquini, and L. Reichel, "Tridiagonal Toeplitz matrices: Properties and novel applications," *Numerical Linear Algebra with Applications*, vol. 20, no. 2, pp. 302–326, 2013.  
[30] J. N. Darroch and E. Seneta, "On quasi-stationary distributions in absorbing discrete-time finite Markov chains," *Journal of Applied Probability*, vol. 2, no. 1, pp. 88–100, 1965.  
[31] W. Hoeffding, "Probability inequalities for sums of bounded random variables," *Journal of the American Statistical Association*, vol. 58, no. 301, pp. 13–30, 1963.  
[32] K. Azuma, "Weighted sums of certain dependent random variables," *Tohoku Mathematical Journal*, vol. 19, no. 3, pp. 357–367, 1967.  
[33] D. A. Freedman, "On tail probabilities for martingales," *The Annals of Probability*, vol. 3, no. 1, pp. 100–118, 1975.  
[34] R. Bogacz, E. Brown, J. Moehlis, P. Holmes, and J. D. Cohen, "The physics of optimal decision making: A formal analysis of models of performance in two-alternative forced-choice tasks," *Psychological Review*, vol. 113, no. 4, pp. 700–765, 2006.  
[35] P. L. Smith, "Stochastic dynamic models of response time and accuracy: A foundational primer," *Journal of Mathematical Psychology*, vol. 44, no. 3, pp. 408–463, 2000.  
[36] J. Drugowitsch, R. Moreno-Bote, A. K. Churchland, M. N. Shadlen, and A. Pouget, "The cost of accumulating evidence in perceptual decision making," *Journal of Neuroscience*, vol. 32, no. 11, pp. 3612–3628, 2012.  
[37] S. Tajima, J. Drugowitsch, and A. Pouget, "Optimal policy for value-based decision-making," *Nature Communications*, vol. 7, art. 12400, 2016.  
[38] G. E. Hawkins, B. U. Forstmann, E.-J. Wagenmakers, R. Ratcliff, and S. D. Brown, "Revisiting the evidence for collapsing boundaries and urgency signals in perceptual decision-making," *Journal of Neuroscience*, vol. 35, no. 6, pp. 2476–2484, 2015.  
[39] C. Voskuilen, R. Ratcliff, and P. L. Smith, "Comparing fixed and collapsing boundary versions of the diffusion model," *Journal of Mathematical Psychology*, vol. 73, pp. 59–79, 2016.  
[40] R. H. Thaler and C. R. Sunstein, *Nudge: Improving Decisions About Health, Wealth, and Happiness*. New Haven, CT, USA: Yale University Press, 2008.
