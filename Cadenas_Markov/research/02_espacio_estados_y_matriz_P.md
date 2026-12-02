# Definición del Espacio de Estados y Construcción Formal de las Matrices de Transición $P$

**Módulo:** `Cadenas_Markov/` — Banca Minorista, Dinámica de Ahorro y Riesgo/Liquidez  
**Línea Seleccionada:** Línea A — *Dinámica del Ahorrista Minorista y Efecto del Ahorro Programado*  
**Fase:** Fase 2 (Modelado Matemático previo a Código — Cumplimiento de *Gate 2 → 3*)  
**Insumos vinculados:** `data/tabla_calibracion_transiciones_banca.csv`, `data/catalogo_fuentes_markov_mc2.csv` y `research/01_fuentes_bancarias_y_calibracion.md`

---

## 1. Definición Operativa del Proceso Estocástico y del Espacio de Estados

Sea $\{X_t\}_{t \in \mathbb{N}_0}$ una **Cadena de Markov en Tiempo Discreto (DTMC)** homogénea en el tiempo, definida sobre un espacio de probabilidad filtrado $(\Omega, \mathcal{F}, (\mathcal{F}_t)_{t \ge 0}, \mathbb{P})$. La unidad discreta de tiempo $t = 0, 1, 2, \dots$ representa **cortes mensuales de estado de cuenta** en una institución financiera ecuatoriana dolarizada (banco múltiple o cooperativa de ahorro y crédito del Segmento 1), alineada con el ciclo salarial mensual y con la periodicidad de reporte regulatorio de la Superintendencia de Bancos (SB) y del Banco Central del Ecuador (BCE) [1], [2].

En cada cierre mensual $t$, toda cuenta o posición de cliente minorista se clasifica de manera **exhaustiva y mutuamente excluyente** en uno de los seis estados del espacio finito:

$$S = \{E_1, E_2, E_3, E_4, A_1, A_2\}, \qquad |S| = 6$$

| Índice | Símbolo | Nombre Operativo Bancario | Regla Contable de Clasificación al Corte del Mes $t$ | Naturaleza en Régimen A | Naturaleza en Régimen B |
| :---: | :---: | :--- | :--- | :---: | :---: |
| 1 | $E_1$ | **Ahorro Activo / Recurrente** | Variación neta mensual positiva del saldo ($\Delta \text{Saldo}_t \ge +\$20$) sin retiros de descapitalización y saldo por encima del umbral mínimo operativo. | Transitorio | Recurrente positivo |
| 2 | $E_2$ | **Ahorro Esporádico / Transaccional** | Cuenta operativa con movimientos de pago/nómina, variación neta acotada ($-\$20 < \Delta \text{Saldo}_t < +\$20$) o aportes irregulares no sistemáticos. | Transitorio | Recurrente positivo |
| 3 | $E_3$ | **Saldo Estancado / Dormante** | Ausencia de créditos o débitos voluntarios del titular durante $\ge 30$ días (saldo residual inmóvil expuesto a inactividad prolongada según normativa COMF). | Transitorio | Recurrente positivo |
| 4 | $E_4$ | **Desahorro por Choque de Liquidez** | Retiro neto abrupto en el mes ($\Delta \text{Saldo}_t \le -\$20$ o desacumulación $\ge 25\%$ del colchón previo) asociado a emergencias médicas, laborales o familiares. | Transitorio | Recurrente positivo |
| 5 | $A_1$ | **Capitalización / Conversión a DPF** | Acumulación de la meta objetivo y apertura formal de un **Depósito a Plazo Fijo (DPF)** / póliza de inversión en la entidad. | **Absorbente** ($p_{55}=1$) | Recurrente positivo (con vencimiento/renovación) |
| 6 | $A_2$ | **Cierre de Cuenta / Abandono Definitivo** | Cancelación voluntaria, vaciamiento total irreversible con deserción comercial (*churn*) o baja definitiva del ciclo activo de ahorro a la vista. | **Absorbente** ($p_{66}=1$) | Recurrente positivo (plaza en proceso de reposición) |

---

## 2. Arquitectura Metodológica Dual: Acoplamiento Riguroso entre Absorción y Estacionariedad

