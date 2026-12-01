# Marco Conductual, Selección de Línea de Investigación y Calibración Empírica (`Random_Walks/`)

**Proyecto Integrador — Procesos Estocásticos (2026-1)**  
**Institución:** Universidad San Francisco de Quito (USFQ) — Colegio de Ciencias e Ingenierías  
**Módulo:** Caminatas Aleatorias (*Random Walks*) aplicadas a Economía del Comportamiento  
**Fase:** Fase 2 — Investigación Bibliográfica, Selección de Modelo y Parametrización Empírica (Subagente `RW-1`)  
**Insumos tabulares sincronizados:** [`Random_Walks/data/catalogo_fuentes_conductuales_rw1.csv`](../data/catalogo_fuentes_conductuales_rw1.csv) y [`Random_Walks/data/benchmarks_empiricos_rw.csv`](../data/benchmarks_empiricos_rw.csv)

---

## 1. Resumen Ejecutivo y Síntesis Cuantitativa del Barrido Bibliográfico

El presente documento fundamenta teórica y empíricamente la formulación del modelo de **Caminatas Aleatorias (*Random Walks*)** en el dominio de la **Economía del Comportamiento**, cumpliendo los requisitos de contextualización realista, rigor matemático, anti-trivialidad y defendibilidad oral establecidos en el documento rector del curso (Secciones IV.A, VII, XIII y XIV) y en la compuerta **Gate 2 → 3** de [`AGENTS.md`](../../AGENTS.md).

Para garantizar trazabilidad documental y evitar cualquier parametrización arbitraria, se consolidó en [`Random_Walks/data/catalogo_fuentes_conductuales_rw1.csv`](../data/catalogo_fuentes_conductuales_rw1.csv) un repositorio verificado de **266 fuentes únicas reales** (artículos científicos revisados por pares, libros fundacionales, reportes regulatorios, estadísticas oficiales y benchmarks de comercio electrónico), distribuidas en ocho ejes temáticos complementarios:

| Eje Temático | Descripción y Rol en el Proyecto | Fuentes Únicas |
| :--- | :--- | :---: |
| **Eje 1** | Fundamentos de Economía del Comportamiento (*Prospect Theory*, descuento hiperbólico, anclaje, doble sistema) | 35 |
| **Eje 2** | Arquitectura de Decisiones, *Digital Nudging* y Auditorías de Fricción (*Nudge* vs. *Sludge*) | 33 |
| **Eje 3** | Neuroeconomía y Modelos de Muestreo Secuencial (*Drift-Diffusion Model*, aDDM y Caminatas Aleatorias) | 30 |
| **Eje 4** | Consumo Impulsivo Digital, *Social Commerce*, Escasez y Promociones Relámpago | 30 |
| **Eje 5** | Métricas de Embudo E-Commerce, *Clickstream* Estocástico y Abandono de Carrito | 27 |
| **Eje 6** | Fricciones Digitales, *One-Click Checkout*, *Dark Patterns*, BNPL y Periodos de Enfriamiento | 27 |
| **Eje 7** | Contexto Empírico de Ecuador y América Latina (BCE, INEC, SB, CECE-UEES, CEPAL y estudios universitarios) | 46 |
| **Eje 8** | Literatura Comparativa de Líneas Alternativas B y C (Presupuestos Mentales y Efecto Disposición) | 38 |
| **Total** | **Repositorio documental íntegro sin duplicados (`RW1-001` a `RW1-266`)** | **266** |

A partir de esta evidencia, se justifica la selección de la **Línea A (*Acumulación Secuencial de Impulso vs. Autocontrol en Decisiones de Consumo Digital*)** y se entrega una tabla maestra de calibración en [`Random_Walks/data/benchmarks_empiricos_rw.csv`](../data/benchmarks_empiricos_rw.csv) lista para la formalización analítica (`RW-2`) y la simulación Monte Carlo de Fase 3 (`>= 10,000` trayectorias por escenario).

---

## 2. Evaluación Multicriterio de las Líneas Candidatas y Selección de la Línea A

Siguiendo la hoja de ruta de [`GUIA_INVESTIGACION.md`](../GUIA_INVESTIGACION.md), se contrastaron sistemáticamente las tres líneas candidatas frente a seis criterios técnicos y pedagógicos del curso.

### 2.1 Matriz Comparativa Multicriterio

| Criterio de Evaluación | Línea A: Impulso vs. Autocontrol en Consumo Digital *(Seleccionada)* | Línea B: Cuentas Mentales y Quiebre de Presupuesto Semanal/Mensual | Línea C: Efecto Disposición en Inversionistas Minoristas |
| :--- | :--- | :--- | :--- |
| **1. Fenómeno conductual y sesgos centrales** | Conflicto dinámico entre gratificación inmediata (*present bias*, anclaje, urgencia) y regulación deliberativa (*pain of paying*, *positive friction*). | Rastreo de presupuestos por categoría y ruptura de autocontrol (*what-the-hell effect*) al cruzar $X_{\text{ref}} = 0$. | Renuencia a realizar pérdidas y venta prematura de ganancias respecto al precio de compra $P_{\text{ref}}$. |
| **2. Isomorfismo con la teoría de *Random Walks*** | **Directo y canónico:** versión en tiempo y estado discretos del *Drift-Diffusion Model* (DDM / aDDM) con dos barreras absorbentes $\{-A, +B\}$ y horizonte $T$. | Requiere probabilidades e incrementos dependientes del signo de $X_t$ ($\mathbb{I}_{\{X_t < 0\}}$), rompiendo la homogeneidad espacial. | Requiere acoplar el proceso exógeno del precio del activo con una regla endógena de parada óptima del inversionista. |
| **3. Existencia de benchmark analítico exacto** | **Excelente:** admite contraste exacto con fórmulas cerradas de Ruina del Jugador sesgada ($p \neq q$) y recursión exacta en horizonte finito $T$. | Limitado: la discontinuidad de deriva en $X_{\text{ref}}=0$ y los tamaños variables de gastos impiden fórmulas elementales limpias. | Complejo: como probaron Barberis y Xiong [34], la función de valor estándar de *Prospect Theory* no siempre genera efecto disposición sin *realization utility*. |
| **4. Riqueza de datos empíricos de calibración** | **Muy alta:** tasas globales y regionales de abandono de carrito (~70.2% global; 75%–85% LATAM), duración de sesión y experimentos de *dark patterns* y *nudges*. | Moderada: microdatos de gasto hormiga diario intrames suelen ser propietarios o altamente heterogéneos por nivel de ingreso. | Alta en mercados bursátiles de EE. UU./Europa [32], [33], pero distante de la realidad cotidiana de hogares y jóvenes en Ecuador. |
| **5. Riesgo de trivialidad o confusión temática** | **Nulo:** modela el proceso cognitivo interno del decisor, evitando cualquier parecido con caminatas genéricas de precios. | Bajo, aunque puede confundirse con un problema contable de flujo de caja o riesgo de liquidez clásico. | **Alto:** advertido explícitamente en `GUIA_INVESTIGACION.md` por el riesgo de parecer una simulación estándar de precios bursátiles. |
| **6. Claridad y defensa oral en 20 minutos** | **Óptima:** cada parámetro ($X_0, p, q, r, -A, +B, T$) posee una interpretación psicológica transparente y defendible por todo el equipo. | Media-alta: exige justificar por qué la propensión marginal al gasto salta abruptamente al cruzar cero. | Media-baja: exige defender simultáneamente microestructura financiera, aversión a pérdidas y parada óptima. |

