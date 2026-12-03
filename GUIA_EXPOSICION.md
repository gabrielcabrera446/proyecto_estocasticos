# Guion de la exposición (≈18.5 min + preguntas)

**Diapositivas:** artifact "Exposición — Proyecto Integrador Procesos Estocásticos" (18 diapositivas, estilo de la plantilla). El mismo texto está en las notas del orador de cada diapositiva.
**Integrantes:** Gabriel Cabrera, Isaac Espinosa, Xiao Li, Dorian Alvarez.
**Regla del enunciado (Sección XI.B):** el profesor puede preguntarle a cualquiera sobre el modelo, el código y los resultados.

## Reparto

| Orden | Quién | Tiempo aprox. | Diapositivas | Tema |
|---|---|---|---|---|
| 1 | **Gabriel** | 0:00 – 4:20 | 1–5 | Portada, motivación, modelo y ecuaciones de la caminata aleatoria, escenarios |
| 2 | **Isaac** | 4:20 – 8:20 | 6–8 | Resultados de la caminata: probabilidades, horizonte finito, nudge |
| 3 | **Xiao** | 8:20 – 13:10 | 9–13 | Cadena de Markov: estados, matriz, ecuaciones, absorción, estacionaria |
| 4 | **Isaac** | 13:10 – 14:40 | 14–15 | Sensibilidad de la cadena y conclusiones |
| 5 | **Dorian** | 14:40 – 18:35 | 16–18 | Código, validación y demo en vivo |

Sobra alrededor de 1.5 minutos de margen dentro de los 20.

---

## Guion por persona


## Gabriel

**Diapositiva 1 · Impulso de compra y hábito de ahorro** (≈20 s)

> Buenos días. Somos Gabriel, Isaac, Xiao y Dorian. Nuestro proyecto estudia dos decisiones financieras cotidianas con procesos estocásticos discretos: si un consumidor compra por impulso en una tienda en línea, modelado con una caminata aleatoria, y si una cuenta de ahorro llega a convertirse en un depósito a plazo fijo, modelado con una cadena de Markov. Yo presento el problema y el modelo de la caminata; Isaac, sus resultados; Xiao, la cadena de Markov; Isaac vuelve para la sensibilidad y las conclusiones, y Dorian cierra con el código y una demo.

**Diapositiva 2 · Motivación: el presente pesa más** (≈50 s)

> La economía del comportamiento muestra que sobreponderamos lo inmediato: el descuento hiperbólico de Laibson. Eso explica dos problemas cotidianos. Uno, compramos por impulso en el celular, aunque la mayoría de los carritos se abandonan: 70 por ciento según 50 estudios del Baymard Institute. Dos, muy pocos ahorramos de forma sostenida: alrededor del 13 por ciento en Ecuador según el Global Findex, y dos de cada tres hogares sufren al menos un choque de liquidez al año. Ambos son procesos secuenciales y con ruido, por eso los modelamos con procesos estocásticos discretos: el primero paso a paso dentro de una sesión de compra, cada paso unos 3 segundos; el segundo mes a mes.

**Diapositiva 3 · Cada clic es un paso** (≈1 min)

> El estado X sub t es el impulso neto del consumidor: qué tan cerca está de comprar. En cada micro-interacción de unos tres segundos puede subir uno con probabilidad p, por un estímulo como una foto o un descuento; bajar uno con probabilidad q, por el dolor de pagar, por ejemplo al ver el costo de envío; o quedarse igual con probabilidad r, cuando simplemente lee o compara. Por eso es una caminata perezosa. Hay dos barreras absorbentes: más diez, donde se ejecuta la compra, y menos diez, donde abandona el carrito. Y un horizonte finito de 60 pasos, tres minutos, la duración típica de una sesión: si no toca ninguna barrera, la sesión queda inconclusa. Ahora veamos cómo se calcula.

**Diapositiva 4 · Cómo se calcula: exacto y simulado** (≈1 min)