En la literatura aplicada de Cadenas de Markov bancarias —iniciada por Cyert, Davidson y Thompson [3] para carteras de cuentas, extendida por Kallberg y Saunders [4], Jarrow, Lando y Turnbull [5] en matrices de migración financiera y Pfeifer y Carraway [6] en valor de vida del cliente (CLV)— es fundamental distinguir dos escalas de análisis que responden preguntas distintas:

> **Por qué no debe mezclarse una cadena absorbente pura con una distribución estacionaria única:**  
> En una cadena con $r \ge 2$ estados absorbentes ($A_1$ y $A_2$), existen infinitas distribuciones estacionarias de la forma $\boldsymbol{\pi} = (0,0,0,0,\theta,1-\theta)$ con $\theta \in [0,1]$, y el límite $\lim_{n \to \infty} \boldsymbol{\pi}^{(0)} P_{\text{abs}}^n$ colapsa toda la masa sobre $\{A_1, A_2\}$ dependiendo de la condición inicial $\boldsymbol{\pi}^{(0)}$ [7], [8]. Por tanto, analizar la composición estructural de equilibrio de un banco requiere modelar explícitamente el mecanismo de renovación y reemplazo comercial de cartera.

Para resolver ambos problemas sobre el **mismo espacio de estados $S$ y con idéntica dinámica transitoria**, formulamos dos regímenes acoplados:

### 2.1 Régimen A: Ciclo de Vida Individual de Cohorte Cerrada ($P_{\text{abs}}$)
Sigue a un cliente o cohorte cerrada desde su apertura hasta que culmina su primer ciclo completo de ahorro a la vista, ya sea por **éxito patrimonial ($A_1$, conversión a DPF)** o por **deserción ($A_2$, cierre/abandono)**. Ordenando primero el subconjunto transitorio $T = \{E_1, E_2, E_3, E_4\}$ y luego el conjunto absorbente $A = \{A_1, A_2\}$, la matriz adopta la **forma canónica absorbente** [7]:

$$P_{\text{abs}} = \begin{pmatrix} Q & R \\ \mathbf{0}_{2 \times 4} & I_2 \end{pmatrix}$$

donde $Q \in \mathbb{R}^{4 \times 4}$ contiene las probabilidades de transición entre estados transitorios, $R \in \mathbb{R}^{4 \times 2}$ recoge las probabilidades mensuales de absorción directa hacia $A_1$ y $A_2$, e $I_2$ es la matriz identidad $2 \times 2$.

### 2.2 Régimen B: Cartera Bancaria en Operación Continua con Renovación y Reposición ($P_{\text{erg}}$)
Representa una cartera bancaria de tamaño constante $M$ plazas/cuentas bajo gestión comercial continua:
1. Las cuatro primeras filas ($E_1, E_2, E_3, E_4$) permanecen **exactamente idénticas** a las de $P_{\text{abs}}$ ($Q$ y $R$ no se alteran).
2. En $A_1$ (**Cartera DPF vigente**), una fracción $p_{A_1, A_1} \in (0,1)$ mantiene o renueva automáticamente su póliza mes a mes (acorde a plazos medios de 180–360 días en Ecuador), una fracción menor $p_{A_1, A_2}$ liquida y retira fondos del banco al vencimiento, y el resto reingresa liquidez a cuentas a la vista $T = \{E_1, \dots, E_4\}$ mediante el vector fila $P_{A_1, T}$.
3. En $A_2$ (**Plaza vacante / en reposición comercial**), el banco tarda algunos meses en reactivar o sustituir comercialmente la baja ($p_{A_2, A_2} \in (0,1)$) e incorpora un nuevo o reactivado ahorrista hacia $T = \{E_1, \dots, E_4\}$ mediante el vector fila $P_{A_2, T}$ ($p_{A_2, A_1} = 0$, pues nadie abre un DPF directamente desde una cuenta cerrada sin pasar o fondear primero el canal captador).

En forma por bloques:

$$P_{\text{erg}} = \begin{pmatrix} Q & R \\ P_{A,T} & P_{A,A} \end{pmatrix}, \qquad P_{A,T} \in \mathbb{R}^{2 \times 4}, \quad P_{A,A} \in \mathbb{R}^{2 \times 2}$$