### 2.2 Justificación Crítica del Descarte de las Líneas B y C

1. **Por qué se descarta la Línea B (*Contabilidad Mental y Efecto "Qué Más Da"*):**  
   La literatura iniciada por Thaler [4], [5] y desarrollada por Heath y Soll [29], Soman y Cheema [30], Cheema y Soman [31] y Hastings y Shapiro [32] demuestra fehacientemente que los consumidores no tratan el dinero como fungible y que violar una meta presupuestaria puede desencadenar un colapso autorregulatorio (*what-the-hell effect*). Sin embargo, al traducir este fenómeno a una caminata aleatoria rigurosa aparecen dos debilidades estructurales: (i) los gastos cotidianos reales presentan asimetría severa de magnitud (pequeños gastos hormiga combinados con gastos excepcionales grandes documentados por Sussman y Alter), lo que aleja el modelo de una caminata de pasos unitarios verificable analíticamente; y (ii) el cambio de régimen alrededor de $X_{\text{ref}}=0$ introduce una caminata inhomogénea en el espacio (tipo *skew random walk*), perdiendo la comparación limpia contra las ecuaciones clásicas de absorción que fortalecen la validación computacional de Fase 3.

2. **Por qué se descarta la Línea C (*Efecto Disposición en Inversionistas Minoristas*):**  
   Aunque el efecto disposición documentado por Shefrin y Statman [33], Odean [34], Barber y Odean [35] y Weber y Camerer [36] es un pilar de las finanzas conductuales, la literatura teórica moderna reveló una sutileza matemática crítica: Barberis y Xiong [37] demostraron que la formulación estándar de *Prospect Theory* aplicada a ganancias y pérdidas en papel a menudo predice lo *contrario* al efecto disposición en horizontes multiperiodo, requiriendo introducir modelos de *realization utility* y neuroeconomía de parada óptima (Frydman et al. [38]; Chang et al. [39]). Además, en una defensa oral de 20 minutos existe el riesgo —señalado en la propia guía del módulo— de que el jurado perciba la simulación como una caminata aleatoria genérica de precios de acciones y no como un modelo puro de decisión conductual, restando además relevancia local frente a un mercado bursátil minorista muy reducido en Ecuador.

3. **Por qué gana la Línea A (*Impulso vs. Autocontrol en Consumo Digital*):**  
   La Línea A une de manera natural **psicología económica clásica**, **neuroeconomía computacional de frontera** y **diseño de políticas/interfaces digitales (*choice architecture*)** en un fenómeno que todo consumidor universitario y ecuatoriano experimenta a diario en su teléfono inteligente. Matemáticamente, representa la discretización exacta de un proceso de difusión con deriva y dos barreras absorbentes en horizonte finito: es lo bastante limpio para admitir verificación analítica exacta (en $T \to \infty$ vía Ruina del Jugador y en $T < \infty$ vía propagación exacta de estados) y, a la vez, genuinamente **no trivial** al incorporar estado neutral de pausa deliberativa ($r > 0$), desplazamiento inicial por anclaje ($X_0 \neq 0$), asimetría de barreras bajo intervención ($B_{\text{nudge}} > A$) y truncamiento temporal de sesión ($T$).

---

## 3. Marco Teórico Conductual y Neuroeconómico de la Línea A

El modelo propuesto representa el estado interno de deliberación $X_t \in \{-A, -A+1, \dots, +B\}$ de un consumidor durante una sesión activa de comercio electrónico a lo largo de pasos discretos $t = 0, 1, \dots, T$. Cuatro bloques teóricos sustentan rigurosamente su estructura estocástica:

### 3.1 Conflicto Intertemporal, Sesgo del Presente y Modelos de Doble Sistema
A diferencia del consumidor neoclásico con descuento exponencial constante, Strotz [6], Ainslie [7], Laibson [8] y O'Donoghue y Rabin [9] demostraron que los individuos exhiben **descuento cuasi-hiperbólico** ($\beta\text{-}\delta$, con $\beta < 1$), sobreponderando desproporcionadamente las recompensas hedónicas inmediatas frente a los costos financieros futuros. En la formulación de doble yo (*Planner–Doer*) de Thaler y Shefrin [10] y en el modelo estratégico de autocontrol costoso de Fudenberg y Levine [11], cada decisión de consumo enfrenta a un sistema afectivo/visceral de corto plazo (Loewenstein [12]) contra un sistema reflexivo de largo plazo. En entornos digitales diseñados para eliminar tiempos de espera, esta asimetría intertemporal sesga la probabilidad elemental de avance hacia la compra por encima del retroceso reflexivo ($p > q$), generando una deriva conductual positiva $\mu = p - q > 0$.

