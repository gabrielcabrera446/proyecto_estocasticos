import json
from pathlib import Path

OUT = Path("/home/claude/deck3/project/slides")
OUT.mkdir(parents=True, exist_ok=True)
NOTES = json.load(open("/home/claude/deck3/notes.json"))

IMG = {
    "rw1": "/_blob/3b6a334bdf698d7bea6ef0874a48402f",
    "rw2": "/_blob/fdee2be01ebeaaa15419fcfa290fcdfd",
    "rw4": "/_blob/14471d89304990a32b9264ebdcf3b747",
    "mc1": "/_blob/10f0581cdbfde04dc36ee85ab15f86a5",
    "mc3": "/_blob/532b54926477e9006e0288280b2a08a0",
    "mc4": "/_blob/0d76f63aecaee2e2c813ab91abb6df3a",
}
ICONS = ["Home", "Activity", "Chart", "Link", "Lightbulb", "Code"]


def rail(active):
    ics = "".join(
        f'<div class="ic{" on" if i == active else ""}"><x-icon name="{n}"></x-icon></div>'
        for i, n in enumerate(ICONS))
    return f'<div class="rail"><p class="logo">PE</p>{ics}</div>'


def head(title, who, sub, tag="h2"):
    return (f'<div class="head"><{tag}>{title}</{tag}>'
            f'<div class="meta"><p class="who">{who}</p><p class="sub">{sub}</p></div></div>')


def bar(label, val, px, color="", w=380, lw=300):
    return (f'<div class="brow"><p class="blab" style="width:{lw}px">{label}</p>'
            f'<div class="track" style="width:{w}px"><div class="fill {color}" style="width:{px}px"></div></div>'
            f'<p class="bval">{val}</p></div>')


S = {}

# 1 ─ Portada ─────────────────────────────────────────────────────────────
S["cover"] = dict(cls="", rail=0, trans="fade", body=f"""
{head('Impulso de compra y<br>hábito de ahorro', 'USFQ · 2026-1', 'PROCESOS ESTOCÁSTICOS<br>PROYECTO INTEGRADOR', 'h1')}
<p class="lead in" style="--i:0; width:1300px; margin-top:-12px; margin-bottom:28px">Una caminata aleatoria y una cadena de Markov aplicadas a dos decisiones financieras de los hogares en Ecuador.</p>
<div class="row" style="gap:28px">
<div class="card sm in" style="--i:1; flex:1"><p class="big m">70.2 %</p><p class="lbl">Abandono real de carritos en línea</p><p class="note">≈ modelo: 70.9 %</p></div>
<div class="card sm in" style="--i:2; flex:1"><p class="big m s">29.1 %</p><p class="lbl">Compra en 3 min (escenario base)</p><p class="note">↓ con nudge: 10.8 %</p></div>
<div class="card sm in" style="--i:3; flex:1"><p class="big m g">62.1 %</p><p class="lbl">Cuentas que llegan a DPF (programado)</p><p class="note">↑ vs. 23.3 % trad.</p></div>
<div class="card sm in" style="--i:4; flex:1"><p class="big m k">50 000</p><p class="lbl">Trayectorias por escenario</p><p class="note">✓ exacto = MC</p></div>
</div>
<div class="row" style="margin-top:24px; gap:28px">
<div class="card in" style="--i:5; flex:1.55; padding:30px 46px">
<h3>Dos preguntas</h3>
<p style="margin-bottom:14px"><b class="ink">1 · ¿Compro, abandono el carrito o solo miro?</b> Lo modelamos como una caminata aleatoria con dos barreras absorbentes y un tiempo límite.</p>
<p><b class="ink">2 · ¿Mi cuenta de ahorro llega a un DPF o se cierra?</b> Lo modelamos como una cadena de Markov con seis estados, dos de ellos absorbentes.</p>
</div>
<div class="card in" style="--i:6; flex:1; padding:30px 46px">
<h3>Integrantes</h3>
<p class="mono ink">Gabriel Cabrera</p><p class="mono ink">Isaac Espinosa</p><p class="mono ink">Xiao Li</p><p class="mono ink">Dorian Alvarez</p>
<p class="t24" style="margin-top:12px">Prof. Henry Carvajal Mora</p>
</div>
</div>""", note=NOTES["cover"].replace("GABRIEL (≈20 s).", "GABRIEL (≈20 s)."))