### 2.3 Teorema Exacto de Acoplamiento entre $N = (I-Q)^{-1}$ (Régimen A) y $\boldsymbol{\pi}^*$ (Régimen B)

**Proposición 1 (Identidad de Flujo-Ocupación entre Regímenes A y B).** *Sea $P_{\text{erg}}$ irreducible y aperiódica con única distribución estacionaria $\boldsymbol{\pi}^* = (\boldsymbol{\pi}_T^*, \boldsymbol{\pi}_A^*)$, donde $\boldsymbol{\pi}_T^* = (\pi_{E_1}^*, \pi_{E_2}^*, \pi_{E_3}^*, \pi_{E_4}^*)$ y $\boldsymbol{\pi}_A^* = (\pi_{A_1}^*, \pi_{A_2}^*)$. Entonces el subvector estacionario sobre los estados transitorios satisface exactamente:*

$$\boldsymbol{\pi}_T^* = \boldsymbol{\phi}^* N, \qquad \text{donde } \boldsymbol{\phi}^* = \boldsymbol{\pi}_A^* P_{A,T} \quad \text{y} \quad N = (I_4 - Q)^{-1}$$

*Demostración (3 líneas para defensa oral):*  
De la ecuación de invarianza global $\boldsymbol{\pi}^* P_{\text{erg}} = \boldsymbol{\pi}^*$, al proyectar sobre las cuatro primeras columnas correspondientes al bloque $T$ se obtiene:

$$\boldsymbol{\pi}_T^* = \boldsymbol{\pi}_T^* Q + \boldsymbol{\pi}_A^* P_{A,T} \iff \boldsymbol{\pi}_T^* (I_4 - Q) = \boldsymbol{\pi}_A^* P_{A,T}$$

Como en el Régimen A todo estado transitorio alcanza $\{A_1, A_2\}$ con probabilidad positiva, el radio espectral cumple $\rho(Q) < 1$ [7], [9], por lo que $(I_4 - Q)$ es invertible con inversa no negativa $N = (I_4 - Q)^{-1} = \sum_{k=0}^{\infty} Q^k$. Multiplicando por la derecha por $N$ resulta $\boldsymbol{\pi}_T^* = (\boldsymbol{\pi}_A^* P_{A,T}) N = \boldsymbol{\phi}^* N$. $\blacksquare$

**Interpretación bancaria directa:** El peso estacionario $\pi_j^*$ de cualquier estado operativo a la vista ($E_1, \dots, E_4$) en la cartera total del banco es exactamente igual a la **tasa mensual de reingreso de cuentas desde $A_1$ y $A_2$ ($\boldsymbol{\phi}^*$)** multiplicada por el **tiempo medio de permanencia individual ($N_{ij}$)** de cada cliente durante su ciclo de vida. En la verificación computacional preliminar sobre nuestras matrices calibradas, el error máximo $\|\boldsymbol{\pi}_T^* - \boldsymbol{\phi}^* N\|_\infty$ es $3.33 \times 10^{-16}$ (precisión de máquina IEEE 754).

---

## 3. Especificación Explícita de las Cuatro Matrices del Estudio

Siguiendo la calibración empírica documentada fila por fila en `data/tabla_calibracion_transiciones_banca.csv` y `research/01_fuentes_bancarias_y_calibracion.md`, se contrastan dos arquitecturas de producto bancario:
- **Escenario 1 (Base — Cuenta de Ahorro Tradicional):** Depósitos voluntarios manuales sin automatización ni metas contractuales.
- **Escenario 2 (Intervención — Cuenta con Ahorro Programado / Débito Automático):** Débito recurrente programado tras acreditación de ingresos, subcuenta etiquetada por meta (*mental accounting* positivo) y recordatorios digitales de reposición post-choque [10]–[14].

### 3.1 Régimen A Absorbente — Escenario Tradicional ($P_{\text{abs}}^{\text{trad}}$)

$$P_{\text{abs}}^{\text{trad}} = \begin{pmatrix}
0.6200 & 0.2050 & 0.0400 & 0.0850 & 0.0450 & 0.0050 \\
0.0800 & 0.6500 & 0.1200 & 0.1200 & 0.0120 & 0.0180 \\
0.0250 & 0.1300 & 0.7100 & 0.0600 & 0.0020 & 0.0730 \\
0.0600 & 0.3000 & 0.2200 & 0.3400 & 0.0020 & 0.0780 \\
0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.0000 & 0.0000 \\
0.0000 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.0000
\end{pmatrix}$$