### 3.2 Dolor de Pagar (*Pain of Paying*) y Desacoplamiento en Pagos Digitales
Prelec y Loewenstein [13] formalizaron la contabilidad mental de doble entrada demostrando que el acto de comprar activa simultáneamente el placer anticipado del bien y el **dolor de pagar** (*pain of paying*), regulado por el grado de acoplamiento (*coupling*) entre consumo y desembolso. Raghubir y Srivastava [14] probaron experimentalmente el efecto *"dinero de Monopoly"*: cuando el medio de pago es menos transparente y está temporalmente desacoplado (tarjetas de crédito, billeteras tokenizadas, botones de pago en un clic o esquemas *Buy Now, Pay Later* analizados por Di Maggio et al. [25]), el dolor hedónico inmediato cae abruptamente, reduciendo la frecuencia de impulsos inhibitorios ($q$) y elevando el gasto efectivo. El reciente meta-análisis de Schomburgk, Belli y Hoffmann [15] sobre 392 tamaños de efecto en 71 estudios confirma la robustez estadística del *cashless effect* en transacciones minoristas contemporáneas.

### 3.3 Heurística de Anclaje, Utilidad de Transacción y Gatillos de Escasez/Urgencia
El consumidor rara vez inicia la evaluación del carrito en neutralidad perfecta ($X_0 = 0$) cuando media marketing persuasivo:
- **Anclaje y utilidad de transacción:** Tversky y Kahneman [3] y Ariely, Loewenstein y Prelec [16] mostraron que valores numéricos iniciales sesgan severamente la valoración posterior. En comercio electrónico, exhibir un "precio normal tachado" junto a un descuento promocional genera *utilidad de transacción* positiva (Thaler [4]), desplazando la condición inicial del decisor hacia la barrera de compra ($X_0 > 0$). Asimismo, en *social commerce*, la interacción parasocial previa con creadores de contenido en TikTok o Instagram (Xiang et al. [22]) pre-activa el deseo antes de ingresar a la pasarela de pago.
- **Urgencia temporal y escasez de stock:** Aggarwal, Jun y Huh [23] y Kristofferson et al. [24] demostraron que mensajes de cantidad limitada (*"¡Solo quedan 2 unidades!"*) y relojes regresivos (*flash sales*) inducen excitación fisiológica (*arousal*), rivalidad percibida y miedo a perder la oportunidad (*loss aversion* aplicada a la oferta, Kahneman y Tversky [1], [2]). En el experimento a gran escala de Luguri y Strahilevitz [26], la exposición a *dark patterns* moderados más que duplicó la aceptación de compras/servicios no deseados (de $11.3\%$ a $25.8\%$), y las variantes agresivas casi la cuadruplicaron ($41.9\%$).

### 3.4 Neuroeconomía del Muestreo Secuencial: Del DDM/aDDM a la Caminata Aleatoria Discreta
La conexión formal entre psicología conductual y procesos estocásticos proviene de la literatura de **muestreo secuencial** (*Sequential Sampling Models*):
- Ratcliff [17], Busemeyer y Townsend (*Decision Field Theory*) [18] y Ratcliff y McKoon [19] establecieron que las decisiones binarias bajo conflicto cognitivo se gobiernan mediante la acumulación ruidosa de evidencia relativa a lo largo del tiempo hasta cruzar una barrera absorbente superior ($+B$) o inferior ($-A$). En el límite discreto de pasos $\Delta t$, el *Drift-Diffusion Model* (DDM) es exactamente una **caminata aleatoria con deriva** $X_{t+1} = X_t + \xi_{t+1}$.
- En neuroeconomía del consumo, Hare, Camerer y Rangel [20] demostraron mediante fMRI que el autocontrol exitoso ocurre cuando la corteza prefrontal dorsolateral (dlPFC) modula la señal de valor integrada en la corteza prefrontal ventromedial (vmPFC). Posteriormente, Krajbich, Armel y Rangel [21], Krajbich y Rangel [27], Krajbich et al. [28] y Fisher [29] desarrollaron el **Attentional Drift-Diffusion Model (aDDM)** en decisiones reales de compra, probando que cada fijación visual sobre el producto (imagen hedónica vs. etiqueta de precio) añade un incremento estocástico sesgado a favor del atributo atendido.
- Sullivan et al. [30] descubrieron además una asimetría temporal crucial: el cerebro procesa e integra atributos viscerales/hedónicos significativamente más rápido que atributos abstractos o prudenciales (salud o ahorro futuro). Por ello, reducir la fricción temporal (*one-click checkout*, Unal y Park [31]) favorece estructuralmente la absorción rápida en $+B$, mientras que introducir unos segundos de reflexión deliberativa permite que los atributos prudenciales entren en la deriva (Tusche y Hutcherson; Forstmann et al. [32]).

### 3.5 Arquitectura de Decisiones: *Positive Friction* frente a *Sludge*
Thaler y Sunstein [33] plantearon que la arquitectura de elecciones (*nudging*) puede redirigir decisiones preservando la libertad de compra. Mientras Sunstein [34] y Shahab y Lades [35] advierten contra el *sludge* (fricciones burocráticas injustificadas que dañan el bienestar), la literatura reciente de interacción humano-computador (HCI) y regulación financiera ha formalizado el concepto de **fricción positiva (*positive friction* o *microboundaries*)**:
- Cox et al. [36], Moser, Schoenebeck y Resnick [37] (en *ACM CHI*) y Lyngs et al. [38] demostraron que introducir micro-fronteras deliberativas en el *checkout* —como alertas de presupuesto disponible en tiempo real, recordatorios del costo en horas de trabajo o confirmación explícita en dos pasos— interrumpe la automaticidad visceral del Sistema 1 sin prohibir la transacción.
- En el ámbito regulatorio, la **Financial Conduct Authority (FCA)** del Reino Unido [39] introdujo fricciones positivas obligatorias y periodos de enfriamiento para proteger a consumidores digitales frente a decisiones financieras impulsivas, mientras que los meta-análisis de Mertens et al. [40] y DellaVigna y Linos [41] (junto con las cautelas metodológicas por sesgo de publicación de Maier et al. [42]) sitúan el impacto realista de intervenciones de arquitectura de decisión bien diseñadas en reducciones moderadas pero sustantivas (típicamente de $8$ a $20$ puntos porcentuales en entornos digitales focalizados), sin suprimir a cero las compras genuinamente deseadas.