> Así calculamos todo. Uno: la deriva mu es p menos q, más 0.06, el empuje promedio hacia la compra; la varianza por paso es p más q menos mu al cuadrado, cerca de 0.8. Dos: la solución exacta con horizonte finito. Guardamos la distribución del impulso en los 19 estados interiores, de menos nueve a más nueve, y la multiplicamos paso a paso por la matriz Q, que es tridiagonal: r en la diagonal, p arriba y q abajo. Lo que cruza más diez se acumula como compra y lo que cruza menos diez como abandono. Tres: si la sesión no tuviera límite, la fórmula clásica de la ruina del jugador da 81.8 por ciento de compra; las pausas no cambian a dónde se llega, solo cuánto se tarda. Cuatro: con la matriz fundamental N obtenemos los tiempos esperados, y la identidad de Wald nos sirve de control. Todo lo exacto lo verificamos con 50 000 trayectorias simuladas.

**Diapositiva 5 · Cinco escenarios calibrados** (≈1 min 10 s)

> Comparamos cinco escenarios. E1 es el escenario base: deriva positiva pequeña, 0.06, por el sesgo hacia el presente y lo fácil que es pagar con el celular. E2 simula marketing agresivo: un precio tachado que hace arrancar al consumidor ya en más tres, y avisos de escasez que duplican la deriva. E3 es una intervención, un nudge: alerta de presupuesto, una pequeña pausa y confirmar la compra en dos pasos, lo que sube la barrera a doce. E3a y E3b son ablaciones: separan qué parte del efecto viene de cambiar las probabilidades y qué parte de subir la barrera. Lo importante: los parámetros del escenario base no son inventados; se eligieron para reproducir la tasa de abandono de carrito medida en 50 estudios. Con esto le paso a Isaac para los resultados.


## Isaac

**Diapositiva 6 · En 3 minutos solo 29 % compra** (≈1 min 20 s)

> Primera pregunta: qué pasa en una sesión de tres minutos. En el escenario base, 29.1 por ciento compra, 6.5 por ciento abandona conscientemente y 64.4 por ciento cierra la pestaña sin decidir. Eso da 70.9 por ciento de no-compra, a menos de un punto del 70.2 empírico. Con urgencia más anclaje la compra sube a 68 por ciento: más del doble, y el abandono consciente prácticamente desaparece, 0.6 por ciento. Con el nudge baja a 10.8 por ciento: 18.4 puntos menos, una reducción relativa de 63 por ciento. Las barras son Monte Carlo con 50 000 trayectorias e intervalos de Wilson al 95 por ciento; las rayitas negras son el valor exacto: coinciden. Dato extra si preguntan: solo subir la deriva de E1 a la de E2, sin anclaje, ya lleva la compra a 47.7 por ciento; el anclaje hace el resto.

**Diapositiva 7 · Sin límite de tiempo, error de 53 pp** (≈1 min 20 s)

> A la izquierda, sesenta trayectorias del escenario base: en coral las que compran, azul las que abandonan, gris las que se quedan a la mitad. ¿Por qué es indispensable el horizonte finito? Si la sesión no tuviera límite, la fórmula de la ruina del jugador da 81.8 por ciento de compra, porque con deriva positiva tarde o temprano se llega a más diez; el tiempo esperado sería 106 pasos, más de cinco minutos. Con el límite realista de 60 pasos baja a 29.1 por ciento. Ese 64 por ciento de inconclusas es justamente el “solo estaba mirando” que reportan los estudios. A la derecha, la media de la trayectoria detenida: al principio sigue la recta X0 más mu t, pero se dobla porque las trayectorias absorbidas quedan congeladas en la barrera. Segunda pregunta, la velocidad: en el base, quien compra lo hace en promedio a los 117 segundos; con urgencia, a los 91. La presión comercial también le quita tiempo de reflexión al consumidor.

**Diapositiva 8 · El nudge actúa por dos canales** (≈1 min 20 s)

> Tercera pregunta: por qué funciona el nudge. Las ablaciones lo separan: si solo cambiamos las probabilidades, alerta más pausa, la compra baja 10.6 puntos; si solo agregamos el segundo paso de confirmación, baja 10.4. Cada canal aporta más o menos la mitad y juntos dan los 18.4. La diferencia de E3 contra E1 la medimos con números aleatorios comunes, así que su error estándar es solo 0.17 puntos. En la figura: a la izquierda, el mapa de probabilidad de compra en el plano p contra B; al centro, el anclaje; a la derecha, la duración de la sesión, con el límite infinito punteado. Alrededor del escenario base, cada unidad de anclaje suma unos 5.9 puntos y cada unidad de barrera resta unos 5.9: un precio tachado y un paso extra de confirmación se compensan casi uno a uno. Limitación: suponemos pasos independientes, sin fatiga ni aprendizaje dentro de la sesión. Le paso a Xiao.