# 2 ─ Motivación ──────────────────────────────────────────────────────────
S["motivacion"] = dict(cls="", rail=0, body=f"""
{head('Motivación: el presente pesa más', 'PRESENTA: GABRIEL', 'DOS DECISIONES ·<br>UN MISMO SESGO')}
<div class="row" style="flex:1; align-items:stretch">
<div class="card in" style="--i:0; width:760px">
<h3>Datos que motivan</h3>
<div class="col" style="gap:26px; margin-top:8px">
<div><div class="brow"><p class="blab" style="width:330px">Carritos abandonados</p><p class="bval" style="color:var(--steel)">70.2 %</p></div><div class="track" style="width:600px; margin-top:10px"><div class="fill" style="width:421px"></div></div><p class="t24" style="margin-top:6px; color:var(--mute)">Baymard Institute, promedio de 50 estudios</p></div>
<div><div class="brow"><p class="blab" style="width:330px">Ahorran formalmente</p><p class="bval" style="color:var(--salmon)">≈13 %</p></div><div class="track" style="width:600px; margin-top:10px"><div class="fill s" style="width:78px"></div></div><p class="t24" style="margin-top:6px; color:var(--mute)">Adultos en Ecuador · Global Findex</p></div>
<div><div class="brow"><p class="blab" style="width:330px">Hogares con choques</p><p class="bval" style="color:var(--green)">65.6 %</p></div><div class="track" style="width:600px; margin-top:10px"><div class="fill g" style="width:394px"></div></div><p class="t24" style="margin-top:6px; color:var(--mute)">Choque de liquidez al año · CAF / BCE</p></div>
<div><div class="brow"><p class="blab" style="width:330px">Sin colchón</p><p class="bval" style="color:var(--purple)">57 %</p></div><div class="track" style="width:600px; margin-top:10px"><div class="fill p" style="width:342px"></div></div><p class="t24" style="margin-top:6px; color:var(--mute)">No cubre gastos con su ingreso corriente · CAF / BCE</p></div>
</div>
</div>
<div class="col" style="flex:1">
<div class="card in" style="--i:1">
<h3>¿Por qué procesos estocásticos?</h3>
<p>El descuento hiperbólico (Laibson, 1997) explica por qué lo inmediato pesa más que lo futuro: compramos por impulso y ahorramos poco. Ambas decisiones ocurren <b class="ink">paso a paso y con ruido</b>, así que no basta un promedio: hay que modelar la trayectoria completa.</p>
</div>
<div class="card in" style="--i:2; flex:1">
<h3>Dos aplicaciones, dos escalas</h3>
<div class="row" style="gap:24px; margin-top:4px">
<div style="flex:1"><p class="pill s">CAMINATA</p><p class="big m s" style="font-size:56px">3 s</p><p class="t24">por paso · ¿compra o abandona en una sesión de 3 min?</p></div>
<div style="flex:1"><p class="pill g">MARKOV</p><p class="big m g" style="font-size:56px">1 mes</p><p class="t24">por paso · ¿la cuenta llega a DPF o se cierra?</p></div>
</div>
</div>
</div>
</div>""", note="GABRIEL (≈50 s). La economía del comportamiento muestra que sobreponderamos lo inmediato: el descuento hiperbólico de Laibson. Eso explica dos problemas cotidianos. Uno, compramos por impulso en el celular, aunque la mayoría de los carritos se abandonan: 70 por ciento según 50 estudios del Baymard Institute. Dos, muy pocos ahorramos de forma sostenida: alrededor del 13 por ciento en Ecuador según el Global Findex, y dos de cada tres hogares sufren al menos un choque de liquidez al año. Ambos son procesos secuenciales y con ruido, por eso los modelamos con procesos estocásticos discretos: el primero paso a paso dentro de una sesión de compra, cada paso unos 3 segundos; el segundo mes a mes.")

# 3 ─ Modelo de la caminata ───────────────────────────────────────────────
S["rw-modelo"] = dict(cls="", rail=1, body=f"""
{head('Cada clic es un paso', 'PRESENTA: GABRIEL', 'CAMINATA ALEATORIA ·<br>MODELO')}
<div class="row" style="flex:1; align-items:stretch">
<div class="card in" style="--i:0; width:860px">
<h3>El impulso neto Xₜ</h3>
<p class="eq" style="font-size:32px">Xₜ₊₁ = Xₜ + ξₜ ,   p + q + r = 1</p>
<p style="margin-bottom:22px">Xₜ mide cuán cerca está la persona de comprar. En cada micro-interacción de unos 3 segundos (ver una foto, el precio, el costo de envío) el impulso cambia según un paso aleatorio ξ independiente de los anteriores.</p>
<div class="bars">
{bar('ξ = +1 · p', '0.43', 163, 's', 360, 230)}
<p class="t24" style="margin:-12px 0 0 252px">estímulo: foto, descuento, “¡últimas unidades!”</p>
{bar('ξ = −1 · q', '0.37', 141, '', 360, 230)}
<p class="t24" style="margin:-12px 0 0 252px">dolor de pagar: precio total, costo de envío</p>
{bar('ξ =  0 · r', '0.20', 76, 'y', 360, 230)}
<p class="t24" style="margin:-12px 0 0 252px">pausa: leer, comparar, dudar (caminata “perezosa”)</p>
</div>
</div>
<div class="col" style="flex:1">
<div class="card sm in" style="--i:1"><p class="pill s">+B = +10</p><h3 style="margin-bottom:8px">Compra impulsiva</h3><p class="t24">Barrera absorbente superior: al llegar aquí la compra se ejecuta y la sesión termina.</p></div>
<div class="card sm in" style="--i:2"><p class="pill">−A = −10</p><h3 style="margin-bottom:8px">Abandono consciente</h3><p class="t24">Barrera absorbente inferior: el autocontrol gana y la persona deja el carrito.</p></div>
<div class="card sm in" style="--i:3"><p class="pill y">T = 60 pasos ≈ 3 min</p><h3 style="margin-bottom:8px">Sesión inconclusa</h3><p class="t24">Si no toca ninguna barrera antes de T, cierra la pestaña: “solo estaba mirando”.</p></div>
</div>
</div>""", note="GABRIEL (≈1 min). El estado X sub t es el impulso neto del consumidor: qué tan cerca está de comprar. En cada micro-interacción de unos tres segundos puede subir uno con probabilidad p, por un estímulo como una foto o un descuento; bajar uno con probabilidad q, por el dolor de pagar, por ejemplo al ver el costo de envío; o quedarse igual con probabilidad r, cuando simplemente lee o compara. Por eso es una caminata perezosa. Hay dos barreras absorbentes: más diez, donde se ejecuta la compra, y menos diez, donde abandona el carrito. Y un horizonte finito de 60 pasos, tres minutos, la duración típica de una sesión: si no toca ninguna barrera, la sesión queda inconclusa. Ahora veamos cómo se calcula.")