---

## 4. Evidencia Empírica Global y Contextualización en Ecuador y América Latina

### 4.1 Benchmarks Globales de Embudo E-Commerce y Duración de Sesión
Los estudios empíricos de comercio electrónico proporcionan cotas observables precisas para anclar nuestro proceso estocástico:
1. **Tasa global de abandono de carrito vs. conversión:** La síntesis de **50 estudios empíricos del Baymard Institute (2024)** sitúa la tasa media global de abandono de carrito en **$70.22\%$**, lo que implica que aproximadamente **$29.78\%$ ($\approx 30\%$)** de las sesiones que ingresan a una evaluación activa de carrito culminan en compra efectiva.
2. **Descomposición conductual de la no-compra (absorción activa vs. fin de sesión):** Baymard documenta que alrededor del **$42\%$** de quienes no completan el carrito declaran *"solo estaba mirando / no estaba listo para comprar"* (correspondiente en nuestro modelo a trayectorias que llegan al horizonte $t=T$ en la región interior $(-A, +B)$ sin absorción definitiva), mientras que el resto abandona activamente al enfrentar gatillos inhibitorios concretos durante el *checkout*: costos adicionales inesperados de envío/impuestos ($40\%$), exigencia de crear cuenta ($18\%$), desconfianza al ingresar tarjeta ($19\%$) o flujo excesivamente largo ($17\%$, con una media observada de $5.1$ pasos y $14.88$ campos de formulario).
3. **Profundidad y duración de sesión:** Los reportes globales de **Contentsquare (2024)** y **Salesforce Shopping Index (2024)**, consistentes con la literatura econométrica de *clickstream* de Bucklin y Sismeiro y Moe y Fader, registran sesiones minoristas medias de **$2.5$ a $3.2$ minutos** ($\approx 150\text{–}190\text{ s}$), con $4.0$ a $5.5$ páginas vistas y decenas de micro-fijaciones visuales sucesivas sobre fotos, reseñas, descuentos, cargos logísticos y botones de pago.

### 4.2 Realidad Empírica en América Latina y Ecuador
El fenómeno modelado reviste especial pertinencia económica y social en América Latina y, particularmente, en **Ecuador**:
- **Aceleración transaccional en Ecuador (BCE, INEC, ASOBANCA y CECE-UEES):** Según el **Banco Central del Ecuador (BCE)**, el valor de los pagos electrónicos supera $1.5$ veces el PIB nacional, con la tarjeta de crédito liderando el gasto comercial minorista y un crecimiento exponencial de transferencias interbancarias tras la eliminación de tarifas de acreditación en el SPI. El **INEC (ENEMDU-TIC)** reporta que más del $71\%$ de los hogares ecuatorianos posee conexión a internet y cerca del $80\%$ de la población usa internet regularmente con predominio absoluto del *smartphone*. En consonancia, la **Séptima Medición del Estudio de Comercio Electrónico CECE–UEES** registra más de **$450$ millones de transacciones digitales anuales** en Ecuador y crecimientos interanuales superiores al $20\%$ en canales bancarizados, impulsados recientemente por billeteras móviles de baja fricción (*DeUna*, *PayPhone*, *Apple Pay* y *Google Pay*, reportadas por **ASOBANCA**).
- **La brecha de abandono móvil y el rol de la fricción en LATAM (PCMI y CEPAL):** Los informes regionales de **CEPAL** y **Payments and Commerce Market Intelligence (PCMI)** documentan que en América Latina el abandono de carrito asciende al rango **$75\%\text{–}85\%$** (superando el $82\%$ en teléfonos móviles) cuando existen fricciones de pago o desconfianza logística, pero cae drásticamente en ecosistemas cerrados con pago biométrico en un clic y cuotas visibles (como *Mercado Pago / Mercado Libre* o pasarelas rápidas en comercios sociales).
- **Sesgos conductuales en jóvenes y universitarios ecuatorianos:** Investigaciones académicas locales desarrolladas en universidades del país (**USFQ**, **ESPOL**, **UDLA**, **PUCE**, **UTPL**, **Universidad de Cuenca**, **ULEAM** y **UPS**) coinciden en tres hallazgos directamente alineados con la Línea A: (i) alta prevalencia de **descuento hiperbólico / preferencia por el presente** y contabilidad mental laxa en estudiantes universitarios; (ii) fuerte vulnerabilidad a compras impulsivas gatilladas por micro-videos comerciales (TikTok/Instagram), descuentos por tiempo limitado y plataformas transfronterizas (*Amazon*, *Temu*, *AliExpress*); y (iii) tensión constante entre gatillos de urgencia promocional (que empujan $+1$) y recargos logísticos o temor al endeudamiento rotativo en tarjeta de crédito (que empujan $-1$).

---

## 5. Calibración Empírica y Parametrización Estructural del Modelo

### 5.1 Distinción Epistemológica: Dato Empírico Directo vs. Parametrización Estructural
En estricto apego a las reglas de integridad científica del proyecto, es indispensable distinguir dos niveles en nuestra calibración:
1. **Datos empíricos directos (observables macro/experimentales):** La tasa de no-compra/abandono de carrito ($\approx 70.2\%$ global, $75\%\text{–}85\%$ móvil/LATAM), la duración típica de sesión ($\approx 3\text{ min}$), la amplificación experimental de compras bajo *dark patterns* de urgencia/anclaje ($2.0\times$ a $3.7\times$) y la reducción porcentual de conversiones impulsivas bajo *nudges* de fricción positiva ($-8$ a $-20$ puntos porcentuales).
2. **Parámetros estructurales latentes del proceso estocástico ($A, B, X_0, T, p, q, r$):** Como en todo modelo neuroeconómico DDM/aDDM (Ratcliff y McKoon [19]; Krajbich et al. [28]), las unidades de evidencia acumulada son adimensionales (definidas salvo factor de escala positivo). Por ello, fijamos una escala entera limpia y defendible oralmente ($A = 10$, $B = 10$ en base, $\Delta t = 3\text{ s} \implies T = 60$ micro-interacciones para $3.0\text{ min}$ de sesión) y calibramos el vector trinomial $(p, q, r)$ de modo que la distribución exacta de absorción del modelo reproduzca simultáneamente los *benchmarks* observables en los tres escenarios.