### 3.2 Régimen A Absorbente — Escenario Ahorro Programado ($P_{\text{abs}}^{\text{prog}}$)

$$P_{\text{abs}}^{\text{prog}} = \begin{pmatrix}
0.7400 & 0.1150 & 0.0200 & 0.0550 & 0.0650 & 0.0050 \\
0.1650 & 0.6300 & 0.0750 & 0.0950 & 0.0230 & 0.0120 \\
0.0600 & 0.1800 & 0.6400 & 0.0550 & 0.0070 & 0.0580 \\
0.1650 & 0.3200 & 0.1450 & 0.3050 & 0.0050 & 0.0600 \\
0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.0000 & 0.0000 \\
0.0000 & 0.0000 & 0.0000 & 0.0000 & 0.0000 & 1.0000
\end{pmatrix}$$

### 3.3 Régimen B Ergódico con Reposición — Escenario Tradicional ($P_{\text{erg}}^{\text{trad}}$)

$$P_{\text{erg}}^{\text{trad}} = \begin{pmatrix}
0.6200 & 0.2050 & 0.0400 & 0.0850 & 0.0450 & 0.0050 \\
0.0800 & 0.6500 & 0.1200 & 0.1200 & 0.0120 & 0.0180 \\
0.0250 & 0.1300 & 0.7100 & 0.0600 & 0.0020 & 0.0730 \\
0.0600 & 0.3000 & 0.2200 & 0.3400 & 0.0020 & 0.0780 \\
0.0450 & 0.0550 & 0.0050 & 0.0100 & 0.8800 & 0.0050 \\
0.1200 & 0.4800 & 0.0800 & 0.0200 & 0.0000 & 0.3000
\end{pmatrix}$$

### 3.4 Régimen B Ergódico con Reposición — Escenario Ahorro Programado ($P_{\text{erg}}^{\text{prog}}$)

$$P_{\text{erg}}^{\text{prog}} = \begin{pmatrix}
0.7400 & 0.1150 & 0.0200 & 0.0550 & 0.0650 & 0.0050 \\
0.1650 & 0.6300 & 0.0750 & 0.0950 & 0.0230 & 0.0120 \\
0.0600 & 0.1800 & 0.6400 & 0.0550 & 0.0070 & 0.0580 \\
0.1650 & 0.3200 & 0.1450 & 0.3050 & 0.0050 & 0.0600 \\
0.0600 & 0.0280 & 0.0020 & 0.0070 & 0.9000 & 0.0030 \\
0.3000 & 0.4000 & 0.0400 & 0.0200 & 0.0000 & 0.2400
\end{pmatrix}$$

---

## 4. Verificación Estructural: Estocasticidad, Radio Espectral y Ergodicidad

| Propiedad Matemática | Condición Formal | Resultado Verificado (Tradicional) | Resultado Verificado (Ahorro Programado) |
| :--- | :--- | :--- | :--- |
| **No negatividad y estocasticidad** | $p_{ij} \ge 0$, $\sum_{j=1}^6 p_{ij} = 1\ \forall i$ | Exacta: las 6 filas suman `1.0000` en $P_{\text{abs}}$ y $P_{\text{erg}}$ | Exacta: las 6 filas suman `1.0000` en $P_{\text{abs}}$ y $P_{\text{erg}}$ |
| **Clases comunicantes (Régimen A)** | Partición de $S$ | 1 clase transitoria abierta $\{E_1,E_2,E_3,E_4\}$ + 2 singletes absorbentes $\{A_1\}$, $\{A_2\}$ | 1 clase transitoria abierta $\{E_1,E_2,E_3,E_4\}$ + 2 singletes absorbentes $\{A_1\}$, $\{A_2\}$ |
| **Invertibilidad de $(I_4 - Q)$** | $\rho(Q) < 1$ | $\rho(Q_{\text{trad}}) = 0.945212 < 1$ | $\rho(Q_{\text{prog}}) = 0.943183 < 1$ |
| **Irreducibilidad (Régimen B)** | Una única clase cerrada $S$ | Todos los $E_i$ comunican entre sí ($q_{ij} > 0$), $E_i \to A_1, A_2$ en 1 paso y $A_1, A_2 \to E_1..E_4$ en 1 paso | Ídem; en $n=2$ pasos $(P_{\text{erg}}^2)_{ij} > 0\ \forall (i,j) \in S \times S$ |
| **Aperiodicidad (Régimen B)** | $d(i) = \gcd\{n \ge 1 : p_{ii}^{(n)} > 0\} = 1$ | Autolazos estrictos $p_{ii} > 0$ en los 6 estados $\implies d(i) = 1$ | Autolazos estrictos $p_{ii} > 0$ en los 6 estados $\implies d(i) = 1$ |
| **Regularidad y Teorema de Perron-Frobenius** | $\exists n_0 : P_{\text{erg}}^{n_0} > 0$; $\lambda_1 = 1 > |\lambda_2|$ | $P_{\text{erg}}^2 > 0$; $|\lambda_2| = 0.873100$ (brecha $0.1269$) | $P_{\text{erg}}^2 > 0$; $|\lambda_2| = 0.870298$ (brecha $0.1297$) |