# 4 ─ Ecuaciones de la caminata (NUEVA) ───────────────────────────────────
S["rw-ecuaciones"] = dict(cls="", rail=1, body=f"""
{head('Cómo se calcula: exacto y simulado', 'PRESENTA: GABRIEL', 'CAMINATA ALEATORIA ·<br>ECUACIONES')}
<div class="grid2" style="flex:1">
<div class="card sm in" style="--i:0">
<h3>1 · Deriva y varianza por paso</h3>
<p class="eq">μ = E[ξ] = p − q = +0.06<br>σ² = (p + q) − μ² ≈ 0.80</p>
<p class="t24">μ es el empuje promedio hacia la compra; σ² mide cuánto zigzaguea el impulso. Un μ pequeño basta para inclinar el resultado si la sesión es larga.</p>
</div>
<div class="card sm in" style="--i:1">
<h3>2 · Solución exacta con T = 60</h3>
<p class="eq g">uₜ₊₁ = uₜ · Q    (Q tridiagonal 19×19)<br>P(compra ≤ T) = Σₜ uₜ₋₁(+9) · p</p>
<p class="t24">uₜ es la distribución del impulso en los estados interiores −9…+9. Q tiene r en la diagonal, p arriba y q abajo; la masa que cruza ±10 se acumula como compra o abandono.</p>
</div>
<div class="card sm in" style="--i:2">
<h3>3 · Sin límite de tiempo (ruina del jugador)</h3>
<p class="eq o">P(+B) = (1 − ρ^(A+X₀)) / (1 − ρ^(A+B))<br>ρ = q / p = 0.86  →  P(+B) = 81.8 %</p>
<p class="t24">Las pausas r no cambian a dónde se llega, solo cuánto tarda. Con T = ∞ casi todos terminan comprando: por eso el horizonte finito es indispensable.</p>
</div>
<div class="card sm in" style="--i:3">
<h3>4 · Tiempos y Monte Carlo</h3>
<p class="eq p">N = (I − Q)⁻¹ ,  E[τ] = N · 1<br>E[X(τ∧T)] = X₀ + μ · E[τ∧T]   (Wald)</p>
<p class="t24">N da los pasos esperados en cada estado; la identidad de Wald sirve de control. Además simulamos 50 000 trayectorias (semilla 2026) con intervalos de Wilson al 95 %.</p>
</div>
</div>""", note="GABRIEL (≈1 min). Así calculamos todo. Uno: la deriva mu es p menos q, más 0.06, el empuje promedio hacia la compra; la varianza por paso es p más q menos mu al cuadrado, cerca de 0.8. Dos: la solución exacta con horizonte finito. Guardamos la distribución del impulso en los 19 estados interiores, de menos nueve a más nueve, y la multiplicamos paso a paso por la matriz Q, que es tridiagonal: r en la diagonal, p arriba y q abajo. Lo que cruza más diez se acumula como compra y lo que cruza menos diez como abandono. Tres: si la sesión no tuviera límite, la fórmula clásica de la ruina del jugador da 81.8 por ciento de compra; las pausas no cambian a dónde se llega, solo cuánto se tarda. Cuatro: con la matriz fundamental N obtenemos los tiempos esperados, y la identidad de Wald nos sirve de control. Todo lo exacto lo verificamos con 50 000 trayectorias simuladas.")

# 5 ─ Escenarios ──────────────────────────────────────────────────────────
def sc_row(code, color, params, pqr, desc):
    return (f'<div style="display:flex; align-items:flex-start; gap:18px"><p class="pill {color}" style="width:70px; text-align:center; padding:6px 0">{code}</p>'
            f'<div style="flex:1"><div class="brow" style="gap:12px"><p class="mono ink" style="font-size:24px; font-weight:600; width:290px">{params}</p><p class="mono" style="font-size:24px; color:var(--mute)">p/q/r = {pqr}</p></div>'
            f'<p class="t24">{desc}</p></div></div>')

S["rw-escenarios"] = dict(cls="", rail=1, body=f"""
{head('Cinco escenarios calibrados', 'PRESENTA: GABRIEL', 'CAMINATA ALEATORIA ·<br>ESCENARIOS')}
<div class="row" style="align-items:stretch">
<div class="card in" style="--i:0; width:640px">
<h3>Deriva μ = p − q por paso</h3>
<div class="bars" style="gap:30px; margin-top:10px">
{bar('E1 base', '+0.06', 100, '', 230, 200)}
{bar('E2 urgencia', '+0.12', 200, 'p', 230, 200)}
{bar('E3 nudge', '+0.02', 34, 'g', 230, 200)}
{bar('E3a', '+0.02', 34, 's', 230, 200)}
{bar('E3b', '+0.06', 100, 'o', 230, 200)}
</div>
</div>
<div class="card in" style="--i:1; flex:1; gap:16px">
<h3 style="margin-bottom:4px">Qué representa cada uno</h3>
{sc_row('E1', '', 'X₀ = 0 · B = 10', '.43/.37/.20', 'Base: checkout fluido, pago digital en un clic.')}
{sc_row('E2', 'p', 'X₀ = +3 · B = 10', '.46/.34/.20', 'Precio tachado (anclaje) + “¡quedan 2!” (urgencia).')}
{sc_row('E3', 'g', 'X₀ = 0 · B = 12', '.40/.38/.22', 'Nudge: alerta de presupuesto, pausa y confirmar en 2 pasos.')}
{sc_row('E3a', 's', 'X₀ = 0 · B = 10', '.40/.38/.22', 'Ablación: solo cambia la deriva (alerta + pausa).')}
{sc_row('E3b', 'o', 'X₀ = 0 · B = 12', '.43/.37/.20', 'Ablación: solo sube la barrera (2 pasos).')}
</div>
</div>
<div class="card sm in" style="--i:2; margin-top:24px">
<p><b class="ink">Calibración.</b> (p, q, r) de E1 se eligieron para reproducir el 70.22 % de abandono de carrito de Baymard (2024, 50 estudios). A = 10 y T = 60 son fijos en todos los escenarios; E3a y E3b separan los dos canales del nudge.</p>
</div>""", note=NOTES["rw-escenarios"].replace("GABRIEL (≈1 min 20 s).", "GABRIEL (≈1 min 10 s)."))