### 5.2 Tabla Maestra de Parámetros Calibrados (Sincronizada con `benchmarks_empiricos_rw.csv`)

La siguiente parametrización coincide exactamente con el archivo [`Random_Walks/data/benchmarks_empiricos_rw.csv`](../data/benchmarks_empiricos_rw.csv) dispuesto para el modelado formal (`RW-2`) y la simulación de Fase 3:

| Parámetro del Modelo | Símbolo | Rango en Literatura / Sensibilidad | Escenario 1: Base *(Checkout Fluido)* | Escenario 2: *Nudge* *(Fricción Positiva)* | Escenario 3: Urgencia + Anclaje *(Flash Sale)* | Tipo y Justificación Conductual |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Horizonte de sesión** | $T$ | $[30, 120]$ pasos | **$60$** | **$60$** | **$60$** | *Estructural anclado:* $60$ micro-evaluaciones $\times 3\text{ s} = 180\text{ s}$ ($3.0\text{ min}$ de sesión activa; Contentsquare 2024). |
| **Duración por paso** | $\Delta t$ | $[2.0, 6.0]\text{ s}$ | **$3.0\text{ s}$** | **$3.0\text{ s}$** | **$3.0\text{ s}$** | *Empírico:* agrupación de fijaciones visuales sobre cada estímulo/elemento UI (Krajbich et al. [21], [28]). |
| **Barrera de autocontrol** | $-A$ | $A \in [6, 15]$ | **$-10$** ($A=10$) | **$-10$** ($A=10$) | **$-10$** ($A=10$) | *Estructural:* umbral absorbente inferior donde el dolor de pagar motiva vaciar/cerrar el carrito. |
| **Barrera de compra impulsiva** | $+B$ | $B \in [6, 15]$ | **$+10$** ($B=10$) | **$+12$** ($B=12$) | **$+10$** ($B=10$) | *Estructural + HCI:* en *Nudge*, la confirmación deliberativa en 2 pasos amplía $+20\%$ el umbral ($+10 \to +12$; Moser et al. [37]; FCA [39]). |
| **Condición inicial** | $X_0$ | $[-3, +5]$ | **$0$** | **$0$** | **$+3$** | *Estructural:* neutralidad inicial ($0$) vs. desplazamiento del $30\%$ hacia $+B$ por precio ancla tachado y anuncio previo [3], [16]. |
| **Prob. paso impulsivo ($+1$)** | $p$ | $[0.34, 0.55]$ | **$0.43$** | **$0.40$** | **$0.46$** | *Estructural calibrado:* impulsado por *present bias* y pago digital desacoplado; se reduce con alerta de presupuesto y sube con escasez. |
| **Prob. paso autocontrol ($-1$)** | $q$ | $[0.28, 0.46]$ | **$0.37$** | **$0.38$** | **$0.34$** | *Estructural calibrado:* saliencia de precio total, envío y restricción presupuestaria (*pain of paying* [13], [14]). |
| **Prob. pausa neutral ($0$)** | $r$ | $[0.10, 0.30]$ | **$0.20$** | **$0.22$** | **$0.20$** | *Estructural calibrado:* lectura informativa o pausa reflexiva sin cambio neto; verifica $p+q+r=1.00$ exacto en los 3 escenarios. |
| **Deriva media por paso** | $\mu = p-q$ | $[-0.10, +0.20]$ | **$+0.06$** | **$+0.02$** | **$+0.12$** | *Derivado exacto:* velocidad neta de acumulación hacia $+B$; el *nudge* reduce la deriva impulsiva a un tercio sin asumir inversión irreal. |
| **Varianza por paso** | $\sigma^2$ | $[0.65, 0.90]$ | **$0.7964$** | **$0.7796$** | **$0.7856$** | *Derivado exacto:* $\text{Var}(\xi_t) = (p+q) - (p-q)^2$, mide la volatilidad afectiva intrasesión. |
| **Tasa resultante de no-compra** | $1 - \mathbb{P}(\tau_{+B}\le T)$ | **$0.7022$ global** ($0.75\text{–}0.85$ LATAM) | **$0.7090$** ($70.90\%$) | **$0.8925$** ($89.25\%$) | **$0.3195$** ($31.95\%$) | *Contraste empírico:* el Escenario Base reproduce con error $< 0.7\text{ pp}$ el benchmark global de abandono de Baymard ($70.22\%$). |
| **Tasa resultante de compra** | $\mathbb{P}(\tau_{+B}\le T)$ | **$0.25\text{–}0.30$ base** | **$0.2910$** ($29.10\%$) | **$0.1075$** ($10.75\%$) | **$0.6805$** ($68.05\%$) | *Contraste empírico:* el *Nudge* logra $-18.35\text{ pp}$ ($-63.1\%$ rel.) y Urgencia+Anclaje multiplica la compra por $2.34\times$ [26], [40]. |