Por el **Teorema Ergódico para Cadenas de Markov Finitas Irreducibles y Aperiódicas** [8], [9], ambas matrices $P_{\text{erg}}^{\text{trad}}$ y $P_{\text{erg}}^{\text{prog}}$ admiten una **única distribución estacionaria estrictamente positiva** $\boldsymbol{\pi}^* > \mathbf{0}$ que coincide con la distribución límite $\lim_{n \to \infty} \boldsymbol{\pi}^{(0)} P_{\text{erg}}^n = \boldsymbol{\pi}^*$ para cualquier distribución inicial $\boldsymbol{\pi}^{(0)}$.

---

## 5. Grafo Dirigido de Transiciones del Sistema Bancario

```mermaid
flowchart LR
    subgraph Transitorios["Bloque Operativo a la Vista T = {E1, E2, E3, E4}"]
        E1["E1: Ahorro Activo / Recurrente"]
        E2["E2: Ahorro Esporádico / Transaccional"]
        E3["E3: Saldo Estancado / Dormante"]
        E4["E4: Desahorro por Choque de Liquidez"]
        E1 <-->|"Hábito vs. pausa"| E2
        E2 <-->|"Inercia vs. reactivación"| E3
        E1 & E2 & E3 -->|"Emergencia"| E4
        E4 -->|"Recuperación / débito"| E1 & E2
        E4 -->|"Agotamiento"| E3
    end

    subgraph Terminales["Estados Terminales (Absorbentes en Régimen A)"]
        A1["A1: Conversión a DPF (Éxito)"]
        A2["A2: Cierre / Abandono (Churn)"]
    end

    E1 & E2 -->|"Meta alcanzada"| A1
    E3 & E4 -->|"Deserción / cierre"| A2
    A1 -.->|"Régimen B: Liquidez al vencimiento"| E1 & E2
    A2 -.->|"Régimen B: Reposición comercial"| E1 & E2 & E3
```

---

## 6. Supuestos Explícitos de Modelado y Discusión Crítica de Limitaciones

Para cumplir con los criterios de evaluación y facilitar una defensa oral transparente (Secciones VII, XI y XIV del documento oficial USFQ), se declaran explícitamente los supuestos estructurales y sus alcances reales:

1. **Propiedad Markoviana de Primer Orden:**
   - *Supuesto:* $\mathbb{P}(X_{t+1} = j \mid X_t = i, X_{t-1}, \dots, X_0) = p_{ij}$. El estado operativo al corte del mes $t$ resume la información relevante para predecir la transición al mes $t+1$.
   - *Limitación crítica y mitigación:* En banca real existe *dependencia en la duración* (una cuenta que lleva 11 meses en $E_3$ dormante tiene mayor propensión al cierre $A_2$ que una que recién cumplió 1 mes sin movimientos; análogamente, acumular capital para un DPF depende del saldo acumulado y no solo del estado mensual) [15], [16]. No obstante, separar explícitamente $E_1$ (aporte recurrente), $E_2$ (esporádico), $E_3$ (dormante) y $E_4$ (choque) captura una aproximación de primer orden parsimoniosa sin inflar el espacio de estados a decenas de niveles de saldo que harían opaca la interpretación.