# 6 ─ Resultados RW ───────────────────────────────────────────────────────
S["rw-resultados"] = dict(cls="", rail=2, body=f"""
{head('En 3 minutos solo 29 % compra', 'PRESENTA: ISAAC', 'CAMINATA ALEATORIA ·<br>RESULTADOS (P1)')}
<div class="row" style="align-items:stretch">
<div class="fig in" style="--i:0; width:900px">
<img src="{IMG['rw2']}" alt="Barras de probabilidad de compra, abandono e inconclusa para E1, E2, E3, E3a y E3b, con valor exacto y Monte Carlo" style="width:820px; height:560px">
<p class="cap">Barras: Monte Carlo con 50 000 trayectorias por escenario. Rayas negras: valor exacto. Coinciden en todos los casos.</p>
</div>
<div class="col" style="flex:1; gap:20px">
<div class="card sm in" style="--i:1"><p class="lbl">Escenario base (E1)</p><p class="big m s">29.1 %</p><p class="t24">6.5 % abandona y 64.4 % no decide: 70.9 % no compra, frente al 70.2 % real.</p></div>
<div class="card sm in" style="--i:2"><p class="lbl">Urgencia + anclaje (E2)</p><p class="big m p">68.0 %</p><p class="t24">×2.3 la compra; el abandono consciente cae a 0.6 %.</p></div>
<div class="card sm in" style="--i:3"><p class="lbl">Nudge (E3)</p><p class="big m g">10.8 %</p><p class="t24">−18.4 pp: una reducción relativa de 63 %.</p></div>
</div>
</div>""", note=NOTES["rw-resultados"].replace("ISAAC (≈1 min 30 s).", "ISAAC (≈1 min 20 s)."))

# 7 ─ Horizonte ───────────────────────────────────────────────────────────
S["rw-horizonte"] = dict(cls="", rail=2, body=f"""
{head('Sin límite de tiempo, error de 53 pp', 'PRESENTA: ISAAC', 'CAMINATA ALEATORIA ·<br>HORIZONTE Y TIEMPOS (P1, P2)')}
<div class="fig in" style="--i:0">
<img src="{IMG['rw1']}" alt="Panel a: 60 trayectorias simuladas de E1 entre las barreras más y menos diez. Panel b: media detenida exacta y Monte Carlo para E1, E2 y E3" style="width:1100px; height:382px">
<p class="cap">(a) 60 trayectorias de E1: coral = compran, azul = abandonan, gris = no deciden. (b) Media detenida: sigue X₀ + μt al inicio y luego se curva, porque las trayectorias absorbidas quedan congeladas en la barrera.</p>
</div>
<div class="row" style="margin-top:24px; gap:28px">
<div class="card sm in" style="--i:1; flex:1"><p class="big m o" style="font-size:52px">81.8 → 29.1 %</p><p class="t24">Compra con T = ∞ (ruina del jugador) vs. T = 60. Sin horizonte el modelo se equivoca por 53 pp.</p></div>
<div class="card sm in" style="--i:2; flex:1"><p class="big m k" style="font-size:52px">64 %</p><p class="t24">De sesiones terminan sin decidir: el “solo estaba mirando” que reportan los estudios.</p></div>
<div class="card sm in" style="--i:3; flex:1"><p class="big m p" style="font-size:52px">117 → 91 s</p><p class="t24">Tiempo medio hasta comprar, E1 vs. E2: la urgencia también quita tiempo de reflexión.</p></div>
</div>""", note=NOTES["rw-horizonte"].replace("ISAAC (≈1 min 30 s).", "ISAAC (≈1 min 20 s).").replace("naranja las que compran", "en coral las que compran"))

# 8 ─ Nudge ───────────────────────────────────────────────────────────────
S["rw-nudge"] = dict(cls="", rail=2, body=f"""
{head('El nudge actúa por dos canales', 'PRESENTA: ISAAC', 'CAMINATA ALEATORIA ·<br>NUDGE Y SENSIBILIDAD (P3)')}
<div class="row" style="align-items:stretch">
<div class="card in" style="--i:0; flex:1">
<h3>Descomposición del efecto (pp de compra)</h3>
<div class="bars" style="gap:16px">
{bar('Solo deriva (E3a)', '−10.6', 207, 's', 360, 300)}
{bar('Solo barrera (E3b)', '−10.4', 203, 'o', 360, 300)}
{bar('Nudge completo (E3)', '−18.4', 360, 'g', 360, 300)}
</div>
<p class="t24" style="margin-top:16px">Cada canal aporta cerca de la mitad. Con números aleatorios comunes, el error estándar de E3 − E1 es solo 0.17 pp.</p>
</div>
<div class="card in" style="--i:1; width:640px">
<h3>Sensibilidad local en E1</h3>
<p class="mono ink" style="font-size:26px; line-height:1.6">Anclaje X₀ +1  →  +5.9 pp<br>Barrera B +1   →  −5.9 pp<br>p +0.01        →  +5.6 pp<br>Sesión +3 s    →  +0.6 pp</p>
<p class="t24" style="margin-top:10px">Un precio tachado y un paso extra de confirmación se compensan casi uno a uno.</p>
</div>
</div>
<div class="fig in" style="--i:2; margin-top:24px">
<img src="{IMG['rw4']}" alt="Sensibilidad exacta: mapa de probabilidad de compra en el plano p por B, efecto del anclaje inicial con y sin nudge, y efecto de la duración de la sesión" style="width:1020px; height:326px">
</div>""", note=NOTES["rw-nudge"].replace("ISAAC (≈1 min 30 s).", "ISAAC (≈1 min 20 s)."))

# 9 ─ Estados ─────────────────────────────────────────────────────────────
def state(code, color, name, desc, i):
    return f'<div class="card sm in" style="--i:{i}"><p class="pill {color}">{code}</p><h3 style="margin-bottom:6px">{name}</h3><p class="t24">{desc}</p></div>'