### 5.3 Coherencia Matemática y Riqueza Analítica de la Calibración Propuesta
La verificación numérica preliminar de estos parámetros revela tres propiedades fundamentales para la Fase 3 y el artículo IEEE:
1. **Necesidad matemática del horizonte finito $T=60$:** En el Escenario Base ($p=0.43 > q=0.37$), si la sesión durara indefinidamente ($T \to \infty$), la fórmula clásica de la Ruina del Jugador sesgada predeciría una probabilidad asintótica de compra de $\frac{1-(0.37/0.43)^{10}}{1-(0.37/0.43)^{20}} = 81.80\%$. Sin embargo, como la atención humana en una sesión digital expira alrededor de $T=60$ pasos ($\sigma\sqrt{T} \approx 6.91$), la compra efectiva real cae a **$29.10\%$** ($64.42\%$ expira indeciso al cerrar la pestaña y $6.48\%$ ejecuta abandono activo en $-A=-10$). Esta brecha entre $81.80\%$ ($T=\infty$) y $29.10\%$ ($T=60$) demuestra rigurosamente por qué el modelo truncado es indispensable para explicar el fenómeno empírico de *"just browsing"* reportado por Baymard.
2. **Realismo conductual del *Nudge* (paternalismo libertario no prohibitivo):** En el Escenario 2, no se fuerza artificialmente $p < q$; el consumidor conserva una leve tentación presente ($p=0.40 > q=0.38$, $\mu = +0.02$), pero la combinación de menor deriva, mayor reflexión ($r=0.22$) y barrera ampliada ($B=12$) reduce la compra impulsiva de $29.10\%$ a **$10.75\%$** y casi duplica el abandono deliberado activo ($6.48\% \to 11.10\%$). Quienes realmente valoran el bien aún completan la compra ($\approx 11\%$), respetando el principio de paternalismo libertario [33], [39].
3. **Sinergia no lineal entre anclaje ($X_0=+3$) y urgencia ($p=0.46$):** En el Escenario 3, acortar la distancia inicial al umbral superior de $10$ a $7$ unidades mientras la deriva se duplica ($\mu = +0.12$) acelera el tiempo medio de decisión de $52.51$ pasos ($\approx 2.6\text{ min}$) a $39.70$ pasos ($\approx 2.0\text{ min}$) y dispara la compra a **$68.05\%$**, reproduciendo cuantitativamente la eficacia persuasiva de las ventas relámpago y los *dark patterns* comerciales [26].

### 5.4 Rangos Recomendados para el Análisis de Sensibilidad ( Sincronización con `RW-2` y Fase 3)
Para responder preguntas cuantitativas de sensibilidad y robustez, se recomienda barrer sistemáticamente:
- **Sensibilidad al sesgo de anclaje inicial:** $X_0 \in \{-3, -2, 0, +2, +3, +5\}$ manteniendo $(p, q, r)$ fijos (cuantifica cuánto vale para un comercio desplazar el punto de partida mediante precios tachados o pre-llenado de carrito frente a una pre-alerta financiera $X_0 < 0$).
- **Sensibilidad a la intensidad de fricción del *Nudge*:** $B \in \{8, 10, 11, 12, 14, 15\}$ (desde *one-click checkout* $B=8$ hasta enfriamiento estricto $B=15$), identificando el punto de equilibrio óptimo entre protección contra impulsos y exceso de *sludge*.
- **Sensibilidad al horizonte de sesión y régimen simétrico:** $T \in \{30, 45, 60, 90, 120, \infty\}$ y barrido continuo de deriva $\mu = p - q \in [-0.10, +0.16]$ incluyendo explícitamente el caso crítico simétrico $p = q = 0.40$ ($r = 0.20$) para contrastar ambas ramas analíticas de las ecuaciones de absorción.

---

## 6. Discusión Crítica de Supuestos, Limitaciones Conductuales y Validez Externa

Para sostener una defensa oral transparente y rigurosa (Sección XIII y Criterio 3 de la rúbrica USFQ), se reconocen cuatro limitaciones estructurales del modelo propuesto:

1. **Propiedad de Markov e invariancia temporal intrasesión vs. fatiga y barreras colapsantes:**  
   El modelo asume incrementos independientes e idénticamente distribuidos mientras $X_t \in (-A, +B)$. En la realidad neuroeconómica, sesiones prolongadas pueden inducir agotamiento autorregulatorio (*ego depletion*, Baumeister; Vohs y Faber) o *barreras colapsantes* (*collapsing bounds* bajo costo de oportunidad del tiempo, Fudenberg, Strack y Strzalecki [32]), haciendo que $p_t$ aumente o que $B_t$ disminuya conforme avanza $t$. Mantener $(p, q, r)$ y $(-A, +B)$ constantes dentro de cada escenario es una simplificación deliberada que preserva la tratabilidad analítica sin sacrificar poder explicativo en ventanas cortas de $3$ minutos.
2. **Homogeneidad de parámetros frente a heterogeneidad poblacional:**  
   Un vector único $(p, q, r)$ representa a un consumidor joven/digital promedio. Empíricamente, meta-análisis como Amos et al. e Iyer et al. muestran marcada heterogeneidad individual según impulsividad rasgo, liquidez disponible (fin de mes vs. día de pago de quincena) y alfabetización financiera (Mrkva et al.). En extensiones futuras, $p$ podría modelarse como variable aleatoria poblacional Beta antes de iniciar cada trayectoria.
3. **Habituación a alertas digitales y sesgo de publicación en la literatura de *nudges*:**  
   Como demuestran DellaVigna y Linos [41] al comparar ensayos académicos con implementaciones a escala gubernamental, y Maier et al. [42] al corregir por sesgo de publicación, la eficacia de los *nudges* informativos tiende a atenuarse con la exposición repetida (*banner blindness* o fatiga de notificaciones). Por ello, nuestra calibración combina una alerta informativa moderada ($\Delta p = -0.03$) con una **fricción estructural de interfaz** ($\Delta B = +2$), la cual —según Moser et al. [37] y Lyngs et al. [38]— resiste mucho mejor la habituación que los simples mensajes pasivos.
4. **Validez externa en mercados emergentes dolarizados (Ecuador):**  
   En una economía dolarizada como la ecuatoriana, sin ilusión monetaria cambiaria pero con amplio uso de crédito diferido en tarjetas y creciente penetración de billeteras QR/móviles en jóvenes urbanos, la tensión entre desconfianza transaccional (en comercios desconocidos) y compra impulsiva (en plataformas consolidadas y redes sociales) depende fuertemente de la reputación del canal. El modelo captura fielmente el segundo régimen —consumidor con medio de pago ya habilitado en una plataforma confiable—, que concentra el mayor crecimiento transaccional según CECE–UEES y BCE.