## Xiao

**Diapositiva 9 · Seis estados, cada mes** (≈50 s)

> La segunda aplicación sigue una cuenta de ahorro mes a mes. Al cierre de cada mes la clasificamos en uno de seis estados, exhaustivos y excluyentes: ahorro activo, esporádico, dormante, choque de liquidez, y dos estados finales: conversión a depósito a plazo fijo, que es el éxito, y cierre de la cuenta. Usamos el mismo espacio de estados en dos regímenes. En el régimen A, los dos finales son absorbentes: seguimos una sola cuenta hasta que termina su ciclo. En el régimen B, el DPF vence o se renueva y las cuentas cerradas se reponen con clientes nuevos, entonces la cadena es irreducible y aperiódica y tiene una distribución estacionaria única: nos dice cómo se ve la cartera del banco a largo plazo. Esto lo hicimos así porque una cadena con dos absorbentes no tiene una estacionaria única.

**Diapositiva 10 · Cada probabilidad tiene una fuente** (≈50 s)

> La matriz se escribe en forma canónica: Q son las transiciones entre los cuatro estados transitorios, R la absorción directa a DPF o a cierre, y abajo la identidad. Aquí está completa para el producto tradicional: cada fila es el estado de este mes y cada columna el del mes siguiente. Por ejemplo, una cuenta activa sigue activa con 0.62 y cae en choque de liquidez con 0.085. Ningún número es inventado: cada una de las transiciones tiene fuente en el archivo de calibración. El 0.085 sale de que el 65.6 por ciento de hogares sufre un choque al año, pasado a mensual: uno menos uno menos 0.656 a la un doceavo. Con ahorro programado, siguiendo los ensayos de Ashraf y Karlan, la probabilidad de volver a ahorro activo desde esporádico o desde un choque sube a 0.165.

**Diapositiva 11 · Las ecuaciones de la cadena** (≈1 min)

> Estas son las cuatro herramientas que usamos. Uno: la evolución. La distribución en el mes n es la inicial multiplicada por P a la n; cada multiplicación avanza un mes. Dos: la matriz fundamental N, la inversa de I menos Q, que es la suma de todas las potencias de Q; su entrada i j cuenta los meses que una cuenta que empieza en i pasa en j. Existe porque el radio espectral de Q es menor que uno: la cuenta tarde o temprano termina. Sumando sus filas tenemos el tiempo esperado hasta la absorción. Tres: B igual a N por R da la probabilidad de terminar en DPF o en cierre. Cuatro: en el régimen B resolvemos pi por P igual a pi con la suma igual a uno. Como P al cuadrado es positiva, la estacionaria es única y es el límite desde cualquier cartera; el segundo autovalor, 0.87, da un tiempo de relajación de unos siete meses.

**Diapositiva 12 · Programado: 62 % llega a DPF** (≈1 min 10 s)

> Régimen A, la vida de una cuenta que abre como transaccional. A la izquierda, las probabilidades en n pasos, P a la n, de haber llegado a DPF o a cierre. Con la cuenta tradicional solo 23 por ciento llega a DPF y 77 por ciento termina cerrada; con ahorro programado se invierte: 62 por ciento llega a DPF. Las líneas punteadas son el límite B igual a N por R; los marcadores son Monte Carlo con 50 000 cuentas. Lo interesante está a la derecha, la matriz fundamental N igual a la inversa de I menos Q, que cuenta los meses esperados en cada estado. La vida total casi no cambia, 19 contra 18 meses. Lo que cambia es cómo se usa: los meses ahorrando activamente pasan de 2.5 a 6.5 y los meses dormida bajan de 5.7 a 2.6. El producto no alarga la relación, la vuelve productiva.