S["mc-estados"] = dict(cls="", rail=3, body=f"""
{head('Seis estados, cada mes', 'PRESENTA: XIAO', 'CADENA DE MARKOV ·<br>ESTADOS Y REGÍMENES')}
<div class="grid3">
{state('E1', 'g', 'Ahorro activo', 'El saldo sube al menos $20 en el mes.', 0)}
{state('E2', 'o', 'Esporádico', 'Uso transaccional: el saldo casi no cambia.', 1)}
{state('E3', 'y', 'Dormante', '30 días o más sin movimientos.', 2)}
{state('E4', 's', 'Choque de liquidez', 'Retiro abrupto por una emergencia.', 3)}
{state('A1', 'p', 'Conversión a DPF', 'Éxito: el saldo pasa a plazo fijo.', 4)}
{state('A2', 'k', 'Cierre de cuenta', 'Abandono definitivo del producto.', 5)}
</div>
<div class="row" style="margin-top:24px; flex:1; align-items:stretch">
<div class="card sm in" style="--i:6; flex:1"><h3>Régimen A · una cuenta</h3><p class="t24">A1 y A2 son absorbentes: seguimos una cuenta hasta que termina su ciclo. Pregunta: ¿cómo termina y cuánto tarda?</p></div>
<div class="card sm in" style="--i:7; flex:1"><h3>Régimen B · la cartera</h3><p class="t24">El DPF vence o se renueva y las bajas se reponen: la cadena es irreducible y aperiódica. Pregunta: ¿a qué cartera converge?</p></div>
<div class="card sm in" style="--i:8; flex:1"><h3>Supuestos</h3><p class="t24">Propiedad de Markov: el próximo mes depende solo del estado actual. Homogeneidad: P no cambia con el tiempo.</p></div>
</div>""", note=NOTES["mc-estados"].replace("XIAO (≈1 min).", "XIAO (≈50 s)."))

# 10 ─ Matriz Q ───────────────────────────────────────────────────────────
QT = [[.62, .205, .04, .085, .045, .005], [.08, .65, .12, .12, .012, .018],
      [.025, .13, .71, .06, .002, .073], [.06, .30, .22, .34, .002, .078]]
names = ["E1 activo", "E2 esporádico", "E3 dormante", "E4 choque"]

def cell(v, j):
    if j == 4:
        k = "r"
    elif j == 5:
        k = "x"
    else:
        k = "c3" if v >= .5 else ("c2" if v >= .1 else "")
    s = f"{v:.3f}"
    if s.endswith("0"):
        s = s[:-1]
    s = s[1:]
    return f'<p class="c {k}">{s}</p>'

hm = ['<p></p>'] + [f'<p class="hh">{h}</p>' for h in ["E1", "E2", "E3", "E4"]] + ['<p></p>'] + [f'<p class="hh">{h}</p>' for h in ["DPF", "cierre"]]
for i, rowv in enumerate(QT):
    hm.append(f'<p class="hl">{names[i]}</p>')
    for j, v in enumerate(rowv):
        if j == 4:
            hm.append('<p></p>')
        hm.append(cell(v, j))

S["mc-matriz"] = dict(cls="", rail=3, body=f"""
{head('Cada probabilidad tiene una fuente', 'PRESENTA: XIAO', 'CADENA DE MARKOV ·<br>MATRIZ P = [Q R; 0 I]')}
<div class="row" style="flex:1; align-items:stretch">
<div class="card in" style="--i:0; width:1000px">
<h3>Producto tradicional · fila = este mes, columna = mes siguiente</h3>
<div class="hm" style="margin-top:6px">{''.join(hm)}</div>
<div class="row" style="gap:20px; margin-top:20px">
<p class="t24" style="flex:1"><b class="ink">Q</b> (4×4, azul): movimientos entre estados transitorios. <b class="ink">R</b> (4×2): absorción a DPF o cierre. Cada fila suma 1.</p>
<p class="t24" style="flex:1">Ejemplo: una cuenta activa sigue activa con 0.62 y pasa a choque de liquidez con 0.085.</p>
</div>
</div>
<div class="card in" style="--i:1; flex:1; gap:14px">
<h3 style="margin-bottom:2px">¿De dónde salen?</h3>
<div><p class="mono ink" style="font-size:24px; font-weight:600">Global Findex</p><p class="t24">~13 % ahorra formalmente → E1 es poco frecuente.</p></div>
<div><p class="mono ink" style="font-size:24px; font-weight:600">CAF / BCE</p><p class="t24">65.6 % sufre un choque al año:<br><span class="mono ink">1 − (1 − 0.656)^(1/12) = 0.085</span></p></div>
<div><p class="mono ink" style="font-size:24px; font-weight:600">ASOBANCA / BCE</p><p class="t24">Tasas anuales de DPF y cierre, pasadas a mensuales.</p></div>
<div><p class="mono ink" style="font-size:24px; font-weight:600">Ashraf 2006 · Karlan 2016</p><p class="t24">Programado: E2→E1 y E4→E1 suben a 0.165.</p></div>
</div>
</div>""", note="XIAO (≈50 s). La matriz se escribe en forma canónica: Q son las transiciones entre los cuatro estados transitorios, R la absorción directa a DPF o a cierre, y abajo la identidad. Aquí está completa para el producto tradicional: cada fila es el estado de este mes y cada columna el del mes siguiente. Por ejemplo, una cuenta activa sigue activa con 0.62 y cae en choque de liquidez con 0.085. Ningún número es inventado: cada una de las transiciones tiene fuente en el archivo de calibración. El 0.085 sale de que el 65.6 por ciento de hogares sufre un choque al año, pasado a mensual: uno menos uno menos 0.656 a la un doceavo. Con ahorro programado, siguiendo los ensayos de Ashraf y Karlan, la probabilidad de volver a ahorro activo desde esporádico o desde un choque sube a 0.165.")