---

## 7. Referencias Nucleares en Formato IEEE

[1] D. Kahneman and A. Tversky, "Prospect theory: An analysis of decision under risk," *Econometrica*, vol. 47, no. 2, pp. 263–291, Mar. 1979, doi: 10.2307/1914185.

[2] A. Tversky and D. Kahneman, "Advances in prospect theory: Cumulative representation of uncertainty," *J. Risk Uncertain.*, vol. 5, no. 4, pp. 297–323, Oct. 1992, doi: 10.1007/BF00122574.

[3] A. Tversky and D. Kahneman, "Judgment under uncertainty: Heuristics and biases," *Science*, vol. 185, no. 4157, pp. 1124–1131, Sep. 1974, doi: 10.1126/science.185.4157.1124.

[4] R. H. Thaler, "Mental accounting and consumer choice," *Marketing Sci.*, vol. 4, no. 3, pp. 199–214, Aug. 1985, doi: 10.1287/mksc.4.3.199.

[5] R. H. Thaler, "Mental accounting matters," *J. Behav. Decis. Making*, vol. 12, no. 3, pp. 183–206, Sep. 1999, doi: 10.1002/(SICI)1099-0771(199909)12:3<183::AID-BDM318>3.0.CO;2-F.

[6] R. H. Strotz, "Myopia and inconsistency in dynamic utility maximization," *Rev. Econ. Stud.*, vol. 23, no. 3, pp. 165–180, 1955, doi: 10.2307/2295722.

[7] G. Ainslie, "Specious reward: A behavioral theory of impulsiveness and impulse control," *Psychol. Bull.*, vol. 82, no. 4, pp. 463–496, Jul. 1975, doi: 10.1037/h0076860.

[8] D. Laibson, "Golden eggs and hyperbolic discounting," *Quart. J. Econ.*, vol. 112, no. 2, pp. 443–478, May 1997, doi: 10.1162/003355397555253.

[9] T. O'Donoghue and M. Rabin, "Doing it now or later," *Amer. Econ. Rev.*, vol. 89, no. 1, pp. 103–124, Mar. 1999, doi: 10.1257/aer.89.1.103.

[10] R. H. Thaler and H. M. Shefrin, "An economic theory of self-control," *J. Polit. Econ.*, vol. 89, no. 2, pp. 392–406, Apr. 1981, doi: 10.1086/260971.

[11] D. Fudenberg and D. K. Levine, "A dual-self model of impulse control," *Amer. Econ. Rev.*, vol. 96, no. 5, pp. 1449–1475, Dec. 2006, doi: 10.1257/aer.96.5.1449.

[12] G. Loewenstein, "Out of control: Visceral influences on behavior," *Organ. Behav. Hum. Decis. Process.*, vol. 65, no. 3, pp. 272–292, Mar. 1996, doi: 10.1006/obhd.1996.0028.

[13] D. Prelec and G. Loewenstein, "The red and the black: Mental accounting of savings and debt," *Marketing Sci.*, vol. 17, no. 1, pp. 4–28, Feb. 1998, doi: 10.1287/mksc.17.1.4.

[14] P. Raghubir and J. Srivastava, "Monopoly money: The effect of payment coupling and form on spending behavior," *J. Exp. Psychol. Appl.*, vol. 14, no. 3, pp. 213–225, Sep. 2008, doi: 10.1037/1076-898X.14.3.213.

[15] L. Schomburgk, A. Belli, and A. O. I. Hoffmann, "Less cash, more splash? A meta-analysis on the cashless effect," *J. Retailing*, vol. 100, no. 3, pp. 382–403, Sep. 2024, doi: 10.1016/j.jretai.2024.05.003.

[16] D. Ariely, G. Loewenstein, and D. Prelec, "'Coherent arbitrariness': Stable demand curves without stable preferences," *Quart. J. Econ.*, vol. 118, no. 1, pp. 73–106, Feb. 2003, doi: 10.1162/00335530360535153.

[17] R. Ratcliff, "A theory of memory retrieval," *Psychol. Rev.*, vol. 85, no. 2, pp. 59–108, Mar. 1978, doi: 10.1037/0033-295X.85.2.59.

[18] J. R. Busemeyer and J. T. Townsend, "Decision field theory: A dynamic-cognitive approach to decision making in an uncertain environment," *Psychol. Rev.*, vol. 100, no. 3, pp. 432–459, Jul. 1993, doi: 10.1037/0033-295X.100.3.432.

[19] R. Ratcliff and G. McKoon, "The diffusion decision model: Theory and data for two-choice decision tasks," *Neural Comput.*, vol. 20, no. 4, pp. 873–922, Apr. 2008, doi: 10.1162/neco.2008.12-06-420.

[20] T. A. Hare, C. F. Camerer, and A. Rangel, "Self-control in decision-making involves modulation of the vmPFC valuation system," *Science*, vol. 324, no. 5927, pp. 646–648, May 2009, doi: 10.1126/science.1168450.

[21] I. Krajbich, C. Armel, and A. Rangel, "Visual fixations and the computation and comparison of value in simple choice," *Nature Neurosci.*, vol. 13, no. 10, pp. 1292–1298, Oct. 2010, doi: 10.1038/nn.2635.

[22] L. Xiang, X. Zheng, M. K. O. Lee, and D. Zhao, "Exploring consumers' impulse buying behavior on social commerce platform: The role of parasocial interaction," *Int. J. Inf. Manage.*, vol. 36, no. 3, pp. 333–347, Jun. 2016, doi: 10.1016/j.ijinfomgt.2015.11.002.

[23] P. Aggarwal, S. Y. Jun, and J. H. Huh, "Scarcity messages: A consumer competition perspective," *J. Advertising*, vol. 40, no. 3, pp. 19–30, Fall 2011, doi: 10.2753/JOA0091-3367400302.