**Diapositiva 13 · Largo plazo: cartera ×2.5 estable** (≈1 min)

> Régimen B, la cartera del banco. Usando la ecuación de la estacionaria, comparamos la cartera de largo plazo de cada producto. Con ahorro programado, la parte estable de la cartera, ahorro activo más DPF, pasa de 22.7 a 56.9 por ciento: dos veces y media. La parte improductiva, cuentas dormidas más cerradas, baja de 31 a 12 por ciento. Las rayitas negras son la cartera simulada al mes 120 y coinciden con lo exacto. ¿Qué tan rápido se llega? El segundo autovalor, 0.87, da un tiempo de relajación de unos siete meses, y a los dos años la distancia en variación total ya es menor a 0.02. Dato para la defensa: verificamos una identidad que une ambos regímenes, la estacionaria de los transitorios es igual a la tasa de reingreso por N. Isaac les muestra qué tan robusto es esto.


## Isaac

**Diapositiva 14 · Resiste una crisis de liquidez** (≈1 min)

> Gracias, Xiao. Ahora veamos qué tan robusto es este resultado, con dos análisis de sensibilidad. Primero, estrés macro: subimos hasta 8 puntos por mes la probabilidad de caer en choque de liquidez, compensándola en la permanencia. La probabilidad de DPF baja de 23.3 a 20 por ciento en el tradicional y de 62.1 a 54.6 en el programado; las caídas relativas son parecidas, 14 y 12 por ciento, y el programado sigue siendo 2.7 veces mejor. Segundo, adopción parcial: mezclamos las dos matrices con un peso lambda. Con 68.5 por ciento de adopción efectiva del débito automático, una cuenta transaccional ya tiene más de 50 por ciento de probabilidad de llegar a DPF. Limitaciones: la propiedad de Markov ignora cuánto tiempo lleva la cuenta en un estado, y suponemos homogeneidad temporal, sin la estacionalidad de décimos y utilidades.

**Diapositiva 15 · Conclusiones** (≈30 s)

> Para cerrar la parte de resultados, cuatro conclusiones. Uno, un modelo sencillo con horizonte finito explica el abandono de carritos real, y el horizonte es indispensable. Dos, la presión comercial duplica la compra impulsiva y un nudge la reduce en 63 por ciento por dos canales de tamaño similar. Tres, el ahorro programado no alarga la vida de la cuenta, la vuelve productiva, y casi triplica la probabilidad de llegar a DPF. Cuatro, todo lo exacto coincide con la simulación. Como mejora, estimar las matrices con datos reales de un banco e incorporar estacionalidad. Ahora Dorian les muestra el código.


## Dorian

**Diapositiva 16 · De la ecuación al gráfico** (≈1 min)

> El código está en Python con NumPy, pandas y matplotlib, y las dos aplicaciones están totalmente separadas, como pide el enunciado. Cada una tiene la misma arquitectura: un archivo de parámetros, uno de cálculo exacto, uno de simulación, uno de gráficos y un main que orquesta todo. Con un solo comando cada módulo regenera todas las tablas y figuras en unos tres segundos. En la caminata, analytics construye la matriz tridiagonal Q de los estados interiores y la propaga paso a paso; simulation genera una matriz de 50 000 por 60 uniformes y la convierte en pasos más uno, cero o menos uno. En Markov, model lee las cuatro matrices del CSV de calibración y valida que cada fila sume uno; analytics calcula P a la n, la estacionaria y la matriz fundamental. Todo con semilla fija 2026, así que es reproducible.

**Diapositiva 17 · Exacto y Monte Carlo coinciden** (≈1 min 10 s)

> ¿Cómo sabemos que el código está bien? Calculamos todo de dos maneras independientes: de forma exacta con álgebra matricial y por simulación Monte Carlo, y exigimos que coincidan. El main tiene asserts: si el error de una probabilidad supera 3.5 errores estándar, o el de B supera 0.006, el programa se detiene. Además verificamos identidades teóricas: que la matriz fundamental da lo mismo que la fórmula cerrada de la ruina del jugador, la identidad de Wald para la media detenida, que el radio espectral de Q es menor que uno, y que P al cuadrado es positiva. Un detalle técnico: usamos números aleatorios comunes. Todos los escenarios reciben la misma matriz de uniformes, entonces al comparar E3 con E1 la diferencia se debe a los parámetros y no al azar; por eso su error estándar es solo 0.17 puntos.