# 11 ─ Ecuaciones de la cadena (NUEVA) ────────────────────────────────────
S["mc-ecuaciones"] = dict(cls="", rail=3, body=f"""
{head('Las ecuaciones de la cadena', 'PRESENTA: XIAO', 'CADENA DE MARKOV ·<br>HERRAMIENTAS')}
<div class="grid2" style="flex:1">
<div class="card sm in" style="--i:0">
<h3>1 · Evolución en n meses</h3>
<p class="eq">π⁽ⁿ⁾ = π⁽⁰⁾ · Pⁿ<br>P(Xₙ = j | X₀ = i) = (Pⁿ)ᵢⱼ</p>
<p class="t24">Multiplicar por P avanza un mes. Pⁿ da la probabilidad de estar en cada estado después de n meses: así salen las curvas de absorción acumulada.</p>
</div>
<div class="card sm in" style="--i:1">
<h3>2 · Matriz fundamental</h3>
<p class="eq g">N = (I − Q)⁻¹ = I + Q + Q² + …<br>t = N · 1   (meses hasta absorción)</p>
<p class="t24">Nᵢⱼ cuenta los meses esperados en el estado j partiendo de i. Existe porque ρ(Q) &lt; 1: tarde o temprano la cuenta termina.</p>
</div>
<div class="card sm in" style="--i:2">
<h3>3 · ¿Cómo termina la cuenta?</h3>
<p class="eq p">B = N · R<br>B[i, DPF] + B[i, cierre] = 1</p>
<p class="t24">B da la probabilidad de terminar en DPF o en cierre desde cada estado inicial. Con ella respondemos la pregunta del régimen A.</p>
</div>
<div class="card sm in" style="--i:3">
<h3>4 · Cartera de largo plazo</h3>
<p class="eq o">π* · P = π* ,   Σⱼ π*ⱼ = 1<br>τ = −1 / ln|λ₂| ≈ 7.2 meses</p>
<p class="t24">En el régimen B la cadena es regular (P² &gt; 0): hay una única π* y toda cartera converge a ella. λ₂ = 0.87 fija la velocidad.</p>
</div>
</div>""", note="XIAO (≈1 min). Estas son las cuatro herramientas que usamos. Uno: la evolución. La distribución en el mes n es la inicial multiplicada por P a la n; cada multiplicación avanza un mes. Dos: la matriz fundamental N, la inversa de I menos Q, que es la suma de todas las potencias de Q; su entrada i j cuenta los meses que una cuenta que empieza en i pasa en j. Existe porque el radio espectral de Q es menor que uno: la cuenta tarde o temprano termina. Sumando sus filas tenemos el tiempo esperado hasta la absorción. Tres: B igual a N por R da la probabilidad de terminar en DPF o en cierre. Cuatro: en el régimen B resolvemos pi por P igual a pi con la suma igual a uno. Como P al cuadrado es positiva, la estacionaria es única y es el límite desde cualquier cartera; el segundo autovalor, 0.87, da un tiempo de relajación de unos siete meses.")

# 12 ─ Absorción ──────────────────────────────────────────────────────────
S["mc-absorcion"] = dict(cls="", rail=3, body=f"""
{head('Programado: 62 % llega a DPF', 'PRESENTA: XIAO', 'CADENA DE MARKOV ·<br>ABSORCIÓN (P4)')}
<div class="fig in" style="--i:0">
<img src="{IMG['mc1']}" alt="Panel a: probabilidad acumulada de llegar a DPF o cierre en n meses desde E2, tradicional vs programado. Panel b: meses esperados en cada estado según la matriz fundamental" style="width:1240px; height:380px">
<p class="cap">(a) Probabilidad de haber llegado a DPF o a cierre antes del mes n, desde E2 (con Pⁿ); punteadas: límite B = NR; marcadores: Monte Carlo con 50 000 cuentas. (b) Fila E2 de N: meses esperados en cada estado.</p>
</div>
<div class="row" style="margin-top:24px; gap:28px">
<div class="card sm in" style="--i:1; flex:1"><p class="big m g">23 → 62 %</p><p class="t24">P(DPF) desde una cuenta esporádica: casi el triple con ahorro programado.</p></div>
<div class="card sm in" style="--i:2; flex:1"><p class="big m k">19.1 vs 18.3</p><p class="t24">Meses hasta absorción: la vida de la cuenta casi no cambia.</p></div>
<div class="card sm in" style="--i:3; flex:1"><p class="big m">2.5 → 6.5</p><p class="t24">Meses ahorrando activamente (N[E2, E1]); los dormidos bajan de 5.7 a 2.6.</p></div>
</div>""", note=NOTES["mc-absorcion"].replace("XIAO (≈1 min 15 s).", "XIAO (≈1 min 10 s)."))

# 13 ─ Estacionaria ───────────────────────────────────────────────────────
S["mc-estacionaria"] = dict(cls="", rail=3, body=f"""
{head('Largo plazo: cartera ×2.5 estable', 'PRESENTA: XIAO', 'CADENA DE MARKOV ·<br>ESTACIONARIA π* (P5)')}
<div class="row" style="align-items:stretch">
<div class="fig in" style="--i:0; width:900px">
<img src="{IMG['mc3']}" alt="Barras de la distribución estacionaria por estado para el producto tradicional y el programado, con la cartera simulada al mes 120" style="width:830px; height:546px">
<p class="cap">π* de cada producto (barras) y cartera simulada al mes 120 (rayas negras): coinciden.</p>
</div>
<div class="col" style="flex:1; gap:20px">
<div class="card sm in" style="--i:1"><p class="lbl">Fondeo estable · π*(E1) + π*(A1)</p><p class="big m">×2.5</p><p class="t24">22.7 % tradicional → 56.9 % programado.</p></div>
<div class="card sm in" style="--i:2"><p class="lbl">Parte improductiva · π*(E3) + π*(A2)</p><p class="big m s">31 → 12 %</p><p class="t24">Menos cuentas dormidas o cerradas.</p></div>
<div class="card sm in" style="--i:3"><p class="lbl">Velocidad de convergencia</p><p class="big m o">≈7 meses</p><p class="t24">|λ₂| = 0.87; a 24 meses la distancia TV a π* es &lt; 0.02.</p></div>
</div>
</div>""", note="XIAO (≈1 min). Régimen B, la cartera del banco. Usando la ecuación de la estacionaria, comparamos la cartera de largo plazo de cada producto. Con ahorro programado, la parte estable de la cartera, ahorro activo más DPF, pasa de 22.7 a 56.9 por ciento: dos veces y media. La parte improductiva, cuentas dormidas más cerradas, baja de 31 a 12 por ciento. Las rayitas negras son la cartera simulada al mes 120 y coinciden con lo exacto. ¿Qué tan rápido se llega? El segundo autovalor, 0.87, da un tiempo de relajación de unos siete meses, y a los dos años la distancia en variación total ya es menor a 0.02. Dato para la defensa: verificamos una identidad que une ambos regímenes, la estacionaria de los transitorios es igual a la tasa de reingreso por N. Isaac les muestra qué tan robusto es esto.")