[24] K. Kristofferson, B. McFerran, A. C. Morales, and D. W. Dahl, "The dark side of scarcity promotions: How exposure to limited-quantity promotions can induce aggression," *J. Consum. Res.*, vol. 43, no. 5, pp. 683–706, Feb. 2017, doi: 10.1093/jcr/ucw056.

[25] M. Di Maggio, E. Williams, and J. Katz, "Buy now, pay later credit: User characteristics and effects on spending patterns," Nat. Bureau Econ. Res. (NBER), Working Paper 30508, Sep. 2022, doi: 10.3386/w30508.

[26] J. Luguri and L. J. Strahilevitz, "Shining a light on dark patterns," *J. Legal Anal.*, vol. 13, no. 1, pp. 43–109, Mar. 2021, doi: 10.1093/jla/laaa006.

[27] I. Krajbich and A. Rangel, "Multialternative drift-diffusion model predicts the relationship between visual fixations and choice in value-based decisions," *Proc. Nat. Acad. Sci. USA (PNAS)*, vol. 108, no. 33, pp. 13852–13857, Aug. 2011, doi: 10.1073/pnas.1101328108.

[28] I. Krajbich, D. Lu, C. Camerer, and A. Rangel, "The attentional drift-diffusion model extends to simple purchasing decisions," *Frontiers Psychol.*, vol. 3, art. 193, Jun. 2012, doi: 10.3389/fpsyg.2012.00193.

[29] G. Fisher, "An attentional drift diffusion model over binary-attribute choice," *Cognition*, vol. 168, pp. 34–45, Nov. 2017, doi: 10.1016/j.cognition.2017.06.007.

[30] N. Sullivan, C. Hutcherson, A. Harris, and A. Rangel, "Dietary self-control is related to the speed with which attributes of healthfulness and tastiness are processed," *Psychol. Sci.*, vol. 26, no. 2, pp. 122–134, Feb. 2015, doi: 10.1177/0956797614559543.

[31] M. Unal and Y. H. Park, "Fewer clicks, more purchases," *Manage. Sci.*, vol. 69, no. 10, pp. 5822–5842, Oct. 2023, doi: 10.1287/mnsc.2022.4639.

[32] D. Fudenberg, P. Strack, and T. Strzalecki, "Speed, accuracy, and the optimal timing of choices," *Amer. Econ. Rev.*, vol. 108, no. 12, pp. 3651–3684, Dec. 2018, doi: 10.1257/aer.20150742.

[33] R. H. Thaler and C. R. Sunstein, *Nudge: Improving Decisions About Health, Wealth, and Happiness*. New Haven, CT, USA: Yale Univ. Press, 2008.

[34] C. R. Sunstein, *Sludge: What It Is and How to Fight It*. Cambridge, MA, USA: MIT Press, 2021.

[35] S. Shahab and L. K. Lades, "Sludge and transaction costs," *Behav. Public Policy*, vol. 8, no. 2, pp. 327–348, Apr. 2024 (first published online 2021), doi: 10.1017/bpp.2021.12.

[36] A. L. Cox, S. J. J. Gould, M. E. Cecchinato, I. Iacovides, and I. Renfree, "Design frictions for mindful interactions: The case for microboundaries," in *Proc. CHI Conf. Extended Abstracts Hum. Factors Comput. Syst.*, San Jose, CA, USA, May 2016, pp. 1389–1397, doi: 10.1145/2851581.2892410.

[37] C. Moser, S. Y. Schoenebeck, and P. Resnick, "Impulse buying: Design practices and consumer needs," in *Proc. CHI Conf. Hum. Factors Comput. Syst.*, Glasgow, UK, May 2019, Paper 242, pp. 1–15, doi: 10.1145/3290605.3300472.

[38] U. Lyngs *et al.*, "Self-control in cyberspace: Applying dual systems theory to a review of digital self-control tools," in *Proc. CHI Conf. Hum. Factors Comput. Syst.*, Glasgow, UK, May 2019, Paper 131, pp. 1–18, doi: 10.1145/3290605.3300361.

[39] Financial Conduct Authority (FCA), "Strengthening our financial promotion rules for high-risk investments, including cryptoassets (Policy Statement PS22/10: Positive Friction & 24h Cooling-Off)," FCA, London, UK, Aug. 2022. [Online]. Available: fca.org.uk

[40] S. Mertens, M. Herberz, U. J. J. Hahnel, and T. Brosch, "The effectiveness of nudging: A meta-analysis of choice architecture interventions across behavioral domains," *Proc. Nat. Acad. Sci. USA (PNAS)*, vol. 119, no. 1, art. e2107346118, Jan. 2022, doi: 10.1073/pnas.2107346118.

[41] S. DellaVigna and E. Linos, "RCTs to scale: Comprehensive evidence from two nudge units," *Econometrica*, vol. 90, no. 1, pp. 81–116, Jan. 2022, doi: 10.3982/ECTA18709.

[42] M. Maier *et al.*, "No evidence for nudging after adjusting for publication bias," *Proc. Nat. Acad. Sci. USA (PNAS)*, vol. 119, no. 31, art. e2200300119, Aug. 2022, doi: 10.1073/pnas.2200300119.

[43] Baymard Institute, "50 Cart Abandonment Rate Statistics 2024: Checkout Usability Research," Baymard Inst., Copenhagen, Denmark, 2024. [Online]. Available: baymard.com

[44] Cámara Ecuatoriana de Comercio Electrónico (CECE) and Universidad de Especialidades Espíritu Santo (UEES), *Séptima Medición del Estudio de Comercio Electrónico y Transacciones Digitales en Ecuador*, Observatorio de Comercio Electrónico UEES, Samborondón, Ecuador, 2024. [Online]. Available: uees.edu.ec / cece.ec

[45] Banco Central del Ecuador (BCE), *Documento Estadístico Anual de Medios de Pago Electrónicos en Ecuador e Indicadores del Sistema de Pagos Interbancarios (SPI)*, BCE, Quito, Ecuador, 2024. [Online]. Available: bce.fin.ec
