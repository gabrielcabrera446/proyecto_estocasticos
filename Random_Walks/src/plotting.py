"""
plotting.py — Figuras con estilo IEEE (doble columna) para el módulo Random Walk.

Ancho 1 columna = 3.45 in, 2 columnas = 7.16 in; texto 8 pt.
Cada figura se exporta en .pdf (vectorial, para LaTeX) y .png (300 dpi).
Los colores se acompañan de estilos de línea/marcadores para que la figura
se lea también en escala de grises.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from config import FIG_DIR

# Paleta categórica fija (mismo orden siempre: el color sigue al escenario)
C_BLUE, C_ORANGE, C_AQUA, C_VIOLET, C_GRAY = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#8a8a8a"
SC_STYLE = {
    "E1": dict(color=C_BLUE, ls="-", marker="o"),
    "E2": dict(color=C_ORANGE, ls="--", marker="s"),
    "E3": dict(color=C_AQUA, ls="-.", marker="^"),
    "E3a": dict(color=C_VIOLET, ls=":", marker="D"),
    "E3b": dict(color=C_GRAY, ls=(0, (5, 1)), marker="v"),
}
OUTCOME_COLOR = {"Compra (+B)": C_ORANGE, "Abandono (−A)": C_BLUE, "Inconclusa": C_GRAY}

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
    "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.5,
    "lines.linewidth": 1.4, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def _save(fig, name: str) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.pdf")
    fig.savefig(FIG_DIR / f"{name}.png", dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. RW-1: trayectorias de ejemplo + trayectoria media detenida (PQ4)
# ---------------------------------------------------------------------------
def fig_trajectories(sc_base, sim_base, exact_by_code, mc_by_code, scenarios):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 2.7))
    t = np.arange(sc_base.T + 1)

    # Panel A: 60 trayectorias de E1 coloreadas según su desenlace
    rng = np.random.default_rng(7)
    out = sim_base["outcome"]
    picks = np.concatenate([rng.choice(np.where(out == v)[0], k, replace=False)
                            for v, k in ((0, 12), (1, 18), (-1, 10))])
    colors = {1: C_ORANGE, -1: C_BLUE, 0: C_GRAY}
    for i in picks:
        ax1.step(t, sim_base["stopped"][i], where="post", lw=0.6,
                 color=colors[int(out[i])], alpha=0.35 if out[i] == 0 else 0.8)
    ax1.axhline(sc_base.B, color="k", lw=0.8)
    ax1.axhline(-sc_base.A, color="k", lw=0.8)
    ax1.text(1, sc_base.B + 0.6, "+B = compra impulsiva", fontsize=7)
    ax1.text(1, -sc_base.A - 1.6, "−A = abandono consciente", fontsize=7)
    ax1.set_ylim(-sc_base.A - 2.5, sc_base.B + 2.5)
    ax1.set_xlabel("Paso t (≈3 s cada uno)")
    ax1.set_ylabel("Impulso neto $X_t$")
    ax1.set_title("(a) Trayectorias simuladas, escenario E1")

    # Panel B: E[X_{t ^ tau}] exacta vs Monte Carlo vs deriva libre X0 + mu t
    for sc in scenarios:
        st = SC_STYLE[sc.code]
        ex = exact_by_code[sc.code]["mean_stopped"]
        mc = mc_by_code[sc.code]
        ax2.plot(t, ex, color=st["color"], ls=st["ls"], label=f"{sc.code} exacta")
        ax2.fill_between(t, mc["mean_stopped"] - 1.96 * mc["se_stopped"],
                         mc["mean_stopped"] + 1.96 * mc["se_stopped"],
                         color=st["color"], alpha=0.18, lw=0)
        ax2.plot(t[::6], mc["mean_stopped"][::6], st["marker"], ms=3,
                 color=st["color"], mfc="white", mew=0.8)
        ax2.plot(t, sc.x0 + sc.mu * t, color=st["color"], lw=0.7, alpha=0.6, ls=(0, (1, 1.5)))
    ax2.set_xlabel("Paso t")
    ax2.set_ylabel(r"$\mathbb{E}[X_{t\wedge\tau}]$")
    ax2.set_title("(b) Media detenida: exacta, MC (marcadores), deriva libre (···)")
    ax2.legend(loc="upper left", frameon=False)
    fig.tight_layout()
    _save(fig, "fig_rw1_trayectorias_y_media")


# ---------------------------------------------------------------------------
# Fig. RW-2: probabilidades de desenlace por escenario (PQ1, PQ3)
# ---------------------------------------------------------------------------
def fig_outcome_probabilities(scenarios, exact_by_code, mc_by_code):
    fig, ax = plt.subplots(figsize=(3.45, 2.5))
    keys = [("up", "Compra (+B)"), ("down", "Abandono (−A)"), ("inc", "Inconclusa")]
    x = np.arange(len(scenarios))
    w = 0.26
    for j, (k, label) in enumerate(keys):
        mc_vals = np.array([mc_by_code[s.code][f"P_{k}"] for s in scenarios])
        lo = np.array([mc_by_code[s.code][f"CI_{k}"][0] for s in scenarios])
        hi = np.array([mc_by_code[s.code][f"CI_{k}"][1] for s in scenarios])
        ex_vals = np.array([exact_by_code[s.code][f"P_{k}"] for s in scenarios])
        pos = x + (j - 1) * w
        ax.bar(pos, mc_vals, width=w - 0.03, color=OUTCOME_COLOR[label], label=label,
               yerr=[mc_vals - lo, hi - mc_vals], capsize=1.5, error_kw={"lw": 0.6})
        ax.plot(pos, ex_vals, "_", color="k", ms=7, mew=1.2)
        if k == "up":
            for xi, v in zip(pos, mc_vals):
                ax.text(xi, v + 0.02, f"{v:.0%}", ha="center", fontsize=6)
    ax.plot([], [], "_", color="k", ms=7, mew=1.2, label="Valor exacto")
    ax.set_xticks(x, [s.code for s in scenarios])
    ax.set_ylabel("Probabilidad en T = 60")
    ax.set_ylim(0, 0.95)
    ax.legend(frameon=False, ncol=2, loc="upper right")
    fig.tight_layout()
    _save(fig, "fig_rw2_probabilidades_escenarios")


# ---------------------------------------------------------------------------
# Fig. RW-3: distribución del tiempo hasta la decisión (PQ2)
# ---------------------------------------------------------------------------
def fig_absorption_times(scenarios, exact_by_code, sims_by_code):
    fig, ax = plt.subplots(figsize=(3.45, 2.5))
    for sc in scenarios:
        st = SC_STYLE[sc.code]
        f_up = exact_by_code[sc.code]["f_up"]
        t = np.arange(len(f_up))
        ax.plot(t, f_up, color=st["color"], ls=st["ls"], label=sc.code)
        # histograma MC de tiempos de compra, normalizado a la misma escala
        sim = sims_by_code[sc.code]
        taus = sim["tau"][sim["outcome"] == 1]
        counts = np.bincount(taus, minlength=len(t))[: len(t)] / len(sim["tau"])
        ax.plot(t[3::4], counts[3::4], st["marker"], ms=2.8, color=st["color"], mfc="white", mew=0.7)
        mean_up = exact_by_code[sc.code]["E_tau_up_in_session"]
        ax.axvline(mean_up, color=st["color"], lw=0.6, ls=":")
    ax.set_xlabel("Paso de la compra τ")
    ax.set_ylabel(r"$P(\tau=t,\;X_\tau=+B)$")
    ax.set_title("Línea: exacta; marcadores: MC; punteada: media", fontsize=7)
    ax.legend(frameon=False, loc="upper right")
    fig.tight_layout()
    _save(fig, "fig_rw3_distribucion_tiempos_absorcion")


# ---------------------------------------------------------------------------
# Fig. RW-4: sensibilidad (PQ4)
# ---------------------------------------------------------------------------
def fig_sensitivity(grid_pB, grid_x0, grid_T):
    fig, axes = plt.subplots(1, 3, figsize=(7.16, 2.45))

    # (a) mapa P_up(p, B)
    ax = axes[0]
    P, Bv, Z = grid_pB["p"], grid_pB["B"], grid_pB["P_up"]
    cs = ax.contourf(P, Bv, Z, levels=np.linspace(0, 1, 11), cmap="Blues")
    cl = ax.contour(P, Bv, Z, levels=[0.1, 0.3, 0.5], colors="k", linewidths=0.6)
    ax.clabel(cl, fmt="%.1f", fontsize=6, manual=[(0.37, 9), (0.425, 9), (0.47, 9)])
    ax.plot(0.43, 10, "o", color=C_ORANGE, ms=5, mec="k", mew=0.5)
    ax.annotate("E1", (0.43, 10), xytext=(4, 3), textcoords="offset points", fontsize=7)
    ax.plot(0.40, 12, "^", color=C_AQUA, ms=5, mec="k", mew=0.5)
    ax.annotate("E3", (0.40, 12), xytext=(-14, 4), textcoords="offset points", fontsize=7)
    ax.set_xlabel("p (con r = 0.20, q = 0.80 − p)")
    ax.set_ylabel("Barrera de compra B")
    ax.set_title(r"(a) $P_{+B}(60)$ en el plano (p, B)")
    ax.grid(False)
    fig.colorbar(cs, ax=ax, fraction=0.05, pad=0.02, ticks=[0, 0.5, 1])

    # (b) anclaje X0
    ax = axes[1]
    for code, label in (("E1", "E1 (sin nudge)"), ("E3", "E3 (con nudge)")):
        st = SC_STYLE[code]
        ax.plot(grid_x0["x0"], grid_x0[code], color=st["color"], ls=st["ls"],
                marker=st["marker"], ms=3, label=label)
    ax.set_xlabel("Condición inicial $X_0$ (anclaje)")
    ax.set_ylabel(r"$P_{+B}(60)$")
    ax.set_title("(b) Efecto del anclaje inicial")
    ax.legend(frameon=False)

    # (c) horizonte T
    ax = axes[2]
    for code in ("E1", "E2", "E3"):
        st = SC_STYLE[code]
        ax.plot(grid_T["T"], grid_T[code], color=st["color"], ls=st["ls"],
                marker=st["marker"], ms=3, label=code)
        ax.axhline(grid_T[f"{code}_inf"], color=st["color"], lw=0.6, ls=":")
    ax.set_xlabel("Duración de la sesión T (pasos)")
    ax.set_ylabel(r"$P_{+B}(T)$")
    ax.set_title("(c) Horizonte finito vs. T = ∞ (···)")
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    _save(fig, "fig_rw4_sensibilidad_multiparametrica")