# 14 ─ Sensibilidad Markov ────────────────────────────────────────────────
S["mc-sensibilidad"] = dict(cls="", rail=3, body=f"""
{head('Resiste una crisis de liquidez', 'PRESENTA: ISAAC', 'CADENA DE MARKOV ·<br>SENSIBILIDAD (P6)')}
<div class="row" style="align-items:stretch">
<div class="card sm in" style="--i:0; flex:1.15">
<h3>Estrés macro: más choques</h3>
<p class="eq s">pᵢ,E4 → pᵢ,E4 + δ ,   pᵢᵢ → pᵢᵢ − δ</p>
<p class="t24">Con δ = 0.08 (8 pp más de choques al mes desde E1, E2 y E3), P(DPF) cae de 23.3 a 20.0 % en el tradicional y de 62.1 a 54.6 % en el programado: el programado sigue 2.7 veces mejor.</p>
</div>
<div class="card sm in" style="--i:1; flex:1">
<h3>Adopción parcial</h3>
<p class="eq g">P(λ) = (1 − λ)·P_trad + λ·P_prog</p>
<div class="row" style="gap:22px; align-items:center"><p class="big m g" style="margin:0">λ* = 0.685</p><p class="t24" style="flex:1">adopción para superar 50 % de DPF desde E2</p></div>
</div>
</div>
<div class="fig in" style="--i:2; margin-top:24px">
<img src="{IMG['mc4']}" alt="Panel a: probabilidad de DPF y fondeo estable ante aumento de choques delta. Panel b: probabilidad de DPF según la adopción lambda, con umbral lambda estrella igual a 0.68" style="width:1000px; height:316px">
<p class="cap">Limitaciones: la propiedad de Markov ignora cuánto tiempo lleva la cuenta en un estado, y suponemos P constante, sin la estacionalidad de décimos y utilidades.</p>
</div>""", note=NOTES["mc-sensibilidad"])

# 15 ─ Conclusiones ───────────────────────────────────────────────────────
def concl(n, color, title, text, key, i):
    return (f'<div class="card sm in" style="--i:{i}"><div class="row" style="gap:18px; align-items:baseline"><p class="big m {color}" style="font-size:48px">{n}</p><h3 style="margin:0">{title}</h3></div>'
            f'<p class="t24" style="margin-top:10px">{text}</p><p class="pill {color}" style="margin:14px 0 0">{key}</p></div>')

S["conclusiones"] = dict(cls="", rail=4, trans="fade", body=f"""
{head('Conclusiones', 'PRESENTA: ISAAC', 'CIERRE ·<br>CUATRO RESULTADOS')}
<div class="grid2" style="flex:1">
{concl('01', 's', 'El horizonte importa', 'Tres probabilidades y un tiempo límite reproducen el abandono real de carritos; sin T el modelo se equivoca por más de 50 pp.', '70.9 % vs. 70.2 % real', 0)}
{concl('02', 'p', 'Presión vs. nudge', 'La urgencia y el anclaje más que duplican la compra impulsiva; un nudge la reduce 63 %, mitad por la deriva y mitad por la barrera.', '29.1 → 68 % · 10.8 %', 1)}
{concl('03', 'g', 'Ahorro programado', 'No alarga la vida de la cuenta: cambia meses dormidos por meses ahorrando y casi triplica la probabilidad de llegar a DPF.', '23 → 62 % a DPF', 2)}
{concl('04', '', 'Exacto = simulación', 'Álgebra matricial y Monte Carlo coinciden en todo (error &lt; 0.003). Siguiente paso: estimar P con microdatos bancarios y agregar estacionalidad.', '50 000 trayectorias', 3)}
</div>""", note=NOTES["conclusiones"])

# 16 ─ Código ─────────────────────────────────────────────────────────────
def frow(b, color, name, desc):
    return f'<div class="frow"><p class="badge {color}">{b}</p><p class="fname">{name}</p><p class="t24" style="flex:1">{desc}</p></div>'

S["codigo"] = dict(cls="", rail=5, body=f"""
{head('De la ecuación al gráfico', 'PRESENTA: DORIAN', 'CÓDIGO ·<br>PYTHON + NUMPY')}
<div class="row" style="align-items:stretch">
<div class="card in" style="--i:0; flex:1; gap:16px">
<h3 style="margin-bottom:4px">Random_Walks/src</h3>
{frow('RW', '', 'config.py', 'escenarios E1–E3b, semilla 2026')}
{frow('RW', '', 'analytics.py', 'exacto: propaga Q, N, ruina')}
{frow('RW', '', 'simulation.py', '50 000 rutas con CRN')}
{frow('RW', '', 'plotting.py', 'figuras y tablas')}
{frow('RW', '', 'main.py', 'orquesta y valida (asserts)')}
</div>
<div class="card in" style="--i:1; flex:1; gap:16px">
<h3 style="margin-bottom:4px">Cadenas_Markov/src</h3>
{frow('MC', 'p', 'model.py', '4 matrices desde el CSV calibrado')}
{frow('MC', 'p', 'analytics.py', 'Pⁿ, π*, N, B = NR, λ₂')}
{frow('MC', 'p', 'simulation.py', '50 000 cuentas simuladas')}
{frow('MC', 'p', 'plotting.py', 'figuras y tablas')}
{frow('MC', 'p', 'main.py', 'orquesta y valida (asserts)')}
</div>
</div>
<div class="row" style="margin-top:24px; align-items:stretch">
<div class="code in" style="--i:2; flex:1.4">$ python3 Random_Walks/src/main.py <span class="c1">  # ≈3 s</span><br>$ python3 Cadenas_Markov/src/main.py <span class="c1"># ≈3 s</span></div>
<div class="card sm in" style="--i:3; flex:1"><p class="t24">Misma arquitectura en ambos: parámetros → cálculo exacto → simulación → figuras. Un comando regenera todo en results/.</p></div>
</div>""", note=NOTES["codigo"])