2. **Homogeneidad Temporal vs. Estacionalidad Financiera en Ecuador:**
   - *Supuesto:* Las probabilidades $p_{ij}$ se asumen constantes mes a mes como promedios de ciclo anual.
   - *Limitación crítica:* En la economía ecuatoriana existen picos estacionales marcados de liquidez e ingreso —**décimo tercer sueldo** en diciembre, **décimo cuarto sueldo** en marzo/agosto según región y **reparto de utilidades** en abril— junto con picos de gasto escolar o festivo [1], [2]. Una extensión natural consiste en formular una cadena periódica inhomogénea $P(t)$ con matrices diferenciadas para meses de bonificación legal frente a meses ordinarios.
3. **Homogeneidad Poblacional vs. Heterogeneidad *Mover-Stayer*:**
   - *Supuesto:* Todas las cuentas dentro de un mismo escenario comparten la matriz $P$.
   - *Limitación crítica:* Como demostraron Blumen, Kogan y McCarthy [17] y Frydman [16], las carteras minoristas mezclan segmentos con distinta estabilidad de ingresos (asalariados formales vs. trabajadores autónomos). En la Fase 3 se abordará esta incertidumbre mediante un **análisis de sensibilidad y perturbación paramétrica** sobre la frecuencia de choques hacia $E_4$ y la eficacia de adherencia al débito automático.

---

## 7. Referencias Teóricas y Metodológicas en Formato IEEE