**Diapositiva 18 · Demo en vivo (≈2 min)** (≈1 min 45 s)

> Paso 1: corro el módulo de caminata, aparece la tabla resumen y vemos que exacto y Monte Carlo coinciden. Paso 2: muestro que el modelo se protege: si en config.py cambio p a 0.46 sin ajustar q, las probabilidades ya no suman uno y el programa se detiene con un AssertionError. Paso 3: ajusto también q a 0.34, que es solo la deriva de urgencia sin el anclaje, vuelvo a correr y la compra sube de 29.1 a 47.7 por ciento; el resto hasta 68 lo pone el anclaje X0 igual a tres. Paso 4: corro el módulo de Markov y muestro la estacionaria, B igual a N por R y el umbral lambda estrella. Al terminar, IMPORTANTE: devolver p a 0.43 y q a 0.37. Si algo falla con la computadora, abrimos directamente las figuras ya generadas en results.


---

## Preguntas probables (respuestas cortas)

| Pregunta | Responde primero | Respuesta corta |
|---|---|---|
| ¿De dónde salen p, q y r? ¿Por qué A = B = 10? | Gabriel | Se calibraron para que E1 reproduzca el 70.2 % de abandono (Baymard). A y B son unidades adimensionales de evidencia, como en el modelo de difusión; solo importa su escala frente al paso. |
| ¿Por qué T = 60? ¿Qué pasa si T → ∞? | Isaac | 60 pasos × 3 s = 3 min, la sesión típica. Con T = ∞ la ruina del jugador da 81.8 % de compra, porque con deriva positiva tarde o temprano se toca +B. |
| ¿Qué es la "media detenida"? | Isaac | El promedio de X cuando las trayectorias absorbidas se quedan quietas en su barrera; por eso la curva se dobla bajo la recta X₀ + μt. |
| ¿Es realista la propiedad de Markov? | Xiao | Es una aproximación de primer orden: no recuerda cuánto tiempo lleva la cuenta en un estado. La extensión sería una cadena no homogénea o con más estados. |
| ¿Qué es N = (I − Q)⁻¹? | Xiao | N_ij = meses esperados en el estado j partiendo de i antes de absorberse. Existe porque el radio espectral de Q (0.945) es menor que 1. |
| ¿Por qué el régimen B tiene una sola estacionaria? | Xiao | Es irreducible y aperiódica (hay autolazos) y P² > 0; por el teorema ergódico π* es única y es el límite desde cualquier inicio. |
| ¿Qué tan robusto es el ahorro programado? | Isaac | Con δ = +0.08 choques/mes, P(DPF) baja de 62.1 % a 54.6 %, pero sigue siendo 2.7 veces la del tradicional. Basta 68.5 % de adopción para superar 50 %. |
| ¿Cómo saben que el código está bien? | Dorian | Todo se calcula exacto y por Monte Carlo, y los asserts exigen que coincidan; además se verifican la ruina del jugador, Wald, ρ(Q) < 1 y P² > 0. |
| ¿Qué son los números aleatorios comunes? | Dorian | Todos los escenarios usan la misma matriz de uniformes; así la diferencia E3 − E1 se debe a los parámetros y no al azar (EE 0.17 pp). |

## Lo mínimo que todos deben saber
1. Las dos preguntas del proyecto y su respuesta en una frase: el nudge baja la compra impulsiva de 29 % a 11 %, y el ahorro programado sube la llegada a DPF de 23 % a 62 %.
2. La diferencia entre el cálculo exacto (álgebra matricial) y Monte Carlo (simulación), y que ambos coinciden.
3. Por qué el horizonte T es indispensable en la caminata y por qué hay dos regímenes en la cadena.
4. Una limitación de cada modelo.

## Pendientes antes de entregar
- [x] Apellidos completos en el paper y en la portada.
- [ ] Ensayar con cronómetro.
- [ ] Dorian: al terminar la demo, devolver p = 0.43 y q = 0.37 en `config.py`.