# 17 ─ Validación ─────────────────────────────────────────────────────────
S["validacion"] = dict(cls="", rail=5, body=f"""
{head('Exacto y Monte Carlo coinciden', 'PRESENTA: DORIAN', 'VALIDACIÓN ·<br>50 000 TRAYECTORIAS')}
<div class="card in" style="--i:0">
<table>
<tr class="th"><th style="width:50%">Métrica</th><th style="text-align:right">Exacto</th><th style="text-align:right">Monte Carlo</th><th style="text-align:right">Error</th></tr>
<tr><td>RW · P(compra) E1</td><td style="text-align:right">0.2910</td><td style="text-align:right">0.2920</td><td style="text-align:right">0.0009</td></tr>
<tr><td>RW · P(compra) E3</td><td style="text-align:right">0.1075</td><td style="text-align:right">0.1073</td><td style="text-align:right">0.0002</td></tr>
<tr><td>MC · P(DPF | E2) tradicional</td><td style="text-align:right">0.2327</td><td style="text-align:right">0.2312</td><td style="text-align:right">0.0015</td></tr>
<tr><td>MC · P(DPF | E2) programado</td><td style="text-align:right">0.6205</td><td style="text-align:right">0.6207</td><td style="text-align:right">0.0002</td></tr>
<tr><td>MC · distancia TV de π⁽¹²⁰⁾ a π*</td><td style="text-align:right">0</td><td style="text-align:right">0.0020</td><td style="text-align:right">&lt; 0.008</td></tr>
</table>
</div>
<div class="row" style="margin-top:24px; flex:1; align-items:stretch">
<div class="card sm in" style="--i:1; flex:1"><h3>Asserts automáticos</h3><p class="t24">Filas que suman 1, ruina del jugador = N·R, identidad de Wald, ρ(Q) &lt; 1 y P² &gt; 0. Si un error supera 3.5 errores estándar, el programa se detiene.</p></div>
<div class="card sm in" style="--i:2; flex:1"><h3>Números aleatorios comunes</h3><p class="t24">Todos los escenarios usan los mismos uniformes: la diferencia E3 − E1 se debe a los parámetros, no al azar (error estándar 0.17 pp).</p></div>
</div>""", note=NOTES["validacion"].replace("DORIAN (≈1 min 15 s).", "DORIAN (≈1 min 10 s)."))

# 18 ─ Demo ───────────────────────────────────────────────────────────────
def step(n, color, text, res):
    return (f'<div class="step"><p class="sn {color}">{n}</p><div style="flex:1"><p class="mono ink" style="font-size:25px; font-weight:600">{text}</p>'
            f'<p class="t24">{res}</p></div></div>')

S["demo"] = dict(cls="", rail=5, body=f"""
{head('Demo en vivo (≈2 min)', 'PRESENTA: DORIAN', 'CÓDIGO ·<br>CAMBIAR UN PARÁMETRO')}
<div class="row" style="flex:1; align-items:stretch">
<div class="card in" style="--i:0; flex:1.5; gap:22px">
<h3 style="margin-bottom:0">Pasos de la demo</h3>
{step('1', '', 'python3 Random_Walks/src/main.py', 'Tabla resumen: E1 compra 0.2910 exacto vs. 0.2920 Monte Carlo.')}
{step('2', 's', 'config.py → E1: p = 0.46 sin cambiar q', 'AssertionError: p + q + r ≠ 1. El modelo se protege solo.')}
{step('3', 'o', 'E1: p = 0.46, q = 0.34 → correr de nuevo', 'Solo la deriva de urgencia: la compra sube de 29.1 % a 47.7 %.')}
{step('4', 'g', 'python3 Cadenas_Markov/src/main.py', 'Muestra π*, B = N·R y el umbral λ* = 0.685.')}
</div>
<div class="col" style="flex:1">
<div class="card sm in" style="--i:1"><p class="lbl">Paso 3 · compra en E1 (era 29.1 %)</p><p class="big">47.7 %</p><p class="t24">El resto hasta 68 % lo aporta el anclaje X₀ = 3.</p></div>
<div class="card sm in" style="--i:2; flex:1"><h3>Plan B</h3><p class="t24">Si falla la computadora, abrimos las figuras y tablas ya generadas en results/. Al terminar: devolver p = 0.43 y q = 0.37.</p></div>
</div>
</div>""", note=NOTES["demo"].replace("DORIAN (≈2 min).", "DORIAN (≈1 min 45 s)."))

ORDER = ["cover", "motivacion", "rw-modelo", "rw-ecuaciones", "rw-escenarios", "rw-resultados",
         "rw-horizonte", "rw-nudge", "mc-estados", "mc-matriz", "mc-ecuaciones", "mc-absorcion",
         "mc-estacionaria", "mc-sensibilidad", "conclusiones", "codigo", "validacion", "demo"]

for sid in ORDER:
    s = S[sid]
    trans = f' data-transition="{s["trans"]}"' if s.get("trans") else ""
    html = (f'<section id="{sid}"{trans}>\n{rail(s["rail"])}\n{s["body"].strip()}\n'
            f'<aside>{s["note"]}</aside>\n</section>\n')
    assert html.count("<aside>") == 1
    (OUT / f"{sid}.html").write_text(html)

deck = json.load(open("/home/claude/deck2/project/deck.json"))
deck["order"] = ORDER
deck["sections"] = {
    "s1": {"description": "Gabriel: presentación, modelo y ecuaciones de la caminata aleatoria, escenarios (≈4.5 min)", "start": "cover"},
    "s2": {"description": "Isaac: resultados de la caminata aleatoria (≈4 min)", "start": "rw-resultados"},
    "s3": {"description": "Xiao: cadena de Markov, matriz, ecuaciones, absorción y estacionaria (≈5 min)", "start": "mc-estados"},
    "s4": {"description": "Isaac: sensibilidad de la cadena y conclusiones (≈1.5 min)", "start": "mc-sensibilidad"},
    "s5": {"description": "Dorian: código, validación y demo en vivo (≈4 min)", "start": "codigo"},
}
deck["faces"] = {
    "ibm-plex-mono": {"family": "IBM Plex Mono", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600;700&display=swap"},
    "ibm-plex-sans": {"family": "IBM Plex Sans", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap"},
}
json.dump(deck, open("/home/claude/deck3/project/deck.json", "w"), ensure_ascii=False)
print("ok", len(ORDER))