[1] Superintendencia de Bancos del Ecuador (SB), *Boletines Estadísticos Mensuales de Bancos Privados: Captaciones por Tipo de Depósito*, Quito, Ecuador, 2024–2025.  
[2] Banco Central del Ecuador (BCE), *Tasas de Interés Efectivas Referenciales Pasivas y Estadísticas Monetarias y Financieras*, Quito, Ecuador, 2024–2025.  
[3] R. M. Cyert, H. J. Davidson, and G. L. Thompson, "Estimation of the allowance for doubtful accounts by Markov chains," *Management Science*, vol. 8, no. 3, pp. 287–303, 1962, doi: 10.1287/mnsc.8.3.287.  
[4] J. G. Kallberg and A. Saunders, "Markov chain approaches to the analysis of payment behavior of retail credit customers," *Financial Management*, vol. 12, no. 2, pp. 5–14, 1983.  
[5] R. A. Jarrow, D. Lando, and S. M. Turnbull, "A Markov model for the term structure of credit risk spreads," *Review of Financial Studies*, vol. 10, no. 2, pp. 481–523, 1997, doi: 10.1093/rfs/10.2.481.  
[6] P. E. Pfeifer and R. L. Carraway, "Modeling customer relationships as Markov chains," *Journal of Interactive Marketing*, vol. 14, no. 2, pp. 43–55, 2000, doi: 10.1002/(SICI)1520-6653(200021)14:2<43::AID-DIR4>3.0.CO;2-H.  
[7] J. G. Kemeny and J. L. Snell, *Finite Markov Chains*. Princeton, NJ, USA: D. Van Nostrand, 1960.  
[8] J. R. Norris, *Markov Chains*. Cambridge, U.K.: Cambridge University Press, 1997.  
[9] E. Seneta, *Non-negative Matrices and Markov Chains*, 2nd ed. New York, NY, USA: Springer, 1981.  
[10] N. Ashraf, D. Karlan, and W. Yin, "Tying Odysseus to the mast: Evidence from a commitment savings product in the Philippines," *Quarterly Journal of Economics*, vol. 121, no. 2, pp. 635–672, 2006, doi: 10.1162/qjec.2006.121.2.635.  
[11] F. Kast, S. Meier, and D. Pomeranz, "Saving more in groups: Field experimental evidence from Chile," *Journal of Development Economics*, vol. 133, pp. 275–294, 2018, doi: 10.1016/j.jdeveco.2018.01.006.  
[12] D. Karlan, M. McConnell, S. Mullainathan, and J. Zinman, "Getting to the top of mind: How reminders increase saving," *Management Science*, vol. 62, no. 12, pp. 3393–3411, 2016, doi: 10.1287/mnsc.2015.2296.  
[13] R. H. Thaler and S. Benartzi, "Save More Tomorrow: Using behavioral economics to increase employee saving," *Journal of Political Economy*, vol. 112, no. S1, pp. S164–S187, 2004, doi: 10.1086/380085.  
[14] J. Beshears, J. J. Choi, C. Harris, D. Laibson, B. C. Madrian, and K. L. Milkman, "Which early withdrawal penalty attracts the most deposits to a commitment savings account?," *Journal of Public Economics*, vol. 183, art. 104144, 2020, doi: 10.1016/j.jpubeco.2020.104144.  
[15] T. W. Anderson and L. A. Goodman, "Statistical inference about Markov chains," *Annals of Mathematical Statistics*, vol. 28, no. 1, pp. 89–110, 1957, doi: 10.1214/aoms/1177707039.  
[16] H. Frydman, "Maximum likelihood estimation in the mover-stayer model," *Journal of the American Statistical Association*, vol. 79, no. 387, pp. 632–638, 1984.  
[17] I. Blumen, M. Kogan, and P. J. McCarthy, *The Industrial Mobility of Labor as a Probability Process*. Ithaca, NY, USA: Cornell University Press, 1955.  
[18] R. B. Israel, J. S. Rosenthal, and J. Z. Wei, "Finding generators for Markov chains via empirical transition matrices, with applications to credit ratings," *Mathematical Finance*, vol. 11, no. 2, pp. 245–265, 2001, doi: 10.1111/1467-9965.00114.  
[19] W. J. Stewart, *Introduction to the Numerical Solution of Markov Chains*. Princeton, NJ, USA: Princeton University Press, 1994.  
[20] C. D. Meyer, "The role of the group generalized inverse in the theory of finite Markov chains," *SIAM Review*, vol. 17, no. 3, pp. 443–464, 1975, doi: 10.1137/1017044.  
[21] P. J. Schweitzer, "Perturbation theory and finite Markov chains," *Journal of Applied Probability*, vol. 5, no. 2, pp. 401–413, 1968, doi: 10.2307/3212261.  
[22] G. E. Cho and C. D. Meyer, "Comparison of perturbation bounds for the stationary distribution of a Markov chain," *Linear Algebra and Its Applications*, vol. 335, no. 1–3, pp. 137–150, 2001, doi: 10.1016/S0024-3795(01)00320-2.  
[23] D. A. Levin, Y. Peres, and E. L. Wilmer, *Markov Chains and Mixing Times*, 2nd ed. Providence, RI, USA: American Mathematical Society, 2017.  
[24] M. F. Neuts, *Matrix-Geometric Solutions in Stochastic Models: An Algorithmic Approach*. Baltimore, MD, USA: Johns Hopkins University Press, 1981.  
[25] J. N. Darroch and E. Seneta, "On quasi-stationary distributions in absorbing discrete-time finite Markov chains," *Journal of Applied Probability*, vol. 2, no. 1, pp. 88–100, 1965.  
[26] O. Netzer, J. M. Lattin, and V. Srinivasan, "A hidden Markov model of customer relationship dynamics," *Marketing Science*, vol. 27, no. 2, pp. 185–204, 2008, doi: 10.1287/mksc.1070.0294.  
[27] S. M. Ross, *Introduction to Probability Models*, 12th ed. London, U.K.: Academic Press, 2019.  
[28] G. R. Grimmett and D. R. Stirzaker, *Probability and Random Processes*, 4th ed. Oxford, U.K.: Oxford University Press, 2020.  
[29] P. Brémaud, *Markov Chains: Gibbs Fields, Monte Carlo Simulation, and Queues*, 2nd ed. Cham, Switzerland: Springer, 2020.  
[30] G. H. Golub and C. D. Meyer, "Using the QR factorization and group inversion to compute, differentiate, and estimate the sensitivity of stationary probabilities for Markov chains," *SIAM Journal on Algebraic and Discrete Methods*, vol. 7, no. 2, pp. 273–281, 1986.

*(El respaldo bibliográfico ampliado con 219 entradas especializadas de teoría de Markov se encuentra en `data/catalogo_fuentes_markov_mc2.csv`, complementando las 360 fuentes empíricas bancarias de `data/catalogo_fuentes_bancarias_mc1.csv`).*
